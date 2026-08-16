# Frontend PWA Investigation & Architecture Design: Explicit Timed-Reflection / Timed-Feynman Mode

## Executive Summary
This document provides the complete architectural and UI/UX analysis for implementing the **Explicit Timed-Reflection / Timed-Feynman Mode** within the Self-Sovereign Socratic Engine's Single Adaptive Progressive Web App (PWA). 

While ambient pop-quizzes trigger automatically under critical memory decay ($M(t) < 0.50 \cdot M_0$), the **Explicit Timed-Reflection / Timed-Feynman Mode** gives learners proactive agency to test, reinforce, and verify deep conceptual understanding on-demand through structured reverse-teaching within calibrated time envelopes (60s, 180s, 300s).

---

## 1. PWA Codebase Structure & Frontend Baseline

### 1.1 Architectural Foundations (Single Adaptive PWA - R10)
As specified in `architecture.md` (§4), `PRD.md` (Features F11, F14, F16), and `TRD.md` (§1.1, §2.5), the client is architected as a **Single Adaptive PWA** built with **Vite + TypeScript + React/Modern Component Stack**:

```
pwa_frontend/ (or src/)
├── api/
│   ├── apiClient.ts                 # Base HTTP/2 & gRPC-Web client with TLS 1.3
│   ├── authApi.ts                   # OAuth 2.0 & DigiLocker identity endpoints
│   ├── dialogueApi.ts               # Socratic dialogue streaming & turn RPCs
│   ├── feynmanApi.ts                # [NEW] Timed-Reflection / Feynman API endpoints
│   └── telemetryApi.ts              # Telemetry & hesitation event logging
├── components/
│   ├── common/                      # Button, Modal, Drawer, Card, Badge, ProgressBar
│   ├── curriculum/                  # ConceptCard, DAGAccordion (Lite), PoincaréGraph (Studio)
│   ├── decay/                       # RetentionCard, DecayWarningBanner, AmbientQuizCard
│   ├── feynman/                     # [NEW] FeynmanModal, CountdownTimer, ExplanationInput, FeedbackCard
│   ├── session/                     # SocraticChatStream, MathRenderer (KaTeX), SessionToolbar
│   └── studio/                      # Desktop Studio lazy chunk (Monaco editor, Three.js Poincaré visualizer)
├── hooks/
│   ├── useConnectionTier.ts         # Multi-signal NetworkInformation detection (Lite vs Studio)
│   ├── useHesitationTracker.ts      # Biometric hesitation & cognitive friction (H_t) tracking
│   ├── useOfflineSync.ts            # IndexedDB queue & Background Sync listener
│   └── useTimedFeynman.ts           # [NEW] Countdown timer, session lifecycle, draft caching
├── store/
│   ├── curriculumStore.ts           # Cached curriculum DAGs & node mastery vectors
│   ├── dialogueStore.ts             # Active turn history & LangGraph state synchronization
│   ├── feynmanStore.ts              # [NEW] Active timed reflection session, timers, & scores
│   └── retentionStore.ts            # Retention decay values M(t), half-life S, and pop-quiz status
├── types/
│   ├── curriculum.ts                # ConceptNode, BloomTaxonomy, EdgeDefinition
│   ├── feynman.ts                   # [NEW] FeynmanSession, FeynmanEvaluation, ReflectionTelemetry
│   ├── retention.ts                 # MemoryDecayState, PopQuizIntervention
│   └── telemetry.ts                 # HesitationMetric, ActionLog
└── workers/
    ├── pwa_sw.ts                    # Workbox Service Worker caching shell & assets
    └── syncWorker.ts                # Protobuf binary delta sync engine (<= 1.2 KB / turn)
```

### 1.2 Dual-Tier UX Constraints
1. **Tier 1: Mobile Lite (Data Saver)**: Initial bundle $\le 150\text{ KB}$ (gzip), strictly optimized for 256 kbps networks. Feynman mode components in Lite tier utilize semantic HTML, CSS3 hardware-accelerated animations for the timer, and micro-KaTeX rendering.
2. **Tier 2: Desktop Studio (Rich FX)**: Dynamically imports `desktop-studio.chunk.js` ($\sim 1.2\text{ MB}$). Activates rich Feynman visual scratchpads, split-pane Markdown/LaTeX live rendering, and interactive Poincaré hyperbolic concept maps.

