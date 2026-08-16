/**
 * src/store/feynmanStore.ts
 * =========================
 * Reactive state management store for the Explicit Timed-Reflection / Timed-Feynman Mode.
 *
 * Implements:
 * - Active session lifecycle (CONFIG -> ACTIVE -> EVALUATION)
 * - Precision countdown timer and auto-submit trigger on expiration
 * - Live hesitation telemetry tracking (pause durations, edit cycles, entropy)
 * - Draft preservation and offline queueing integration
 * - Modern React 18+ useSyncExternalStore hook with zero external dependencies
 */

import { useSyncExternalStore } from 'react';
import {
  FeynmanDuration,
  FeynmanPromptType,
  FeynmanTriggerSource,
  FeynmanModalPhase,
  RubricCriterion,
  HesitationTelemetry,
  SubmitFeynmanResponse
} from '../types/feynman';
import {
  feynmanApi,
  saveFeynmanDraft,
  loadFeynmanDraft,
  clearFeynmanDraft
} from '../services/feynmanApi';

export interface FeynmanStoreState {
  isOpen: boolean;
  phase: FeynmanModalPhase;
  sessionId: string | null;
  conceptId: string | null;
  conceptName: string | null;
  bloomLevel: number;
  promptType: FeynmanPromptType;
  promptText: string | null;
  timeLimitSec: number;
  timeRemainingSec: number;
  isRunning: boolean;
  isPaused: boolean;
  explanationText: string;
  extensionUsed: boolean;
  canExtend: boolean;
  isSubmitting: boolean;
  evaluationResult: SubmitFeynmanResponse | null;
  errorMessage: string | null;
  triggerSource: FeynmanTriggerSource;
  rubricCriteria: RubricCriterion[];
  startTime: number | null;
  lastKeystrokeTime: number | null;
  pauseDurationMs: number;
  keystrokeCount: number;
  backspaceCount: number;
  totalEditCycles: number;
  characterEntropyAccumulator: Record<string, number>;
  hesitationMetrics: HesitationTelemetry;
}

const INITIAL_STATE: FeynmanStoreState = {
  isOpen: false,
  phase: 'CONFIG',
  sessionId: null,
  conceptId: null,
  conceptName: null,
  bloomLevel: 3,
  promptType: 'ANALOGY_FOCUS',
  promptText: null,
  timeLimitSec: 180,
  timeRemainingSec: 180,
  isRunning: false,
  isPaused: false,
  explanationText: '',
  extensionUsed: false,
  canExtend: true,
  isSubmitting: false,
  evaluationResult: null,
  errorMessage: null,
  triggerSource: 'concept_card',
  rubricCriteria: [
    { criterion_name: 'diagnostic_clarity', weight: 0.30, description: 'Logical soundness and structural coherence' },
    { criterion_name: 'conceptual_simplicity', weight: 0.25, description: 'Plain language without circular buzzwords' },
    { criterion_name: 'analogy_accuracy', weight: 0.25, description: 'Faithful mapping of familiar analogies' },
    { criterion_name: 'resolution', weight: 0.20, description: 'Accurate coverage of underlying mechanics' }
  ],
  startTime: null,
  lastKeystrokeTime: null,
  pauseDurationMs: 0,
  keystrokeCount: 0,
  backspaceCount: 0,
  totalEditCycles: 0,
  characterEntropyAccumulator: {},
  hesitationMetrics: {
    pause_duration_ms: 0,
    keystroke_entropy: 0.0,
    total_edit_cycles: 0,
    typing_speed_wpm: 0.0,
    backspace_count: 0
  }
};

class FeynmanStoreManager {
  private state: FeynmanStoreState = { ...INITIAL_STATE };
  private listeners = new Set<() => void>();
  private timerInterval: any = null;

  public getState = (): FeynmanStoreState => this.state;

  public setState = (partial: Partial<FeynmanStoreState> | ((prev: FeynmanStoreState) => Partial<FeynmanStoreState>)) => {
    const nextPartial = typeof partial === 'function' ? partial(this.state) : partial;
    this.state = { ...this.state, ...nextPartial };
    this.notify();
  };

  public subscribe = (listener: () => void): (() => void) => {
    this.listeners.add(listener);
    return () => this.listeners.delete(listener);
  };

