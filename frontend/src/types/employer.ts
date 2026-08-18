import { SevenEvidenceVectors, CryptographicProofMetadata } from './graph';

export interface CandidateEvidenceChain {
  node_id: string;
  node_title: string;
  competence_date: string;
  poti_score: number;
  decay_adjusted_competence: number;
  assessment_conditions: string;
  proof_metadata: CryptographicProofMetadata;
}

export interface BlindedTranscriptExcerpt {
  turn_number: number;
  total_turns: number;
  evidence_chain_id: string;
  tutor_probe: string;
  candidate_response: string;
  hesitation_pause_sec: number;
  typing_speed_wpm: number;
  edit_cycles: number;
  autonomous_recovery_rate: number;
}

export interface VerifiedCandidate {
  id: string;
  name: string;
  handle: string;
  pseudonym_id: string;
  avatar_url?: string;
  headline: string;
  location: string;
  match_score: number; // 0.0 - 1.0 calculated against search query
  confidence_interval_95: [number, number];
  demonstrated_skills_count: number;
  overall_poti_average: number;
  evidence_vectors: SevenEvidenceVectors;
  verified_competencies: CandidateEvidenceChain[];
  cas_proof_trails_count: number;
  w3c_badge_url: string;
  bio: string;
  attestation: {
    prover_substrate: string;
    tee_hardware_root: string;
    enclave_measurement_pcr0: string;
    signature: string;
    attestation_status: 'CRYPTOGRAPHICALLY_VERIFIED' | 'REVOKED' | 'INVALID_MEASUREMENT';
    verified_at_utc: string;
  };
  blinded_transcript?: BlindedTranscriptExcerpt;
}

export interface EmployerSearchFilter {
  query: string;
  minCompetenceScore: number;
  minPoTIScore: number;
  minEvidenceVectors: Partial<SevenEvidenceVectors>;
  selectedCategories: string[];
}
