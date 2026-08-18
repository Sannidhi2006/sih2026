/**
 * Domain Type Definitions for Self-Sovereign Socratic Engine
 * The Living Evidence Graph of Human Capability
 */

// ============================================================================
// 1. Evidence Vectors (7 Canonical Vectors v1 ... v7)
// ============================================================================
export interface EvidenceVectors {
  /** v1: Epistemic depth & inquiry formulation under uncertainty (0.0 - 1.0) */
  v1_questioning: number;
  /** v2: CAS/Formal oracle verified execution & problem solving (0.0 - 1.0) */
  v2_application: number;
  /** v3: Cross-domain conceptual isomorphism & analogical transfer (0.0 - 1.0) */
  v3_transfer: number;
  /** v4: Proof of Teaching Insight (PoTI) reverse-teaching score (0.0 - 1.0) */
  v4_explanation: number;
  /** v5: Productive failure perseverance & cognitive friction tolerance (0.0 - 1.0) */
  v5_failure: number;
  /** v6: Autonomous recovery & self-correction without hint leakage (0.0 - 1.0) */
  v6_recovery: number;
  /** v7: Temporal retention stability & Ebbinghaus decay resistance (0.0 - 1.0) */
  v7_time: number;
}

// ============================================================================
// 2. Cryptographic Proofs & Attestations
// ============================================================================
export interface StarkProofSeal {
  proofSystem: 'Stwo_M31_STARK' | 'Cairo_1.0' | 'Groth16_BN254';
  proofHash: string;
  pcr0EnclaveMeasurement: string;
  verified: boolean;
  issuedAt: string;
  w3cBadgeUrl?: string;
  verifierContract?: string;
}

// ============================================================================
// 3. Capability Skill Graph Nodes & Edges
// ============================================================================
export type CapabilityStatus =
  | 'Demonstrated Competence'
  | 'In Progress'
  | 'Decayed'
  | 'Locked';

export interface CapabilityNode {
  id: string;
  label: string;
  domain: 'Foundations' | 'Mathematics' | 'Machine Learning' | 'Cryptography' | 'Distributed Systems' | 'Cognitive Systems';
  status: CapabilityStatus;
  masteryScore: number; // 0.0 - 1.0
  confidenceInterval: [number, number]; // [lower, upper] e.g. [0.91, 0.97]
  evidenceVectors: EvidenceVectors;
  attestationHash: string;
  starkProofSeal: StarkProofSeal;
  prerequisites: string[];
  description: string;
  bloomLevel?: 1 | 2 | 3 | 4 | 5 | 6;
  potiScore?: number;
  x?: number;
  y?: number;
  lastAssessedAt?: string;
  halfLifeDays?: number;
}

export interface GraphEdge {
  source: string;
  target: string;
  relationship: 'prerequisite' | 'reinforces' | 'transfers_to' | 'generalizes';
  strength?: number; // 0.0 - 1.0
}

// ============================================================================
// 4. Candidate Profiles & Employer Semantic Search
// ============================================================================
export interface BlindTranscriptDialogueTurn {
  speaker: 'tutor' | 'learner';
  text: string;
  verifiedMath?: string;
  hesitationMs?: number;
}

export interface BlindTranscriptSnippet {
  topic: string;
  dialogue: BlindTranscriptDialogueTurn[];
  cognitiveTrajectory: string;
  potiScore: number;
  epistemicAuditLog: string;
}

export interface CandidateVerifiedCompetency {
  capabilityId: string;
  capabilityLabel: string;
  date: string;
  potiScore: number;
  proofHash: string;
  mode: 'UNASSISTED' | 'ADVERSARIAL_SOCRATIC_PROBE' | 'CAS_VERIFIED' | 'REVERSE_TEACHING_FEYNMAN';
}

export interface CandidateProfile {
  id: string;
  name: string;
  title: string;
  bio: string;
  avatar: string;
  pseudonym: string;
  location: string;
  matchScore: number; // 0.0 - 1.0 (94.2% -> 0.942)
  confidenceInterval: [number, number];
  demonstratedCapabilities: string[];
  aggregateEvidence: EvidenceVectors;
  attestationFingerprint: string;
  blindTranscriptSnippet: BlindTranscriptSnippet;
  starkProofSeal: StarkProofSeal;
  verifiedCompetencies: CandidateVerifiedCompetency[];
  casProofTrailsCount: number;
  overallPoTIAverage: number;
}

// ============================================================================
// 5. Socratic Dialogue & CAS Symbolic Verification
// ============================================================================
export type DialecticStage =
  | 'elenchus'
  | 'aporia'
  | 'maieutics'
  | 'thesis'
  | 'antithesis'
  | 'synthesis'
  | 'anamnesis';

export interface ChatMessage {
  id: string;
  role: 'tutor' | 'learner' | 'system' | 'assistant' | 'user';
  content: string;
  timestamp: string;
  isThinking?: boolean;
  hasAudio?: boolean;
  audioDurationSeconds?: number;
  dialecticStage?: DialecticStage;
  feynmanTriggered?: boolean;
  casVerification?: {
    engine: 'SymPy' | 'Lean4' | 'Wolfram';
    expression: string;
    isValid: boolean;
    latexOutput: string;
    executionTimeMs?: number;
  };
  epistemicConfidence?: number;
  sycophanticDriftScore?: number; // SDS_t (0.0 to 1.0)
  suggestedInquiryChips?: string[];
}

// ============================================================================
// 6. Ebbinghaus Memory Decay & Pop-Quiz Drawer
// ============================================================================
export interface DecayQuizItem {
  id: string;
  capabilityId: string;
  capabilityLabel?: string;
  prompt: string;
  options: string[];
  correctIndex: number;
  explanation: string;
  decayReboundDelta: number; // e.g. +0.35
  difficulty?: 'Introductory' | 'Intermediate' | 'Adversarial';
  targetVector?: keyof EvidenceVectors;
}

// ============================================================================
// 7. Re-exports for granular sub-module compatibility
// ============================================================================
export * from './graph';
export * from './socratic';
export * from './employer';
export * from './feynman';
export * from './decay';
