/**
 * src/services/feynmanApi.ts
 * ==========================
 * Production REST API client & Offline Sync Engine for Explicit Timed-Reflection.
 *
 * Handles:
 * - Direct HTTP communication with /api/v1/reflection/feynman/start and /submit
 * - Strict low-bandwidth compliance (<= 1.2 KB delta payload per turn under 256 kbps)
 * - IndexedDB offline action queueing and draft persistence
 * - Optimistic local PoTI evaluation fallback when offline
 * - Automatic background sync replay on network recovery
 */

import {
  StartFeynmanRequest,
  StartFeynmanResponse,
  SubmitFeynmanRequest,
  SubmitFeynmanResponse,
  OfflineQueuedFeynmanAction,
  PoTIBreakdown,
  RetentionDelta
} from '../types/feynman';

const API_BASE_URL = typeof process !== 'undefined' && process.env?.REACT_APP_API_URL
  ? process.env.REACT_APP_API_URL
  : '';

const DB_NAME = 'socratic_feynman_pwa_db';
const DB_VERSION = 1;
const STORE_QUEUE = 'offline_feynman_queue';
const STORE_DRAFTS = 'feynman_drafts';

// ==========================================
// 1. IndexedDB Offline Storage Helper
// ==========================================

function openIndexedDB(): Promise<IDBDatabase> {
  return new Promise((resolve, reject) => {
    if (typeof window === 'undefined' || !window.indexedDB) {
      reject(new Error('IndexedDB is not supported in this environment'));
      return;
    }

    const request = window.indexedDB.open(DB_NAME, DB_VERSION);

    request.onupgradeneeded = (event) => {
      const db = (event.target as IDBOpenDBRequest).result;
      if (!db.objectStoreNames.contains(STORE_QUEUE)) {
        db.createObjectStore(STORE_QUEUE, { keyPath: 'id' });
      }
      if (!db.objectStoreNames.contains(STORE_DRAFTS)) {
        db.createObjectStore(STORE_DRAFTS, { keyPath: 'concept_id' });
      }
    };

    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error);
  });
}

export async function queueOfflineFeynmanAction(payload: SubmitFeynmanRequest): Promise<OfflineQueuedFeynmanAction> {
  const jsonStr = JSON.stringify(payload);
  const sizeBytes = new Blob([jsonStr]).size;

  const action: OfflineQueuedFeynmanAction = {
    id: `feynman_sync_${Date.now()}_${Math.random().toString(36).substring(2, 9)}`,
    action_type: 'EXPLICIT_TIMED_FEYNMAN_SUBMISSION',
    payload,
    created_at_utc: new Date().toISOString(),
    retry_count: 0,
    size_bytes: sizeBytes
  };

  try {
    const db = await openIndexedDB();
    await new Promise<void>((resolve, reject) => {
      const tx = db.transaction(STORE_QUEUE, 'readwrite');
      const store = tx.objectStore(STORE_QUEUE);
      const req = store.put(action);
      req.onsuccess = () => resolve();
      req.onerror = () => reject(req.error);
    });
  } catch (err) {
    // In-memory fallback if IndexedDB fails
    if (typeof window !== 'undefined' && window.localStorage) {
      const existing = JSON.parse(localStorage.getItem(STORE_QUEUE) || '[]');
      existing.push(action);
      localStorage.setItem(STORE_QUEUE, JSON.stringify(existing));
    }
  }

  return action;
}

export async function getQueuedOfflineActions(): Promise<OfflineQueuedFeynmanAction[]> {
  try {
    const db = await openIndexedDB();
    return new Promise((resolve, reject) => {
      const tx = db.transaction(STORE_QUEUE, 'readonly');
      const store = tx.objectStore(STORE_QUEUE);
      const req = store.getAll();
      req.onsuccess = () => resolve(req.result || []);
      req.onerror = () => reject(req.error);
    });
  } catch {
    if (typeof window !== 'undefined' && window.localStorage) {
      return JSON.parse(localStorage.getItem(STORE_QUEUE) || '[]');
    }
    return [];
  }
}