---

## 2. Current Ambient Decay Pop-Quiz vs Explicit Timed-Feynman Mode

| Parameter | Ambient Decay Pop-Quiz (F6 / F14) | Explicit Timed-Feynman Mode (New Extension) |
| :--- | :--- | :--- |
| **Trigger Paradigm** | Automated / System-Initiated (Passive) | Learner-Initiated / Voluntary (Active Agency) |
| **Trigger Condition** | Memory decay $M(t) < 0.50 \cdot M_0$ | User clicks explicit trigger button on Concept Card, Dashboard, or Session Toolbar |
| **Duration Limit** | Fixed micro-challenge ($15\text{ seconds}$) | Selectable time envelopes ($60\text{s}$ Express, $180\text{s}$ Standard, $300\text{s}$ Deep) |
| **Interaction Format** | Quick multiple-choice or single-step Socratic inquiry | Extended natural language elaboration / reverse-teaching prompt |
| **Target Evaluation** | Binary active recall verification ($obs_t \in \{0, 1\}$) | Multi-dimensional Proof of Teaching Insight ($\text{PoTI}$: Clarity, Simplicity, Analogy, Resolution) |
| **Telemetry Event** | `ambient_decay_popquiz_event` | `explicit_timed_feynman_event` (with `trigger_source`, `duration_seconds`, `elaboration_score`) |
| **Stability Boost** | Resets $t_0$, minor stability increase $\Delta S = +0.15$ | Major stability boost $\Delta S \propto \text{PoTI} \cdot \sqrt{\text{duration}}$ ($\Delta S \in [+0.35, +0.85]$) |

---

## 3. UI/UX Component Specifications

### 3.1 Trigger Entry Points
The explicit trigger widget is integrated into three strategic locations:

1. **Concept Card / Knowledge Node (`src/components/curriculum/ConceptCard.tsx`)**:
   - Primary action button: `🧠 Timed Feynman Reflection` (with quick-select dropdown: 1m / 3m / 5m).
   - Dynamic status indicator displaying current retention $M(t)$ and decay velocity.
   - Distinct visual state: Highlighted in amber/violet when $M(t) < 0.75 \cdot M_0$, signaling optimal reflection window.

2. **Retention Decay Dashboard (`src/components/decay/RetentionDashboard.tsx`)**:
   - Concept decay ledger showing concepts approaching critical thresholds ($M(t) < 0.75$ and $M(t) < 0.50$).
   - Quick-action table column: `[ Start Reflection ]` button next to each concept.
   - Bulk challenge feature: "Daily Feynman Sprint" (3 selected decaying concepts in 10 minutes).

3. **Socratic Learning Session Toolbar (`src/components/session/SessionToolbar.tsx`)**:
   - Pinned action button in chat header: `⚡ Feynman Challenge`.
   - Allows learner to immediately transition from guided Socratic tutoring into unassisted reverse-teaching to cement active understanding.

```
+-------------------------------------------------------------------------------+
|  Concept: Backpropagation & Chain Rule (Bloom Level: 4 - Analysis)            |
|  Mastery: 88%  |  Retention M(t): 64% [Decaying]  |  Half-Life S: 4.2 days    |
+-------------------------------------------------------------------------------+
|  [ ⚡ Start Socratic Dialogue ]      [ 🧠 Timed Feynman Mode (3m) ▼ ]         |
+-------------------------------------------------------------------------------+
```

---

### 3.2 Timed Feynman Modal / Interactive View (`TimedFeynmanModal.tsx`)

The interactive reflection view consists of four distinct operational states:

