export type DialogueSpeaker = 'socratic_tutor' | 'learner' | 'system';

export interface CASVerificationResult {
  engine: 'SymPy' | 'Lean4' | 'Wolfram';
  expression: string;
  is_valid: boolean;
  latex_output: string;
  execution_time_ms: number;
}

export interface SocraticMessage {
  id: string;
  speaker: DialogueSpeaker;
  text: string;
  timestamp: string;
  bloom_level?: number;
  epistemic_confidence?: number;
  cas_verification?: CASVerificationResult;
  sycophantic_drift_score?: number; // SDS_t (0.0 to 1.0)
  suggested_inquiry_chips?: string[];
  isStreaming?: boolean;
  hasAudio?: boolean;
}

export interface SocraticSession {
  sessionId: string;
  conceptId: string;
  conceptName: string;
  currentCompetence: number;
  sycophanticDriftScore: number;
  isStreaming: boolean;
  isThinking: boolean;
  messages: SocraticMessage[];
}