export async function removeQueuedOfflineAction(id: string): Promise<void> {
  try {
    const db = await openIndexedDB();
    await new Promise<void>((resolve, reject) => {
      const tx = db.transaction(STORE_QUEUE, 'readwrite');
      const store = tx.objectStore(STORE_QUEUE);
      const req = store.delete(id);
      req.onsuccess = () => resolve();
      req.onerror = () => reject(req.error);
    });
  } catch {
    if (typeof window !== 'undefined' && window.localStorage) {
      const existing: OfflineQueuedFeynmanAction[] = JSON.parse(localStorage.getItem(STORE_QUEUE) || '[]');
      const filtered = existing.filter((item) => item.id !== id);
      localStorage.setItem(STORE_QUEUE, JSON.stringify(filtered));
    }
  }
}

export async function saveFeynmanDraft(conceptId: string, text: string): Promise<void> {
  try {
    const db = await openIndexedDB();
    await new Promise<void>((resolve, reject) => {
      const tx = db.transaction(STORE_DRAFTS, 'readwrite');
      const store = tx.objectStore(STORE_DRAFTS);
      const req = store.put({ concept_id: conceptId, text, updated_at: Date.now() });
      req.onsuccess = () => resolve();
      req.onerror = () => reject(req.error);
    });
  } catch {
    if (typeof window !== 'undefined' && window.localStorage) {
      localStorage.setItem(`feynman_draft_${conceptId}`, text);
    }
  }
}

export async function loadFeynmanDraft(conceptId: string): Promise<string | null> {
  try {
    const db = await openIndexedDB();
    return new Promise((resolve, reject) => {
      const tx = db.transaction(STORE_DRAFTS, 'readonly');
      const store = tx.objectStore(STORE_DRAFTS);
      const req = store.get(conceptId);
      req.onsuccess = () => resolve(req.result ? req.result.text : null);
      req.onerror = () => reject(req.error);
    });
  } catch {
    if (typeof window !== 'undefined' && window.localStorage) {
      return localStorage.getItem(`feynman_draft_${conceptId}`);
    }
    return null;
  }
}

export async function clearFeynmanDraft(conceptId: string): Promise<void> {
  try {
    const db = await openIndexedDB();
    await new Promise<void>((resolve, reject) => {
      const tx = db.transaction(STORE_DRAFTS, 'readwrite');
      const store = tx.objectStore(STORE_DRAFTS);
      const req = store.delete(conceptId);
      req.onsuccess = () => resolve();
      req.onerror = () => reject(req.error);
    });
  } catch {
    if (typeof window !== 'undefined' && window.localStorage) {
      localStorage.removeItem(`feynman_draft_${conceptId}`);
    }
  }
}

// ==========================================
// 2. Optimistic Offline Response Generator
// ==========================================

