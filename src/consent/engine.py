"""
src/consent/engine.py
====================
DPDP Act 2023 Consent Ledger & Verifiable Parental Consent Gateway.
Manages self-sovereign consent records, parental verification, and differential privacy noise.
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
import hashlib
from typing import Dict, List, Optional
import numpy as np


class ConsentPurpose(str, Enum):
    TELEMETRY_RECORDING = "telemetry_recording"
    CAPABILITY_EVALUATION = "capability_evaluation"
    EMPLOYER_SHARING = "employer_sharing"
    RESEARCH_AGGREGATION = "research_aggregation"


@dataclass
class ConsentRecord:
    consent_id: str
    learner_id: str
    purposes: List[ConsentPurpose]
    is_minor: bool
    guardian_verified: bool
    granted_at_utc: str
    revoked_at_utc: Optional[str] = None
    is_active: bool = True


@dataclass
class GuardianVerificationToken:
    token_id: str
    guardian_phone_hash: str
    learner_id: str
    otp_hash: str
    expires_at_utc: str
    is_consumed: bool = False


class DPDPConsentLedger:
    """
    DPDP Act 2023 Compliant Consent Ledger with Differential Privacy Telemetry Guard.
    """

    def __init__(self, epsilon: float = 0.5, delta: float = 1e-6):
        self.epsilon = epsilon
        self.delta = delta
        self._ledger: Dict[str, ConsentRecord] = {}

    def grant_consent(
        self,
        learner_id: str,
        purposes: List[ConsentPurpose],
        is_minor: bool = False,
        guardian_verified: bool = False,
    ) -> ConsentRecord:
        now_str = datetime.now(timezone.utc).isoformat()
        consent_id = hashlib.sha256(f"{learner_id}:{now_str}".encode()).hexdigest()[:16]
        record = ConsentRecord(
            consent_id=consent_id,
            learner_id=learner_id,
            purposes=purposes,
            is_minor=is_minor,
            guardian_verified=guardian_verified or not is_minor,
            granted_at_utc=now_str,
            is_active=True,
        )
        self._ledger[learner_id] = record
        return record

    def revoke_consent(self, learner_id: str) -> Optional[ConsentRecord]:
        if learner_id in self._ledger:
            record = self._ledger[learner_id]
            record.is_active = False
            record.revoked_at_utc = datetime.now(timezone.utc).isoformat()
            return record
        return None

    def is_purpose_permitted(self, learner_id: str, purpose: ConsentPurpose) -> bool:
        record = self._ledger.get(learner_id)
        if not record or not record.is_active:
            return False
        if record.is_minor and not record.guardian_verified:
            return False
        return purpose in record.purposes

    def apply_differential_privacy_noise(self, value: float, sensitivity: float = 1.0) -> float:
        """Applies Laplace noise for DPDP-compliant minor telemetry aggregation."""
        scale = sensitivity / self.epsilon
        noise = np.random.laplace(0.0, scale)
        return float(value + noise)


class ParentalConsentGateway:
    """
    Verifiable Parental Consent (VPC) Gateway for DPDP compliance.
    """

    def __init__(self):
        self._tokens: Dict[str, GuardianVerificationToken] = {}

    def issue_verification_token(
        self,
        learner_id: str,
        guardian_phone: str,
        otp_plaintext: str,
    ) -> GuardianVerificationToken:
        token_id = hashlib.sha256(f"VPC:{learner_id}:{datetime.now(timezone.utc).isoformat()}".encode()).hexdigest()[:16]
        phone_hash = hashlib.sha256(guardian_phone.encode()).hexdigest()
        otp_hash = hashlib.sha256(otp_plaintext.encode()).hexdigest()
        token = GuardianVerificationToken(
            token_id=token_id,
            guardian_phone_hash=phone_hash,
            learner_id=learner_id,
            otp_hash=otp_hash,
            expires_at_utc=datetime.now(timezone.utc).isoformat(),
        )
        self._tokens[token_id] = token
        return token

    def verify_otp(self, token_id: str, submitted_otp: str) -> bool:
        token = self._tokens.get(token_id)
        if not token or token.is_consumed:
            return False
        submitted_hash = hashlib.sha256(submitted_otp.encode()).hexdigest()
        if submitted_hash == token.otp_hash:
            token.is_consumed = True
            return True
        return False
