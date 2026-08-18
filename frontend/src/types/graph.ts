export type SkillNodeState =
  | 'DEMONSTRATED_COMPETENCE'
  | 'IN_PROGRESS'
  | 'DECAY_WARNING'
  | 'LOCKED';

export interface SevenEvidenceVectors {
  v1_questioning: number;      // 0.0 - 1.0 (Epistemic depth & inquiry)
  v2_application: number;      // 0.0 - 1.0 (CAS verified problem solving)
  v3_transfer: number;         // 0.0 - 1.0 (Cross-domain concept mapping)
  v4_explanation: number;      // 0.0 - 1.0 (PoTI reverse-teaching score)
  v5_struggle: number;         // 0.0 - 1.0 (Productive failure perseverance)
  v6_recovery: number;         // 0.0 - 1.0 (Self-correction without direct hint leakage)
  v7_temporal_retention: number; // 0.0 - 1.0 (Ebbinghaus memory curve)
}

export interface CryptographicProofMetadata {
  proof_system: 'Stwo_M31_STARK' | 'Cairo_1.0_AIR';
  proof_hash: string;
  pcr0_enclave_measurement: string;
  w3c_vc_id: string;
  issued_at_utc: string;
  verification_status: 'VERIFIED' | 'PENDING' | 'INVALID';
  contract_address?: string;
}

export interface SkillNode {
  id: string;
  title: string;
  category: 'Foundations' | 'Mathematics' | 'Machine Learning' | 'Cryptography' | 'Cognitive Systems' | 'Software Eng';
  bloom_level: 1 | 2 | 3 | 4 | 5 | 6;
  state: SkillNodeState;
  pykt_probability: number;    // 0.0 - 1.0
  poti_score?: number;         // 0.0 - 1.0 (Proof of Teaching Insight)
  evidence_vectors: SevenEvidenceVectors;
  prerequisites: string[];     // IDs of dependency nodes
  proof_metadata?: CryptographicProofMetadata;
  x: number;                   // Visual graph layout X coordinate
  y: number;                   // Visual graph layout Y coordinate
  description: string;
}

export interface SkillGraphEdge {
  source: string;
  target: string;
  strength: number;
}

export interface SkillGraphData {
  nodes: SkillNode[];
  edges: SkillGraphEdge[];
}
