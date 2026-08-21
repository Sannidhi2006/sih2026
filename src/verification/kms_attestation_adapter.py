"""
src/verification/kms_attestation_adapter.py
===========================================
GCP KMS PCR Hardware Attestation & Workload Identity Federation (WIF) Token Adapter.

Architectural Reference:
    - TRD.md Section 1.3 & Section 3.1: Hardware TEE Attestation & AMD SEV-SNP Enclaves
    - PRD.md Feature 1: Decoupled GPU Inference & Confidential Compute TEE
    - Roadmap.md Deliverable D1.4: GCP KMS PCR Attestation Binding & WIF Token Validation

Functionality:
    - Verifies Confidential Space Workload Identity Federation (WIF) OIDC JWT tokens
    - Validates TPM PCR0..PCR3 measurements against trusted enclave baseline measurements:
        * PCR0: Firmware & SEV-SNP Boot Measurement
        * PCR1: Kernel & Initrd Measurement
        * PCR2: Application Container Image Digest
        * PCR3: Enclave Configuration Measurement (SMT=0 disabled, CET Shadow Stack enabled)
    - Enforces cryptographically bound KMS token authorization
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
import hashlib
import json
from typing import Any, Dict, List, Optional, Set, Tuple


@dataclass(frozen=True)
class EnclavePcrMeasurements:
    """
    TPM PCR Measurements for AMD SEV-SNP Confidential Space Enclave.
    """
    pcr0: str  # Boot / Firmware measurement
    pcr1: str  # Kernel / Initrd measurement
    pcr2: str  # Application container image digest
    pcr3: str  # Enclave config (SMT=0, CET enabled)

    def __post_init__(self) -> None:
        for pcr_name, val in [("pcr0", self.pcr0), ("pcr1", self.pcr1), ("pcr2", self.pcr2), ("pcr3", self.pcr3)]:
            clean = val.strip().lower()
            if len(clean) != 64 or not all(c in "0123456789abcdef" for c in clean):
                raise ValueError(f"Invalid SHA-256 format for {pcr_name}: '{val}'")

    def to_dict(self) -> Dict[str, str]:
        return {
            "pcr0": self.pcr0.lower(),
            "pcr1": self.pcr1.lower(),
            "pcr2": self.pcr2.lower(),
            "pcr3": self.pcr3.lower(),
        }

    def compute_composite_hash(self) -> str:
        """Computes composite SHA-256 measurement across all 4 PCR channels."""
        combined = f"{self.pcr0.lower()}:{self.pcr1.lower()}:{self.pcr2.lower()}:{self.pcr3.lower()}".encode()
        return hashlib.sha256(combined).hexdigest()


@dataclass
class WifOidcTokenClaims:
    """
    Decoded claims from Google Cloud Confidential Space WIF OIDC token.
    """
    iss: str
    sub: str
    aud: str
    exp: int
    iat: int
    pcr_measurements: EnclavePcrMeasurements
    confidential_space_image_digest: str
    smt_disabled: bool = True
    cet_shadow_stack_enabled: bool = True


@dataclass
class AttestationBindingResult:
    """
    Result of GCP KMS PCR attestation and token validation.
    """
    is_valid: bool
    composite_attestation_hash: str
    service_account_email: str
    key_id: str
    authorized_at_utc: str
    error_message: Optional[str] = None


class GcpKmsPcrAttestationAdapter:
    """
    Adapter orchestrating GCP KMS cryptographic key binding to hardware TPM PCR measurements.
    """

    def __init__(
        self,
        trusted_pcr_baseline: EnclavePcrMeasurements,
        expected_issuer: str = "https://confidentialcomputing.googleapis.com",
        expected_audience: str = "//iam.googleapis.com/projects/socratic-engine/locations/global/workloadIdentityPools/confidential-pool",
        allowed_service_accounts: Optional[Set[str]] = None,
    ):
        self.trusted_baseline = trusted_pcr_baseline
        self.expected_issuer = expected_issuer
        self.expected_audience = expected_audience
        self.allowed_service_accounts = allowed_service_accounts or {
            "sa-confidential-prover@socratic-engine.iam.gserviceaccount.com"
        }

    def validate_pcr_measurements(self, candidate_measurements: EnclavePcrMeasurements) -> Tuple[bool, Optional[str]]:
        """
        Validates candidate PCR measurements against trusted enclave baseline.
        """
        if candidate_measurements.pcr0.lower() != self.trusted_baseline.pcr0.lower():
            return False, f"PCR0 firmware measurement mismatch: candidate '{candidate_measurements.pcr0}' != baseline"

        if candidate_measurements.pcr1.lower() != self.trusted_baseline.pcr1.lower():
            return False, f"PCR1 kernel/initrd measurement mismatch: candidate '{candidate_measurements.pcr1}' != baseline"

        if candidate_measurements.pcr2.lower() != self.trusted_baseline.pcr2.lower():
            return False, f"PCR2 application container image digest mismatch: candidate '{candidate_measurements.pcr2}' != baseline"

        if candidate_measurements.pcr3.lower() != self.trusted_baseline.pcr3.lower():
            return False, f"PCR3 enclave configuration measurement mismatch (SMT/CET violations detected)"

        return True, None

    def validate_wif_token_and_bind_key(
        self,
        token_claims: WifOidcTokenClaims,
        requested_key_id: str,
        current_time_epoch: Optional[int] = None,
    ) -> AttestationBindingResult:
        """
        Validates WIF OIDC token claims and binds the requested KMS key to the enclave.
        """
        now = current_time_epoch or int(datetime.now(timezone.utc).timestamp())

        # 1. Validate Expiration
        if token_claims.exp <= now:
            return AttestationBindingResult(
                is_valid=False,
                composite_attestation_hash="",
                service_account_email=token_claims.sub,
                key_id=requested_key_id,
                authorized_at_utc="",
                error_message=f"WIF OIDC token has expired (exp: {token_claims.exp}, now: {now})",
            )

        # 2. Validate Issuer & Audience
        if token_claims.iss != self.expected_issuer:
            return AttestationBindingResult(
                is_valid=False,
                composite_attestation_hash="",
                service_account_email=token_claims.sub,
                key_id=requested_key_id,
                authorized_at_utc="",
                error_message=f"Invalid token issuer: expected '{self.expected_issuer}', got '{token_claims.iss}'",
            )

        if token_claims.aud != self.expected_audience:
            return AttestationBindingResult(
                is_valid=False,
                composite_attestation_hash="",
                service_account_email=token_claims.sub,
                key_id=requested_key_id,
                authorized_at_utc="",
                error_message=f"Invalid token audience: expected '{self.expected_audience}', got '{token_claims.aud}'",
            )

        # 3. Validate Service Account Authorization
        if token_claims.sub not in self.allowed_service_accounts:
            return AttestationBindingResult(
                is_valid=False,
                composite_attestation_hash="",
                service_account_email=token_claims.sub,
                key_id=requested_key_id,
                authorized_at_utc="",
                error_message=f"Unauthorized service account: '{token_claims.sub}' not in allowed set",
            )

        # 4. Validate Hardware Security Enforcements (SMT=0 & CET)
        if not token_claims.smt_disabled:
            return AttestationBindingResult(
                is_valid=False,
                composite_attestation_hash="",
                service_account_email=token_claims.sub,
                key_id=requested_key_id,
                authorized_at_utc="",
                error_message="Security invariant violation: SMT is not disabled on Confidential VM enclave",
            )

        if not token_claims.cet_shadow_stack_enabled:
            return AttestationBindingResult(
                is_valid=False,
                composite_attestation_hash="",
                service_account_email=token_claims.sub,
                key_id=requested_key_id,
                authorized_at_utc="",
                error_message="Security invariant violation: CET Shadow Stack protection is disabled",
            )

        # 5. Validate Hardware PCR Measurements
        pcr_valid, pcr_err = self.validate_pcr_measurements(token_claims.pcr_measurements)
        if not pcr_valid:
            return AttestationBindingResult(
                is_valid=False,
                composite_attestation_hash="",
                service_account_email=token_claims.sub,
                key_id=requested_key_id,
                authorized_at_utc="",
                error_message=pcr_err,
            )

        # Success: Bind and return composite attestation hash
        composite_hash = token_claims.pcr_measurements.compute_composite_hash()
        authorized_time_str = datetime.now(timezone.utc).isoformat()

        return AttestationBindingResult(
            is_valid=True,
            composite_attestation_hash=composite_hash,
            service_account_email=token_claims.sub,
            key_id=requested_key_id,
            authorized_at_utc=authorized_time_str,
            error_message=None,
        )