  private notify() {
    this.listeners.forEach((listener) => {
      try {
        listener();
      } catch (err) {
        console.error('[FeynmanStore] Error in listener:', err);
      }
    });
  }

  // ==========================================
  // Actions
  // ==========================================

  public openSessionModal = async (
    conceptId: string,
    conceptName: string,
    triggerSource: FeynmanTriggerSource = 'concept_card',
    defaultDuration: FeynmanDuration = 180,
    bloomLevel: number = 3
  ) => {
    this.stopTimer();

    // Check for cached draft
    let cachedDraft = '';
    try {
      cachedDraft = (await loadFeynmanDraft(conceptId)) || '';
    } catch {
      // Ignored
    }

    this.setState({
      ...INITIAL_STATE,
      isOpen: true,
      phase: 'CONFIG',
      conceptId,
      conceptName,
      triggerSource,
      timeLimitSec: defaultDuration,
      timeRemainingSec: defaultDuration,
      bloomLevel,
      explanationText: cachedDraft
    });
  };

  public closeSessionModal = () => {
    this.stopTimer();
    this.setState({ isOpen: false, isRunning: false });
  };

  public setPromptType = (promptType: FeynmanPromptType) => {
    this.setState({ promptType });
  };

  public setDurationLimit = (duration: FeynmanDuration) => {
    this.setState({
      timeLimitSec: duration,
      timeRemainingSec: duration
    });
  };

  public startSession = async (learnerId: string = 'learner_local') => {
    const { conceptId, timeLimitSec, promptType, triggerSource } = this.state;
    if (!conceptId) return;

    this.setState({ isSubmitting: true, errorMessage: null });

    try {
      const response = await feynmanApi.startSession({
        learner_id: learnerId,
        concept_id: conceptId,
        duration_limit_sec: timeLimitSec as FeynmanDuration,
        feynman_prompt_type: promptType,
        trigger_source: triggerSource,
        is_explicit_trigger: true
      });

      const now = Date.now();
      this.setState({
        phase: 'ACTIVE',
        sessionId: response.session_id,
        conceptName: response.concept_name || this.state.conceptName,
        promptText: response.prompt_text,
        rubricCriteria: response.rubric_criteria || this.state.rubricCriteria,
        timeLimitSec: response.time_limit_sec || timeLimitSec,
        timeRemainingSec: response.time_limit_sec || timeLimitSec,
        isRunning: true,
        isPaused: false,
        isSubmitting: false,
        startTime: now,
        lastKeystrokeTime: now,
        pauseDurationMs: 0,
        keystrokeCount: 0,
        backspaceCount: 0,
        totalEditCycles: 0,
        characterEntropyAccumulator: {},
        extensionUsed: false,
        canExtend: true
      });

      this.startTimer();
    } catch (error: any) {
      this.setState({
        isSubmitting: false,
        errorMessage: error?.message || 'Failed to initialize Feynman session.'
      });
    }
  };

  public updateExplanation = (text: string) => {
    const { conceptId, lastKeystrokeTime, pauseDurationMs, totalEditCycles } = this.state;
    const now = Date.now();

    let additionalPause = 0;
    if (lastKeystrokeTime && now - lastKeystrokeTime > 1500) {
      additionalPause = now - lastKeystrokeTime;
    }

    this.setState({
      explanationText: text,
      lastKeystrokeTime: now,
      pauseDurationMs: pauseDurationMs + additionalPause,
      totalEditCycles: totalEditCycles + 1
    });

    if (conceptId) {
      saveFeynmanDraft(conceptId, text).catch(() => {});
    }
  };

  public recordKeystroke = (key: string) => {
    const { keystrokeCount, backspaceCount, characterEntropyAccumulator } = this.state;
    const nextMap = { ...characterEntropyAccumulator };
    nextMap[key] = (nextMap[key] || 0) + 1;

    this.setState({
      keystrokeCount: keystrokeCount + 1,
      backspaceCount: key === 'Backspace' ? backspaceCount + 1 : backspaceCount,
      characterEntropyAccumulator: nextMap
    });
  };

  public applyExtension = () => {
    if (!this.state.canExtend || this.state.extensionUsed) return;

    this.setState((prev) => ({
      timeRemainingSec: prev.timeRemainingSec + 30,
      timeLimitSec: prev.timeLimitSec + 30,
      extensionUsed: true,
      canExtend: false
    }));
  };

