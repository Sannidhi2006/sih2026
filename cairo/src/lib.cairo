pub mod demonstrated_competence;

pub use demonstrated_competence::{
    DemonstratedCompetenceWitness,
    DemonstratedCompetenceVerifier,
    IStwoM31DemonstratedCompetenceVerifier,
};

#[derive(Drop, Serde, Copy)]
pub struct DemonstratedCompetenceEvidenceVectorScores {
    pub questioning_v1: u32,
    pub application_v2: u32,
    pub transfer_v3: u32,
    pub explanation_v4: u32,
    pub failure_v5: u32,
    pub recovery_v6: u32,
    pub time_decay_v7: u32,
}

#[derive(Drop, Serde)]
pub struct DemonstratedCompetenceRecord {
    pub skill_node_id: felt252,
    pub learner_pubkey: felt252,
    pub scores: DemonstratedCompetenceEvidenceVectorScores,
    pub assessment_condition_hash: felt252,
    pub tee_attestation_hash: felt252,
}

pub fn assert_felt_boolean_range(witness_val: felt252) {
    assert(witness_val * (1 - witness_val) == 0, 'INVALID_BOOLEAN_WITNESS');
}
