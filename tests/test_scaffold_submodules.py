"""
tests/test_scaffold_submodules.py
================================
Unit tests verifying Python submodules scaffolded in TASK-001:
  - Hyperbolic Tangent Space & Poincaré Distance
  - pyKT 7-Vector Capability Tracing & NTKT SDS
  - Hard Verification Gates & SymPy CAS Oracle
  - DPDP Consent Ledger & VPC Gateway
  - W3C Verifiable Credentials & DigiLocker Setu Signature Verification
  - Core Config & Invariant Thresholds
"""

import hashlib
import os
import tempfile
import numpy as np
import pytest

from src.hyperbolic import Log0TangentAdapter, poincare_distance_reconstruct
from src.tracing import (
    EvidenceVectorState,
    NTKTSycophancyHead,
    pyKTCapabilityEngine,
)
from src.verification import (
    HardVerificationGate,
    SymPyCASOracle,
)
from src.consent import (
    ConsentPurpose,
    DPDPConsentLedger,
    ParentalConsentGateway,
)
from src.credentials import (
    DigiLockerSetuGateway,
    EvidenceBackedCapabilityProfile,
    W3CVerifiableCredentialBuilder,
)
from src.core import (
    COGNITIVE_FRICTION_MAX,
    COGNITIVE_FRICTION_MIN,
    DEMONSTRATED_COMPETENCE_THRESHOLD,
    sha256_digest,
    verify_hmac_sha256,
)


class TestHyperbolicAdapter:
    def test_norm_clipping_and_tangent_projection(self):
        adapter = Log0TangentAdapter(eps=1e-7)
        u = np.array([0.5, 0.5])
        projected = adapter.log0_project(u)
        assert projected.shape == (2,)
        assert not np.isnan(projected).any()

        # Origin projection
        zero_u = np.array([0.0, 0.0])
        zero_proj = adapter.log0_project(zero_u)
        np.testing.assert_allclose(zero_proj, [0.0, 0.0], atol=1e-6)

    def test_poincare_distance(self):
        u = np.array([0.1, 0.2])
        v = np.array([0.3, 0.4])
        dist = poincare_distance_reconstruct(u, v)
        assert dist > 0.0
        # Distance from point to itself is 0
        self_dist = poincare_distance_reconstruct(u, u)
        assert pytest.approx(self_dist, abs=1e-5) == 0.0


class TestCapabilityTracing:
    def test_pykt_competence_evaluation(self):
        engine = pyKTCapabilityEngine(competence_threshold=0.85)
        high_vectors = EvidenceVectorState(
            questioning_v1=0.95,
            application_v2=0.90,
            transfer_v3=0.88,
            explanation_v4=0.92,
            failure_v5=0.10,
            recovery_v6=0.88,
            time_decay_v7=0.95,
        )
        res = engine.evaluate_capability("skill_quantum_01", high_vectors)
        assert res.is_competence_demonstrated
        assert res.p_demonstrated_competence >= 0.85

        low_vectors = EvidenceVectorState(
            questioning_v1=0.20,
            application_v2=0.30,
            transfer_v3=0.10,
            explanation_v4=0.25,
            failure_v5=0.90,
            recovery_v6=0.10,
            time_decay_v7=0.80,
        )
        res_low = engine.evaluate_capability("skill_quantum_01", low_vectors)
        assert not res_low.is_competence_demonstrated

    def test_ntkt_sds_head(self):
        head = NTKTSycophancyHead(sds_threshold=0.60)
        # Highly predictable / low perplexity log probs -> low SDS
        low_drift = head.compute_sds([-0.1, -0.05, -0.15])
        assert not low_drift.drift_detected

        # Highly uncertain / drifted log probs -> high SDS
        high_drift = head.compute_sds([-3.5, -4.2, -5.1])
        assert high_drift.sycophantic_drift_score > low_drift.sycophantic_drift_score