  public pauseTimer = () => {
    this.stopTimer();
    this.setState({ isPaused: true, isRunning: false });
  };

  public resumeTimer = () => {
    this.setState({ isPaused: false, isRunning: true });
    this.startTimer();
  };

  public tickTimer = () => {
    const { timeRemainingSec, isRunning, isPaused } = this.state;
    if (!isRunning || isPaused) return;

    if (timeRemainingSec <= 1) {
      this.stopTimer();
      this.setState({ timeRemainingSec: 0, isRunning: false });
      // Auto-submit when time expires
      this.submitSession();
    } else {
      this.setState({ timeRemainingSec: timeRemainingSec - 1 });
    }
  };

  public submitSession = async (learnerId: string = 'learner_local') => {
    this.stopTimer();
    const {
      sessionId,
      conceptId,
      explanationText,
      startTime,
      timeLimitSec,
      extensionUsed,
      triggerSource,
      pauseDurationMs,
      keystrokeCount,
      backspaceCount,
      totalEditCycles,
      characterEntropyAccumulator
    } = this.state;

    if (!sessionId || !conceptId) return;

    const actualDuration = startTime ? Math.max(1, Math.round((Date.now() - startTime) / 1000)) : timeLimitSec;
    const words = explanationText.trim().split(/\s+/).filter(Boolean);
    const wpm = actualDuration > 0 ? Math.round((words.length / actualDuration) * 60) : 0;

    // Calculate keystroke entropy: -sum(p * log2(p))
    let entropy = 0.0;
    if (keystrokeCount > 0) {
      for (const count of Object.values(characterEntropyAccumulator)) {
        const p = count / keystrokeCount;
        if (p > 0) {
          entropy -= p * Math.log2(p);
        }
      }
      entropy = parseFloat(entropy.toFixed(3));
    }

    const hesitationTelemetry: HesitationTelemetry = {
      pause_duration_ms: pauseDurationMs,
      keystroke_entropy: entropy,
      total_edit_cycles: totalEditCycles,
      typing_speed_wpm: wpm,
      backspace_count: backspaceCount
    };

    this.setState({
      isSubmitting: true,
      errorMessage: null,
      hesitationMetrics: hesitationTelemetry
    });

    try {
      const response = await feynmanApi.submitExplanation({
        session_id: sessionId,
        concept_id: conceptId,
        learner_id: learnerId,
        explanation_text: explanationText,
        actual_duration_sec: actualDuration,
        extension_used: extensionUsed,
        hesitation_telemetry: hesitationTelemetry,
        trigger_source: triggerSource,
        is_explicit_trigger: true,
        client_timestamp_utc: new Date().toISOString()
      });

      if (conceptId) {
        await clearFeynmanDraft(conceptId);
      }

      this.setState({
        phase: response.is_optimistic_offline ? 'OFFLINE_PENDING' : 'EVALUATION',
        evaluationResult: response,
        isSubmitting: false,
        isRunning: false
      });
    } catch (error: any) {
      this.setState({
        phase: 'ERROR',
        isSubmitting: false,
        errorMessage: error?.message || 'Failed to submit Feynman explanation.'
      });
    }
  };

  public resetSession = () => {
    this.stopTimer();
    this.setState({ ...INITIAL_STATE });
  };

  public retrySession = () => {
    const { conceptId, conceptName, triggerSource, timeLimitSec, bloomLevel } = this.state;
    this.resetSession();
    if (conceptId && conceptName) {
      this.openSessionModal(conceptId, conceptName, triggerSource, timeLimitSec as FeynmanDuration, bloomLevel);
    }
  };

  private startTimer() {
    this.stopTimer();
    this.timerInterval = setInterval(() => {
      this.tickTimer();
    }, 1000);
  }

  private stopTimer() {
    if (this.timerInterval) {
      clearInterval(this.timerInterval);
      this.timerInterval = null;
    }
  }
}

// Singleton store instance
export const feynmanStore = new FeynmanStoreManager();

/**
 * Custom React Hook for connecting any component to the Feynman store.
 */
export function useFeynmanStore(): [FeynmanStoreState, FeynmanStoreManager] {
  const state = useSyncExternalStore(
    feynmanStore.subscribe,
    feynmanStore.getState,
    feynmanStore.getState
  );
  return [state, feynmanStore];
}
