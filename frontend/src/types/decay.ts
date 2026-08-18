export interface QuizQuestionChoice {
  id: string;
  text: string;
  isCorrect: boolean;
  explanation: string;
}

export interface DecayPopQuizPayload {
  quizId: string;
  conceptId: string;
  conceptName: string;
  currentRetention: number; // e.g. 0.48
  previousHalfLifeDays: number; // e.g. 2.4
  questionText: string;
  codeSnippet?: string;
  choices: QuizQuestionChoice[];
  timeLimitSec: number;
}

export interface DecayRecoverySimulationResult {
  isCorrect: boolean;
  initialRetention: number;
  restoredRetention: number; // e.g. 0.98
  oldHalfLifeDays: number;
  newHalfLifeDays: number; // e.g. 7.8
  stabilityGainDelta: number; // e.g. +0.35
  explanation: string;
  nextRecommendedRecallUtc: string;
}