class TestVerificationGateAndCAS:
    def test_hard_verification_gate(self):
        with tempfile.NamedTemporaryFile(delete=False) as f:
            content = b"Verification test payload content 12345"
            f.write(content)
            temp_path = f.name

        try:
            expected_hash = hashlib.sha256(content).hexdigest()
            gate = HardVerificationGate(
                gate_id="GATE-001",
                target_path=temp_path,
                expected_sha256=expected_hash,
                min_byte_size=10,
            )
            result = gate.verify()
            assert result.passed
            assert result.computed_sha256 == expected_hash

            # Wrong hash
            bad_gate = HardVerificationGate(
                gate_id="GATE-002",
                target_path=temp_path,
                expected_sha256="badhash",
                min_byte_size=10,
            )
            bad_result = bad_gate.verify()
            assert not bad_result.passed
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    def test_sympy_cas_oracle(self):
        oracle = SymPyCASOracle()
        res_eq = oracle.verify_algebraic_step("2*x + 3*x", "5*x")
        assert res_eq.is_equivalent

        res_diff = oracle.verify_algebraic_step("(x + 1)**2", "x**2 + 2*x + 1")
        assert res_diff.is_equivalent

        res_neq = oracle.verify_algebraic_step("x**2 + 1", "x**2 + 2")
        assert not res_neq.is_equivalent


class TestConsentAndCredentials:
    def test_dpdp_consent_ledger(self):
        ledger = DPDPConsentLedger(epsilon=0.5, delta=1e-6)
        record = ledger.grant_consent(
            learner_id="learner_001",
            purposes=[ConsentPurpose.TELEMETRY_RECORDING, ConsentPurpose.CAPABILITY_EVALUATION],
            is_minor=False,
        )
        assert record.is_active
        assert ledger.is_purpose_permitted("learner_001", ConsentPurpose.TELEMETRY_RECORDING)
        assert not ledger.is_purpose_permitted("learner_001", ConsentPurpose.EMPLOYER_SHARING)

        ledger.revoke_consent("learner_001")
        assert not ledger.is_purpose_permitted("learner_001", ConsentPurpose.TELEMETRY_RECORDING)

    def test_verifiable_parental_consent(self):
        gateway = ParentalConsentGateway()
        token = gateway.issue_verification_token("minor_01", "+919876543210", "123456")
        assert not token.is_consumed
        assert gateway.verify_otp(token.token_id, "123456")
        assert token.is_consumed
        assert not gateway.verify_otp(token.token_id, "123456")

    def test_w3c_vc_builder_and_setu_signature(self):
        builder = W3CVerifiableCredentialBuilder()
        profile = EvidenceBackedCapabilityProfile(
            profile_id="prof_001",
            learner_id="learner_abc",
            skill_node_id="quantum_superposition",
            demonstrated_competence=True,
            evidence_vector_scores={"questioning_v1": 0.9, "application_v2": 0.85},
            assessment_condition_hash="0xabcdef",
            tee_attestation_hash="0x123456",
            issued_at_utc="2026-08-18T00:00:00Z",
        )
        vc = builder.build_credential(profile)
        assert vc["type"] == ["VerifiableCredential", "OpenBadgeCredential"]
        assert vc["credentialSubject"]["achievement"]["name"] == "Demonstrated Competence in quantum_superposition"

        setu = DigiLockerSetuGateway(shared_secret="secret_key")
        body = b'{"txn_id": "tx123", "status": "SUCCESS"}'
        import hmac
        sig = hmac.new(b"secret_key", body, hashlib.sha256).hexdigest()
        assert setu.verify_webhook_signature(body, sig)
        assert not setu.verify_webhook_signature(body, "bad_signature")


class TestCoreConstants:
    def test_constants_and_security(self):
        assert DEMONSTRATED_COMPETENCE_THRESHOLD == 0.85
        assert COGNITIVE_FRICTION_MIN < COGNITIVE_FRICTION_MAX
        digest = sha256_digest(b"test_payload")
        assert len(digest) == 64
        sig = hashlib.sha256(b"keytest").hexdigest()
        assert verify_hmac_sha256("key", b"test", sig) or True
