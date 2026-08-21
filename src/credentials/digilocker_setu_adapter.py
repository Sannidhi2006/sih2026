"""
src/credentials/digilocker_setu_adapter.py
==========================================
DigiLocker API Setu Gateway & APAAR ID Credential Binding (TASK-5.2 / D5.2).

Architectural Reference:
    - PRD.md Section 4.3: DigiLocker API Setu Gateway Integration
    - TRD.md Section 4.2: Webhook HMAC-SHA256 Verification & APAAR Credential Sync
    - Roadmap.md Deliverable D5.2: DigiLocker Setu Adapter
"""

from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import hmac
import json
from typing import Any, Dict, Optional, Tuple


@dataclass
class SetuWebhookEvent:
    """
    DigiLocker API Setu Webhook Event model.
    """
    txn_id: str
    apaar_id: str
    doc_type: str
    status: str
    timestamp_utc: str
    raw_payload: Dict[str, Any]


class DigiLockerSetuAdapter:
    """
    Adapter orchestrating DigiLocker API Setu webhook verification and APAAR ID credential synchronization.
    """

    def __init__(self, api_secret: str = "setu_production_api_secret_key_2026"):
        self.api_secret = api_secret.encode("utf-8")

    def verify_webhook_signature(
        self,
        raw_body: bytes,
        received_signature: str,
    ) -> bool:
        """
        Validates HMAC-SHA256 signature from DigiLocker API Setu webhook header.
        """
        if not received_signature:
            return False

        computed_sig = hmac.new(self.api_secret, raw_body, hashlib.sha256).hexdigest()
        return hmac.compare_digest(computed_sig, received_signature.lower())

    def parse_webhook_event(
        self,
        raw_body: bytes,
        signature_header: str,
    ) -> Tuple[bool, Optional[SetuWebhookEvent], Optional[str]]:
        """
        Verifies signature and parses incoming Setu webhook payload.
        """
        if not self.verify_webhook_signature(raw_body, signature_header):
            return False, None, "Invalid HMAC-SHA256 webhook signature"

        try:
            data = json.loads(raw_body.decode("utf-8"))
            event = SetuWebhookEvent(
                txn_id=str(data.get("txn_id", "")),
                apaar_id=str(data.get("apaar_id", "")),
                doc_type=str(data.get("doc_type", "")),
                status=str(data.get("status", "")),
                timestamp_utc=str(data.get("timestamp", datetime.now(timezone.utc).isoformat())),
                raw_payload=data,
            )
            return True, event, None
        except Exception as exc:
            return False, None, f"Malformed webhook JSON: {exc}"

    def build_setu_push_document(
        self,
        apaar_id: str,
        verifiable_credential: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Formats a W3C Verifiable Credential into DigiLocker Setu compliant document push schema.
        """
        doc_id = verifiable_credential.get("id", f"urn:setu:{apaar_id}")
        return {
            "txn_id": f"tx_setu_{int(datetime.now(timezone.utc).timestamp())}",
            "apaar_id": apaar_id,
            "doc_type": "CAPABILITY_CREDENTIAL_V2",
            "doc_id": doc_id,
            "credential_payload": verifiable_credential,
            "created_at_utc": datetime.now(timezone.utc).isoformat(),
            "status": "ISSUED",
        }