#### State A: Configuration & Pre-Flight
- **Concept Context**: Title, Bloom level, key prerequisite anchors.
- **Duration Selector**: 
  - `⚡ 1 min` (Micro-Elaboration — Core intuition only)
  - `🎯 3 min` (Standard Feynman — Explanation + 1 real-world analogy) [Default]
  - `🔬 5 min` (Deep Synthesis — Step-by-step causal derivation)
- **Target Persona Prompt**:
  - *"Explain this concept as if teaching a 10-year-old middle school student."*
  - *"Explain using a real-world analogy without relying on domain jargon."*
  - *"Explain the exact failure mode that occurs if this step is omitted."*
- **Action**: `[ Begin Timed Reflection ]` (Triggers countdown on click).

#### State B: Active Countdown & Elaboration
- **Header**:
  - Floating circular/linear countdown timer (Green for $>50\%$, Amber for $20\%-50\%$, Pulsing Red for $<20\%$).
  - Audible/haptic warning tick at $30\text{s}$ and $10\text{s}$ remaining (toggleable in accessibility settings).
- **Prompt Banner**: High-contrast, persistent prompt card with target question/constraints.
- **Elaboration Input Surface**:
  - Distraction-free textarea with auto-expanding height.
  - Live character/word count and estimated reading grade level index.
  - Micro-KaTeX inline math preview ($...$ / $$...$$) with zero latency.
  - Hesitation telemetry hook capturing keystroke timing, pause intervals, and backspace frequency (compliant with DPDP zero-targeting privacy standards).
- **Controls**:
  - `[ Submit Explanation Early ]` (Primary action)
  - `[ +30s Extension ]` (One-time emergency extension, penalized by $-5\%$ in duration score)
  - `[ Cancel / Abort ]` (Prompts confirmation; records aborted attempt telemetry)

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  🧠 Timed Feynman Challenge: Backpropagation                                 │
│  ⏱️ Time Remaining: [ 01:42 ]  ██████████████░░░░░░░░  (Target: 3 min)        │
├──────────────────────────────────────────────────────────────────────────────┤
│  PROMPT:                                                                     │
│  "Explain how error gradients flow backward through a computational graph    │
│   to someone who only knows basic algebra. Use the analogy of a factory."     │
├──────────────────────────────────────────────────────────────────────────────┤
│  YOUR EXPLANATION:                                                           │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │ Imagine a toy factory where each worker adjusts a machine dial. If a  │  │
│  │ broken toy comes out at the end, the supervisor checks how much each   │  │
│  │ dial contributed to the defect. The Chain Rule is like working         │  │
│  │ backward from the packing line to the first machine...                 │  │
│  │                                                                        │  │
│  └────────────────────────────────────────────────────────────────────────┘  │
│  Words: 68 | Math: None | Status: Tracking active cadence                    │
├──────────────────────────────────────────────────────────────────────────────┤
│  [ ⏸️ Pause ]          [ +30s (1 left) ]             [ 🚀 Submit Explanation ] │
└──────────────────────────────────────────────────────────────────────────────┘
```

#### State C: AI Evaluation & PoTI Scoring (Sub-Second SLA)
- Immediately upon submission or timer expiration ($T_{\text{turn}} \le 1200\text{ms}$ SLA), the client renders an animated evaluation card.
- Displays normalized Proof of Teaching Insight ($\text{PoTI} \in [0.0, 1.0]$):
  - **Diagnostic Clarity ($C_k \times 0.30$)**: Structural soundness of reasoning.
  - **Conceptual Simplicity ($S_k \times 0.25$)**: Absence of circular jargon.
  - **Analogy Accuracy ($A_k \times 0.25$)**: Grounding in familiar domain mappings.
  - **Resolution ($R_k \times 0.20$)**: Accurate coverage of core mechanisms.
- **Qualitative Feedback**:
  - Strengths: *"Excellent use of the assembly line analogy to capture partial derivatives."*
  - Gaps: *"Missing explanation of learning rate — how big is each adjustment step?"*
- **Retention Impact**:
  - Memory Stability $S$: $+0.65\text{ days}$ ($4.2\text{d} \to 4.85\text{d}$).
  - Current Retention $M(t)$: Restored to $98\%$.

#### State D: Offline & Low-Bandwidth Fallback
- If the student is offline (detected via `navigator.onLine === false` or 256 kbps timeout):
  - Session executes 100% locally with offline countdown timer.
  - Explanation and hesitation metrics are stored in IndexedDB `offline_action_queue` with schema `EXPLICIT_TIMED_FEYNMAN_SUBMISSION`.
  - Local optimistic heuristics provide instant feedback on length and structure; full server PoTI evaluation is scheduled for sync on reconnect ($\le 2.0\text{s}$).

---

## 4. API Client & Data Transport Architecture

### 4.1 REST / RPC Endpoint Interfaces (`src/api/feynmanApi.ts`)

```typescript
// Types for Timed-Feynman Session Lifecycle

