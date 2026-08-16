/**
 * src/types/feynman.ts
 * ====================
 * Full TypeScript interfaces and domain types for the Explicit Timed-Reflection /
 * Timed-Feynman Mode Extension.
 *
 * Conforms to PRD (F6, F7, F14), TRD (§1.1, §2.5), and Backend Telemetry Schemas.
 */

export type FeynmanDuration = 60 | 180 | 300;

export type FeynmanPromptType =
  | 'ELI10'
  | 'ANALOGY_FOCUS'
  | 'MECHANISM_DERIVATION'
  | 'DEEP_SYNTHESIS';

export type FeynmanTriggerSource =
  | 'concept_card'
  | 'retention_dashboard'
  | 'session_toolbar';

export type FeynmanModalPhase =
  | 'CONFIG'
  | 'ACTIVE'
  | 'EVALUATION'
  | 'OFFLINE_PENDING'
  | 'ERROR';

export interface RubricCriterion {
  criterion_name: string;
  weight: number;
  description: string;
}

export interface StartFeynmanRequest {
  learner_id: string;
  concept_id: string;
  duration_limit_sec: FeynmanDuration;
  feynman_prompt_type: FeynmanPromptType;
  trigger_source: FeynmanTriggerSource;
  is_explicit_trigger: true;
}

export interface StartFeynmanResponse {
  session_id: string;
  concept_id: string;
  concept_name: string;
  prompt_text: string;
  time_limit_sec: number;
  rubric_criteria: RubricCriterion[];
  started_at_utc: string;
}

export interface HesitationTelemetry {
  pause_duration_ms: number;
  keystroke_entropy: number;
  total_edit_cycles: number;
  typing_speed_wpm: number;
  first_keystroke_delay_ms?: number;
  backspace_count?: number;
  longest_pause_ms?: number;
}

export interface SubmitFeynmanRequest {
  session_id: string;
  concept_id: string;
  learner_id: string;
  explanation_text: string;
  actual_duration_sec: number;
  extension_used: boolean;
  hesitation_telemetry: HesitationTelemetry;
  trigger_source: FeynmanTriggerSource;
  is_explicit_trigger: true;
  client_timestamp_utc: string;
}

export interface PoTIBreakdown {
  diagnostic_clarity: number; // 0.0 to 1.0 (weight 0.30)
  conceptual_simplicity: number; // 0.0 to 1.0 (weight 0.25)
  analogy_accuracy: number; // 0.0 to 1.0 (weight 0.25)
  resolution: number; // 0.0 to 1.0 (weight 0.20)
}

export interface RetentionDelta {
  previous_retention: number; // 0.0 to 1.0
  updated_retention: number; // 0.0 to 1.0
  previous_stability_days: number;
  updated_stability_days: number;
  stability_gain_days: number;
}

export interface SubmitFeynmanResponse {
  evaluation_id: string;
  session_id: string;
  concept_id: string;
  poti_score: number; // 0.0 to 1.0
  breakdown: PoTIBreakdown;
  strengths: string[];
  conceptual_gaps: string[];
  retention_delta: RetentionDelta;
  telemetry_event_id: string;
  evaluated_at_utc: string;
  is_optimistic_offline?: boolean;
}

export interface TimedFeynmanTelemetryPayload {
  event_id: string;
  event_name: 'timed_feynman_reflection_event';
  telemetry_source: 'explicit_timed_feynman';
  learner_id: string;
  concept_id: string;
  concept_name?: string;
  curriculum_id?: string;
  bloom_level?: number;
  session_id: string;
  trigger_entrypoint: FeynmanTriggerSource;
  feynman_prompt_type: FeynmanPromptType;
  target_duration_seconds: number;
  actual_duration_seconds: number;
  extension_used: boolean;
  word_count: number;
  character_count: number;
  math_expression_count: number;
  poti_score: number;
  poti_breakdown: {
    diagnostic_clarity: number;
    conceptual_simplicity: number;
    analogy_accuracy: number;
    resolution: number;
  };
  elaboration_depth: number;
  decay_mitigation_factor: number;
  stability_previous_days: number;
  stability_updated_days: number;
  retention_previous_m: number;
  retention_updated_m: number;
  hesitation_telemetry: {
    pause_duration_ms: number;
    keystroke_entropy: number;
    total_edit_cycles: number;
    typing_speed_wpm: number;
  };
  is_offline_synced: boolean;
  dpdp_privacy_mode: 'standard' | 'minimized_pseudonymous';
  timestamp_utc: string;
}

export interface FeynmanSessionState {
  isOpen: boolean;
  phase: FeynmanModalPhase;
  sessionId: string | null;
  conceptId: string | null;
  conceptName: string | null;
  bloomLevel?: number;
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
  startTime: number | null;
  lastKeystrokeTime: number | null;
  hesitationMetrics: HesitationTelemetry;
}

export interface OfflineQueuedFeynmanAction {
  id: string;
  action_type: 'EXPLICIT_TIMED_FEYNMAN_SUBMISSION';
  payload: SubmitFeynmanRequest;
  created_at_utc: string;
  retry_count: number;
  size_bytes: number;
}