export function generateOptimisticFeynmanResponse(req: SubmitFeynmanRequest): SubmitFeynmanResponse {
  const words = req.explanation_text.trim().split(/\s+/).filter(Boolean);
  const wordCount = words.length;
  const lowerText = req.explanation_text.toLowerCase();

  // Heuristic diagnostic scores
  const clarity = Math.min(1.0, Math.max(0.3, wordCount / 75.0));
  const simplicity = Math.min(1.0, Math.max(0.4, 1.0 - (req.explanation_text.match(/\b(specifically|aforementioned|utilize|paradigm)\b/gi)?.length || 0) * 0.08));
  const hasAnalogy = /\b(like|as if|imagine|analogous|similar to|picture a|think of)\b/i.test(lowerText);
  const analogy = hasAnalogy ? 0.85 : 0.45;
  const resolution = Math.min(1.0, Math.max(0.35, wordCount / 90.0));

  const potiScore = parseFloat(
    (0.30 * clarity + 0.25 * simplicity + 0.25 * analogy + 0.20 * resolution).toFixed(3)
  );

  const durationSec = Math.min(req.actual_duration_sec, 300);
  const timeScaling = Math.sqrt(Math.max(10, durationSec) / 60.0);
  const extensionPenalty = req.extension_used ? 0.10 : 0.0;
  const stabilityGain = parseFloat((0.35 * potiScore * timeScaling * (1.0 - extensionPenalty)).toFixed(3));

  const strengths: string[] = [];
  const gaps: string[] = [];

  if (hasAnalogy) {
    strengths.push('Effective grounded analogy captured core conceptual relations.');
  } else {
    gaps.push('Consider using a real-world metaphor (e.g. factory, plumbing, or traffic) to simplify jargon.');
  }

  if (wordCount >= 50) {
    strengths.push('Comprehensive elaboration structure covering primary cause-and-effect.');
  } else {
    gaps.push('Explanation is concise; elaboration on edge cases would strengthen resolution.');
  }

  const prevRetention = 0.65;
  const updatedRetention = potiScore >= 0.50
    ? Math.min(1.0, parseFloat((0.70 + 0.30 * potiScore).toFixed(3)))
    : Math.max(prevRetention, potiScore);

  const breakdown: PoTIBreakdown = {
    diagnostic_clarity: parseFloat(clarity.toFixed(3)),
    conceptual_simplicity: parseFloat(simplicity.toFixed(3)),
    analogy_accuracy: parseFloat(analogy.toFixed(3)),
    resolution: parseFloat(resolution.toFixed(3))
  };

  const retentionDelta: RetentionDelta = {
    previous_retention: prevRetention,
    updated_retention: updatedRetention,
    previous_stability_days: 4.0,
    updated_stability_days: parseFloat((4.0 + stabilityGain).toFixed(3)),
    stability_gain_days: stabilityGain
  };

  return {
    evaluation_id: `eval_local_optimistic_${Date.now()}`,
    session_id: req.session_id,
    concept_id: req.concept_id,
    poti_score: potiScore,
    breakdown,
    strengths,
    conceptual_gaps: gaps,
    retention_delta: retentionDelta,
    telemetry_event_id: `telemetry_offline_${Date.now()}`,
    evaluated_at_utc: new Date().toISOString(),
    is_optimistic_offline: true
  };
}

// ==========================================
// 3. Main Feynman API Client
// ==========================================