export interface StartFeynmanRequest {
  concept_id: string;
  duration_limit_sec: 60 | 180 | 300;
  feynman_prompt_type: 'ELI10' | 'ANALOGY_FOCUS' | 'MECHANISM_DERIVATION' | 'DEEP_SYNTHESIS';
  trigger_source: 'concept_card' | 'retention_dashboard' | 'session_toolbar';
  is_explicit_trigger: true;
}

export interface StartFeynmanResponse {
  session_id: string;
  concept_id: string;
  concept_name: string;
  prompt_text: string;
  time_limit_sec: number;
  rubric_criteria: {
    name: string;
    weight: number;
    description: string;
  }[];
  started_at_utc: string;
}

export interface SubmitFeynmanRequest {
  session_id: string;
  concept_id: string;
  learner_id: string;
  explanation_text: string;
  actual_duration_sec: number;
  extension_used: boolean;
  hesitation_telemetry: {
    pause_duration_ms: number;
    keystroke_entropy: number;
    total_edit_cycles: number;
    typing_speed_wpm: number;
  };
  trigger_source: 'concept_card' | 'retention_dashboard' | 'session_toolbar';
  is_explicit_trigger: true;
  client_timestamp_utc: string;
}

export interface SubmitFeynmanResponse {
  evaluation_id: string;
  poti_score: number; // 0.0 to 1.0
  breakdown: {
    diagnostic_clarity: number;
    conceptual_simplicity: number;
    analogy_accuracy: number;
    resolution: number;
  };
  strengths: string[];
  conceptual_gaps: string[];
  retention_delta: {
    previous_retention: number;
    updated_retention: number;
    stability_gain_days: number;
  };
  telemetry_event_id: string;
}
```

### 4.2 API Client Implementation Sketch (`src/api/feynmanApi.ts`)

```typescript
import { apiClient } from './apiClient';
import { StartFeynmanRequest, StartFeynmanResponse, SubmitFeynmanRequest, SubmitFeynmanResponse } from '../types/feynman';
import { queueOfflineAction } from '../services/offlineStorage';

export const feynmanApi = {
  async startSession(req: StartFeynmanRequest): Promise<StartFeynmanResponse> {
    const res = await apiClient.post<StartFeynmanResponse>('/api/v1/reflection/feynman/start', req);
    return res.data;
  },

  async submitExplanation(req: SubmitFeynmanRequest): Promise<SubmitFeynmanResponse> {
    if (!navigator.onLine) {
      // Queue for background Protobuf sync under 256 kbps envelope
      await queueOfflineAction('EXPLICIT_TIMED_FEYNMAN_SUBMISSION', req);
      return generateOptimisticFeynmanResponse(req);
    }
    const res = await apiClient.post<SubmitFeynmanResponse>('/api/v1/reflection/feynman/submit', req);
    return res.data;
  }
};
```

---

## 5. State Management Design (`src/store/feynmanStore.ts`)

```typescript
import { create } from 'zustand';
import { StartFeynmanResponse, SubmitFeynmanResponse } from '../types/feynman';

