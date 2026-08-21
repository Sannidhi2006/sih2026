"""
src/credentials/models.py
========================
W3C Verifiable Credentials v2.0, Open Badges 3.0 & DigiLocker API Setu Gateway.
Constructs self-sovereign Evidence-Backed Capability Profiles.
"""

from dataclasses import dataclass
import hashlib
import hmac
from typing import Any, Dict


@dataclass
class EvidenceBackedCapabilityProfile:
    """
    Evidence-Backed Capability Profile for Demonstrated Competence.
    """
    profile_id: str
    learner_id: str
    skill_node_id: str
    demonstrated_competence: bool
    evidence_vector_scores: Dict[str, float]
    assessment_condition_hash: str
    tee_attestation_hash: str
    issued_at_utc: str


@dataclass
class SetuWebhookPayload:
    """DigiLocker API Setu Webhook callback payload."""
    txn_id: str
    apaar_id: str
    doc_type: str
    status: str
    timestamp: str


class W3CVerifiableCredentialBuilder:
    """
    Builder for W3C Verifiable Credentials v2.0 conforming to Open Badges 3.0.
    """

    def build_credential(
        self,
        profile: EvidenceBackedCapabilityProfile,
        issuer_did: str = "did:web:socratic.engine.internal",
    ) -> Dict[str, Any]:
        return {
            "@context": [
                "https://www.w3.org/ns/credentials/v2",
                "https://purl.imsglobal.org/spec/ob/v3p0/context-3.0.3.json",
            ],
            "id": f"urn:uuid:{profile.profile_id}",
            "type": ["VerifiableCredential", "OpenBadgeCredential"],
            "issuer": {
                "id": issuer_did,
                "name": "Self-Sovereign Socratic Engine",
            },
            "validFrom": profile.issued_at_utc,
            "credentialSubject": {
                "id": f"did:key:{profile.learner_id}",
                "achievement": {
                    "id": f"urn:skill:{profile.skill_node_id}",
                    "type": ["Achievement"],
                    "name": f"Demonstrated Competence in {profile.skill_node_id}",
                    "description": "Evidence that the learner successfully demonstrated defined capabilities under stated assessment conditions.",
                    "criteria": {
                        "narrative": "Multidimensional 7-vector evaluation with hardware TEE attestation.",
                    },
                },
                "evidence": [
                    {
                        "type": ["EvidenceDocument"],
                        "scores": profile.evidence_vector_scores,
                        "assessmentConditionHash": profile.assessment_condition_hash,
                        "teeAttestationHash": profile.tee_attestation_hash,
                    }
                ],
            },
        }


class DigiLockerSetuGateway:
    """
    DigiLocker API Setu gateway verifying HMAC-SHA256 signatures.
    """

    def __init__(self, shared_secret: str = "socratic_secret_key_123"):
        self.shared_secret = shared_secret

    def verify_webhook_signature(
        self,
        raw_body: bytes,
        received_signature: str,
    ) -> bool:
        computed = hmac.new(
            self.shared_secret.encode("utf-8"),
            raw_body,
            hashlib.sha256,
        ).hexdigest()
        return hmac.compare_digest(computed.lower(), received_signature.lower())
