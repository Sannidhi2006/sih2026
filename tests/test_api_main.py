"""
tests/test_api_main.py
======================
Unit & Integration Tests for Unified FastAPI Application Route Handlers.
Direct handler testing avoiding optional external httpx testclient dependencies.
"""

import pytest

from src.api.main import (
    CapabilityEvaluationRequest,
    CreateSessionRequest,
    DialogueTurnRequest,
    FeynmanEvaluationRequest,
    IssueCredentialRequest,
    RetentionStatusRequest,
    create_session,
    evaluate_capability,
    evaluate_feynman_reflection,
    execute_dialogue_turn,
    get_health,
    get_retention_status,
    issue_w3c_credential,
    verify_w3c_credential,
)


class TestFastAPIRouteHandlers:
    def test_healthz_endpoint(self):
        data = get_health()
        assert data["status"] == "UP"
        assert data["service"] == "socratic-engine-api"
        assert data["checkpointer"]["status"] == "UP"

    def test_dialogue_session_lifecycle(self):
        # 1. Create session
        req_init = CreateSessionRequest(dialogue_id="api_test_session_01", learner_id="learner_42")
        init_data = create_session(req_init)
        assert init_data["status"] == "INITIALIZED"
        assert init_data["dialogue_id"] == "api_test_session_01"

        # 2. Execute turn
        req_turn = DialogueTurnRequest(
            dialogue_id="api_test_session_01",
            learner_utterance="Why does LayerNorm compute mean and variance per token?",
            response_latency_seconds=2.1,
        )
        turn_data = execute_dialogue_turn(req_turn)
        assert turn_data["turn_count"] == 1
        assert "tutor_response" in turn_data
        assert turn_data["pedagogical_action"] is not None

    def test_feynman_evaluation_endpoint(self):
        req = FeynmanEvaluationRequest(
            session_id="feynman_api_01",
            learner_id="learner_42",
            concept_id="layernorm",
            explanation_text="Layer normalization standardizes values across features for each single token independently of batch size.",
            duration_seconds=50.0,
            key_concept_keywords=["normalization", "token", "batch"],
            novice_misconceptions=["batch normalization dependency"],
        )
        data = evaluate_feynman_reflection(req)
        assert data["poti_score"] >= 0.85
        assert data["demonstrated_competence"] is True

    def test_capability_evaluation_endpoint(self):
        req = CapabilityEvaluationRequest(
            learner_id="learner_42",
            skill_node_id="layernorm_invariance",
            vector_scores={
                "v1_questioning": 0.90,
                "v2_application": 0.95,
                "v3_transfer": 0.85,
                "v4_explanation": 0.88,
                "v5_failure": 0.80,
                "v6_recovery": 0.85,
                "v7_retention": 0.90,
            },
        )
        data = evaluate_capability(req)
        assert data["demonstrated_competence"] is True
        assert data["composite_probability"] >= 0.85

    def test_retention_status_endpoint(self):
        req = RetentionStatusRequest(
            skill_node_id="layernorm",
            stability_days=7.0,
            last_practiced_utc="2026-08-10T00:00:00Z",
            initial_mastery=1.0,
        )
        data = get_retention_status(req)
        assert data["skill_node_id"] == "layernorm"
        assert "current_retention" in data

    def test_credential_issue_and_verify_endpoints(self):
        # 1. Issue
        req_issue = IssueCredentialRequest(
            profile_id="prof_api_test_01",
            learner_did="did:key:z6MkpTHR8VNsBxYAAWHuEc2j4r9KxT7CrQDEgP",
            skill_node_id="attention_heads",
            skill_name="Multi-Head Attention Dynamics",
            vector_scores={
                "v1_questioning": 0.90, "v2_application": 0.92,
                "v3_transfer": 0.85, "v4_explanation": 0.88,
                "v5_failure": 0.80, "v6_recovery": 0.85, "v7_retention": 0.90,
            },
            assessment_condition_hash="0x123456",
            tee_attestation_hash="0x7890ab",
        )
        issue_data = issue_w3c_credential(req_issue)
        vc = issue_data["verifiable_credential"]
        assert "proof" in vc

        # 2. Verify
        verify_data = verify_w3c_credential({"verifiable_credential": vc})
        assert verify_data["is_valid"] is True
