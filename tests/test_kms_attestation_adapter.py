"""
tests/test_kms_attestation_adapter.py
=====================================
Verification Test Suite for GCP KMS PCR Hardware Attestation & WIF Token Adapter (TASK-005).
"""

import hashlib
import time
import pytest

from src.verification.kms_attestation_adapter import (
    AttestationBindingResult,
    EnclavePcrMeasurements,
    GcpKmsPcrAttestationAdapter,
    WifOidcTokenClaims,
)


@pytest.fixture
def baseline_measurements() -> EnclavePcrMeasurements:
    return EnclavePcrMeasurements(
        pcr0="a" * 64,  # Firmware baseline
        pcr1="b" * 64,  # Kernel baseline
        pcr2="c" * 64,  # Container digest baseline
        pcr3="d" * 64,  # SMT=0 & CET baseline
    )


@pytest.fixture
def adapter(baseline_measurements: EnclavePcrMeasurements) -> GcpKmsPcrAttestationAdapter:
    return GcpKmsPcrAttestationAdapter(
        trusted_pcr_baseline=baseline_measurements,
        expected_issuer="https://confidentialcomputing.googleapis.com",
        expected_audience="//iam.googleapis.com/projects/socratic-engine/locations/global/workloadIdentityPools/confidential-pool",
        allowed_service_accounts={"sa-confidential-prover@socratic-engine.iam.gserviceaccount.com"},
    )


class TestPcrMeasurementsValidation:
    def test_invalid_sha256_format_rejected(self):
        with pytest.raises(ValueError, match="Invalid SHA-256 format for pcr0"):
            EnclavePcrMeasurements(
                pcr0="not_a_valid_sha256",
                pcr1="b" * 64,
                pcr2="c" * 64,
                pcr3="d" * 64,
            )

    def test_composite_hash_deterministic(self, baseline_measurements: EnclavePcrMeasurements):
        h1 = baseline_measurements.compute_composite_hash()
        h2 = baseline_measurements.compute_composite_hash()
        assert len(h1) == 64
        assert h1 == h2


class TestWifTokenValidationAndKeyBinding:
    def test_valid_token_and_binding(
        self,
        adapter: GcpKmsPcrAttestationAdapter,
        baseline_measurements: EnclavePcrMeasurements,
    ):
        now = int(time.time())
        claims = WifOidcTokenClaims(
            iss="https://confidentialcomputing.googleapis.com",
            sub="sa-confidential-prover@socratic-engine.iam.gserviceaccount.com",
            aud="//iam.googleapis.com/projects/socratic-engine/locations/global/workloadIdentityPools/confidential-pool",
            exp=now + 3600,
            iat=now,
            pcr_measurements=baseline_measurements,
            confidential_space_image_digest="sha256:1234567890abcdef",
            smt_disabled=True,
            cet_shadow_stack_enabled=True,
        )

        res = adapter.validate_wif_token_and_bind_key(
            token_claims=claims,
            requested_key_id="projects/socratic-engine/locations/asia-south1/keyRings/confidential-ring/cryptoKeys/attestation-key",
            current_time_epoch=now,
        )

        assert res.is_valid is True
        assert res.error_message is None
        assert len(res.composite_attestation_hash) == 64
        assert res.service_account_email == claims.sub
        assert "attestation-key" in res.key_id

    def test_expired_token_rejected(
        self,
        adapter: GcpKmsPcrAttestationAdapter,
        baseline_measurements: EnclavePcrMeasurements,
    ):
        now = int(time.time())
        claims = WifOidcTokenClaims(
            iss="https://confidentialcomputing.googleapis.com",
            sub="sa-confidential-prover@socratic-engine.iam.gserviceaccount.com",
            aud="//iam.googleapis.com/projects/socratic-engine/locations/global/workloadIdentityPools/confidential-pool",
            exp=now - 100,  # Expired
            iat=now - 3700,
            pcr_measurements=baseline_measurements,
            confidential_space_image_digest="sha256:1234567890abcdef",
            smt_disabled=True,
            cet_shadow_stack_enabled=True,
        )

        res = adapter.validate_wif_token_and_bind_key(claims, "key-123", current_time_epoch=now)
        assert res.is_valid is False
        assert "expired" in res.error_message.lower()

    def test_invalid_issuer_rejected(
        self,
        adapter: GcpKmsPcrAttestationAdapter,
        baseline_measurements: EnclavePcrMeasurements,
    ):
        now = int(time.time())
        claims = WifOidcTokenClaims(
            iss="https://malicious-issuer.com",
            sub="sa-confidential-prover@socratic-engine.iam.gserviceaccount.com",
            aud="//iam.googleapis.com/projects/socratic-engine/locations/global/workloadIdentityPools/confidential-pool",
            exp=now + 3600,
            iat=now,
            pcr_measurements=baseline_measurements,
            confidential_space_image_digest="sha256:1234567890abcdef",
            smt_disabled=True,
            cet_shadow_stack_enabled=True,
        )

        res = adapter.validate_wif_token_and_bind_key(claims, "key-123", current_time_epoch=now)
        assert res.is_valid is False
        assert "invalid token issuer" in res.error_message.lower()

    def test_smt_enabled_violation_rejected(
        self,
        adapter: GcpKmsPcrAttestationAdapter,
        baseline_measurements: EnclavePcrMeasurements,
    ):
        now = int(time.time())
        claims = WifOidcTokenClaims(
            iss="https://confidentialcomputing.googleapis.com",
            sub="sa-confidential-prover@socratic-engine.iam.gserviceaccount.com",
            aud="//iam.googleapis.com/projects/socratic-engine/locations/global/workloadIdentityPools/confidential-pool",
            exp=now + 3600,
            iat=now,
            pcr_measurements=baseline_measurements,
            confidential_space_image_digest="sha256:1234567890abcdef",
            smt_disabled=False,  # Violation: SMT enabled
            cet_shadow_stack_enabled=True,
        )

        res = adapter.validate_wif_token_and_bind_key(claims, "key-123", current_time_epoch=now)
        assert res.is_valid is False
        assert "smt is not disabled" in res.error_message.lower()

    def test_tampered_pcr_measurement_rejected(
        self,
        adapter: GcpKmsPcrAttestationAdapter,
    ):
        now = int(time.time())
        tampered_measurements = EnclavePcrMeasurements(
            pcr0="a" * 64,
            pcr1="b" * 64,
            pcr2="9" * 64,  # Altered container digest
            pcr3="d" * 64,
        )
        claims = WifOidcTokenClaims(
            iss="https://confidentialcomputing.googleapis.com",
            sub="sa-confidential-prover@socratic-engine.iam.gserviceaccount.com",
            aud="//iam.googleapis.com/projects/socratic-engine/locations/global/workloadIdentityPools/confidential-pool",
            exp=now + 3600,
            iat=now,
            pcr_measurements=tampered_measurements,
            confidential_space_image_digest="sha256:tampered",
            smt_disabled=True,
            cet_shadow_stack_enabled=True,
        )

        res = adapter.validate_wif_token_and_bind_key(claims, "key-123", current_time_epoch=now)
        assert res.is_valid is False
        assert "pcr2 application container image digest mismatch" in res.error_message.lower()