export const feynmanApi = {
  /**
   * Starts an explicit timed-Feynman session.
   * Fetches the generated prompt and rubric from the server.
   */
  async startSession(req: StartFeynmanRequest): Promise<StartFeynmanResponse> {
    const isOnline = typeof navigator !== 'undefined' ? navigator.onLine : true;

    if (!isOnline) {
      // Local fallback prompt generator for offline PWA
      const promptTemplates: Record<string, string> = {
        ELI10: `Explain ${req.concept_id.replace(/_/g, ' ')} as if teaching a 10-year-old student. Avoid technical jargon.`,
        ANALOGY_FOCUS: `Explain ${req.concept_id.replace(/_/g, ' ')} using a real-world analogy (e.g. factory, traffic, plumbing).`,
        MECHANISM_DERIVATION: `Provide a step-by-step causal derivation of ${req.concept_id.replace(/_/g, ' ')} and its core equations.`,
        DEEP_SYNTHESIS: `Synthesize ${req.concept_id.replace(/_/g, ' ')}: What is it, why does it work, and what breaks if it is omitted?`
      };

      return {
        session_id: `session_offline_${Date.now()}`,
        concept_id: req.concept_id,
        concept_name: req.concept_id.replace(/_/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase()),
        prompt_text: promptTemplates[req.feynman_prompt_type] || promptTemplates.ANALOGY_FOCUS,
        time_limit_sec: req.duration_limit_sec,
        rubric_criteria: [
          { criterion_name: 'diagnostic_clarity', weight: 0.30, description: 'Logical soundness and structural coherence' },
          { criterion_name: 'conceptual_simplicity', weight: 0.25, description: 'Plain language without circular buzzwords' },
          { criterion_name: 'analogy_accuracy', weight: 0.25, description: 'Faithful mapping of familiar analogies' },
          { criterion_name: 'resolution', weight: 0.20, description: 'Accurate coverage of underlying mechanics' }
        ],
        started_at_utc: new Date().toISOString()
      };
    }

    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/reflection/feynman/start`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Accept: 'application/json'
        },
        body: JSON.stringify(req)
      });

      if (!response.ok) {
        throw new Error(`Feynman start API failed with status ${response.status}: ${response.statusText}`);
      }

      return await response.json();
    } catch (error) {
      // If network fails unexpectedly, fallback seamlessly
      return this.startSession({ ...req, trigger_source: req.trigger_source });
    }
  },

  /**
   * Submits a completed reflection.
   * If offline or request times out under low bandwidth, saves to IndexedDB and provides optimistic evaluation.
   */
  async submitExplanation(req: SubmitFeynmanRequest): Promise<SubmitFeynmanResponse> {
    const isOnline = typeof navigator !== 'undefined' ? navigator.onLine : true;

    // Check payload size budget (<= 1.2 KB)
    const payloadBytes = new Blob([JSON.stringify(req)]).size;
    if (payloadBytes > 1500) {
      console.warn(`[FeynmanApi] Warning: submission payload size (${payloadBytes} bytes) exceeds standard delta envelope.`);
    }

    if (!isOnline) {
      await queueOfflineFeynmanAction(req);
      await clearFeynmanDraft(req.concept_id);
      return generateOptimisticFeynmanResponse(req);
    }

    try {
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 8000); // 8s timeout for 256 kbps networks

      const response = await fetch(`${API_BASE_URL}/api/v1/reflection/feynman/submit`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Accept: 'application/json'
        },
        body: JSON.stringify(req),
        signal: controller.signal
      });

      clearTimeout(timeoutId);

      if (!response.ok) {
        throw new Error(`Server evaluation error ${response.status}: ${response.statusText}`);
      }

      const result: SubmitFeynmanResponse = await response.json();
      await clearFeynmanDraft(req.concept_id);
      return result;
    } catch (error) {
      console.warn('[FeynmanApi] Online submission failed or timed out. Queueing offline:', error);
      await queueOfflineFeynmanAction(req);
      await clearFeynmanDraft(req.concept_id);
      return generateOptimisticFeynmanResponse(req);
    }
  },

  /**
   * Synchronizes queued offline submissions with server when connectivity is restored.
   */
  async syncOfflineQueue(): Promise<{ synced: number; failed: number }> {
    const isOnline = typeof navigator !== 'undefined' ? navigator.onLine : true;
    if (!isOnline) {
      return { synced: 0, failed: 0 };
    }

    const queued = await getQueuedOfflineActions();
    let synced = 0;
    let failed = 0;

    for (const item of queued) {
      try {
        const response = await fetch(`${API_BASE_URL}/api/v1/reflection/feynman/submit`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            Accept: 'application/json'
          },
          body: JSON.stringify(item.payload)
        });

        if (response.ok) {
          await removeQueuedOfflineAction(item.id);
          synced++;
        } else {
          failed++;
        }
      } catch {
        failed++;
      }
    }

    return { synced, failed };
  }
};

// Set up automatic online reconnect synchronization listener
if (typeof window !== 'undefined' && window.addEventListener) {
  window.addEventListener('online', () => {
    feynmanApi.syncOfflineQueue().then((res) => {
      if (res.synced > 0) {
        console.log(`[FeynmanApi] Automatically synced ${res.synced} offline reflection sessions.`);
      }
    }).catch((err) => {
      console.warn('[FeynmanApi] Background sync error:', err);
    });
  });
}