interface FeynmanState {
  // Active session state
  isOpen: boolean;
  sessionId: string | null;
  conceptId: string | null;
  conceptName: string | null;
  promptText: string | null;
  timeLimitSec: number;
  timeRemainingSec: number;
  isRunning: boolean;
  isPaused: boolean;
  explanationText: string;
  extensionUsed: boolean;
  evaluationResult: SubmitFeynmanResponse | null;
  isSubmitting: boolean;

  // Actions
  openSessionModal: (conceptId: string, conceptName: string) => void;
  closeSessionModal: () => void;
  startSession: (config: { durationLimit: 60 | 180 | 300; promptType: string; triggerSource: string }) => Promise<void>;
  updateExplanation: (text: string) => void;
  decrementTimer: () => void;
  applyExtension: () => void;
  submitSession: () => Promise<void>;
  resetSession: () => void;
}
```

---

## 6. Implementation Plan & File Change Register

| File Path | Action | Description |
| :--- | :---: | :--- |
| `src/types/feynman.ts` | **Create** | TypeScript interfaces for request/response payloads, PoTI breakdown, telemetry models, and UI state. |
| `src/api/feynmanApi.ts` | **Create** | API client methods for `/api/v1/reflection/feynman/start` and `/submit` with offline fallback. |
| `src/store/feynmanStore.ts` | **Create** | Reactive Zustand state store managing session modal, live timer, input state, and evaluation results. |
| `src/components/feynman/TimedFeynmanModal.tsx` | **Create** | Primary interactive dialog container handling multi-phase lifecycle (Pre-flight, Active, Result). |
| `src/components/feynman/FeynmanCountdownTimer.tsx` | **Create** | High-performance CSS/SVG circular progress countdown timer with color shift and warning ticks. |
| `src/components/feynman/FeynmanExplanationInput.tsx` | **Create** | Textarea with live KaTeX rendering, word count, and integrated hesitation tracker hooks. |
| `src/components/feynman/FeynmanFeedbackCard.tsx` | **Create** | PoTI score visualizer (Clarity, Simplicity, Analogy, Resolution), feedback list, and retention delta animation. |
| `src/components/feynman/FeynmanTriggerButton.tsx` | **Create** | Reusable button component with quick duration dropdown for embedding across views. |
| `src/components/curriculum/ConceptCard.tsx` | **Modify** | Embed `FeynmanTriggerButton` on concept nodes with decay warning states. |
| `src/components/decay/RetentionDashboard.tsx` | **Modify** | Add explicit reflection action triggers to decaying concept ledger. |
| `src/components/session/SessionToolbar.tsx` | **Modify** | Add quick Feynman reflection trigger button to Socratic chat session header. |
| `src/services/telemetryService.ts` | **Modify** | Add dedicated logging for `explicit_timed_feynman` metric events distinguishing them from ambient quizzes. |
| `src/services/offlineSyncService.ts` | **Modify** | Register `EXPLICIT_TIMED_FEYNMAN_SUBMISSION` in IndexedDB action queue and Protobuf delta sync encoder. |

---

## 7. Verification & Testing Strategy

1. **Component Unit Tests (`tests/frontend/feynman_components.test.tsx`)**:
   - Verify modal opens on trigger button click with correct pre-bound concept metadata.
   - Verify countdown timer decrements accurately and auto-submits on $t = 0$.
   - Verify 30s extension button adds 30 seconds and disables further extensions.
   - Verify KaTeX math previews render correctly without blocking typing cadence.
2. **State & Store Tests (`tests/frontend/feynman_store.test.ts`)**:
   - Assert `startSession` initializes timer, cleared explanation, and sets `isRunning = true`.
   - Assert `submitSession` captures exact duration, keystroke telemetry, and calls API endpoint.
   - Assert distinct telemetry event `explicit_timed_feynman` is emitted.
3. **Offline & Low-Bandwidth Simulation (`tests/frontend/offline_feynman.test.ts`)**:
   - Simulate `navigator.onLine = false`; assert submission queues into IndexedDB `offline_action_queue`.
   - Verify payload size remains $\le 1.2\text{ KB}$ for Protobuf delta sync, respecting 256 kbps budget.
