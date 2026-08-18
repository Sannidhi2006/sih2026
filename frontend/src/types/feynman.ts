export type FeynmanPersona = 'eli10' | 'analogy' | 'causal_derivation' | 'failure_mode';

export interface PoTIBreakdown {
  overall_score: number; // 0.0 - 1.0
  clarity_score: number; // C_k
  repair_score: number; // R_k
  logic_score: number; // L_k
  sycophancy_penalty: number; // S_k
  formula_repr: string;
  feedback_points: string[];
}

export interface FeynmanSessionState {
  conceptId: string;
  conceptName: string;
  timeLimitSec: number;
  remainingTimeSec: number;
  persona: FeynmanPersona;
  explanationText: string;
  isEvaluating: boolean;
  evaluationResult: PoTIBreakdown | null;
  phase: 'CONFIG' | 'ACTIVE' | 'EVALUATION' | 'COMPLETE';
}
