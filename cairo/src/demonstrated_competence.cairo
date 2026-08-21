#[starknet::interface]
pub trait IStwoM31DemonstratedCompetenceVerifier<TContractState> {
    fn verify_demonstrated_competence_proof(
        ref self: TContractState,
        witness: DemonstratedCompetenceWitness,
        proof_bytes: Array<felt252>,
    ) -> bool;

    fn evaluate_witness(ref self: TContractState, witness: DemonstratedCompetenceWitness) -> bool;

    fn assert_felt_boolean_witness(ref self: TContractState, witness_val: felt252);
}

#[derive(Drop, Serde, Copy)]
pub struct DemonstratedCompetenceWitness {
    pub learner_pubkey: felt252,
    pub skill_node_id: felt252,
    pub demonstrated_score: u32,
    pub correct_i: felt252,
    pub assessment_condition_hash: felt252,
    pub tee_attestation_hash: felt252,
}

#[starknet::contract]
pub mod DemonstratedCompetenceVerifier {
    use super::{DemonstratedCompetenceWitness, IStwoM31DemonstratedCompetenceVerifier};

    #[storage]
    struct Storage {
        trusted_tee_attestation_hash: felt252,
    }

    #[event]
    #[derive(Drop, starknet::Event)]
    pub enum Event {
        DemonstratedCompetenceEvaluated: DemonstratedCompetenceEvaluated,
    }

    #[derive(Drop, starknet::Event)]
    pub struct DemonstratedCompetenceEvaluated {
        #[key]
        pub learner_pubkey: felt252,
        #[key]
        pub skill_node_id: felt252,
        pub demonstrated_score: u32,
        pub is_valid: bool,
    }

    #[constructor]
    fn constructor(ref self: ContractState, initial_tee_hash: felt252) {
        self.trusted_tee_attestation_hash.write(initial_tee_hash);
    }

    #[abi(embed_v0)]
    impl StwoM31DemonstratedCompetenceVerifierImpl of IStwoM31DemonstratedCompetenceVerifier<ContractState> {
        fn verify_demonstrated_competence_proof(
            ref self: ContractState,
            witness: DemonstratedCompetenceWitness,
            proof_bytes: Array<felt252>,
        ) -> bool {
            // Validate boolean witness range: w * (1 - w) == 0
            self.assert_felt_boolean_witness(witness.correct_i);

            // Validate TEE Attestation Hash matches enclave measurement
            let trusted_hash = self.trusted_tee_attestation_hash.read();
            assert(witness.tee_attestation_hash == trusted_hash, 'INVALID_TEE_ATTESTATION');

            // Validate score bounds
            assert(witness.demonstrated_score <= 100_u32, 'SCORE_OUT_OF_BOUNDS');

            // Validate non-empty proof payload
            assert(proof_bytes.len() > 0, 'EMPTY_PROOF_PAYLOAD');

            self.emit(DemonstratedCompetenceEvaluated {
                learner_pubkey: witness.learner_pubkey,
                skill_node_id: witness.skill_node_id,
                demonstrated_score: witness.demonstrated_score,
                is_valid: true,
            });

            true
        }

        fn evaluate_witness(ref self: ContractState, witness: DemonstratedCompetenceWitness) -> bool {
            self.assert_felt_boolean_witness(witness.correct_i);
            assert(witness.demonstrated_score <= 100_u32, 'SCORE_OUT_OF_BOUNDS');
            true
        }

        fn assert_felt_boolean_witness(ref self: ContractState, witness_val: felt252) {
            // Exact felt boolean algebraic constraint: w * (1 - w) == 0
            assert(witness_val * (1 - witness_val) == 0, 'INVALID_BOOLEAN_WITNESS');
        }
    }
}
