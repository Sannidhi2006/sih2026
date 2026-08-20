"""
tests/test_w3c_credential_engine.py
===================================
Unit Tests for W3C Verifiable Credentials & Open Badges 3.0 Engine (TASK-5.1 / D5.1).
"""

from datetime import datetime, timezone
import pytest

from src.credentials.w3c_credential_engine import (
    CapabilityProfile,
    EvidenceVectorPayload,
    W3CCapabilityCredentialEngine,
)


class TestW3CCredentialEngine:
    @pytest.fixture
    def engine(self) -> W3CCapabilityCredentialEngine:
        return W3CCapabilityCredentialEngine(signing_secret="test_secret_key_123")

    def test_build_and_verify_valid_credential(self, engine: W3CCapabilityCredentialEngine):
        scores = EvidenceVectorPayload(
            v1_questioning=0.88,
            v2_application=0.91,
            v3_transfer=0.85,
            v4_explanation=0.90,
            v5_failure=0.82,
            v6_recovery=0.87,
            v7_retention=0.94,
        )
        profile = CapabilityProfile(
            profile_id="prof_001_test",
            learner_did="did:key:z6MkpTHR8VNsBxYAAWHuEc2j4r9KxT7CrQDEgP",
            skill_node_id="rmsnorm_gradient_dynamics",
            skill_name="RMSNorm Scale Invariance",
            vector_scores=scores,
            assessment_condition_hash="0xabcdef123456",
            tee_attestation_hash="0x7890abcdef12",
            issued_at_utc=datetime.now(timezone.utc).isoformat(),
        )

        vc = engine.build_verifiable_credential(profile)
        assert vc["@context"][0] == "https://www.w3.org/ns/credentials/v2"
        assert "VerifiableCredential" in vc["type"]
        assert "OpenBadgeCredential" in vc["type"]
        assert "proof" in vc
        assert len(vc["proof"]["proofValue"]) == 64

        # Verify genuine credential
        is_valid, err = engine.verify_credential(vc)
        assert is_valid is True
        assert err is None

    def test_tampered_credential_fails_verification(self, engine: W3CCapabilityCredentialEngine):
        scores = EvidenceVectorPayload(0.8, 0.8, 0.8, 0.8, 0.8, 0.8, 0.8)
        profile = CapabilityProfile(
            profile_id="prof_tamper_test",
            learner_did="did:key:learner_honest",
            skill_node_id="layernorm",
            skill_name="LayerNorm",
            vector_scores=scores,
            assessment_condition_hash="0x111",
            tee_attestation_hash="0x222",
            issued_at_utc=datetime.now(timezone.utc).isoformat(),
        )

        vc = engine.build_verifiable_credential(profile)

        # Adversary attempts to tamper with the learner DID
        vc["credentialSubject"]["id"] = "did:key:adversary_stolen"

        is_valid, err = engine.verify_credential(vc)
        assert is_valid is False
        assert "mismatch" in err.lower()
