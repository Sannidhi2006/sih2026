"""
tests/test_digilocker_setu_adapter.py
=====================================
Unit Tests for DigiLocker API Setu Gateway & APAAR ID Integration (TASK-5.2 / D5.2).
"""

import hashlib
import hmac
import json
import pytest

from src.credentials.digilocker_setu_adapter import (
    DigiLockerSetuAdapter,
    SetuWebhookEvent,
)


class TestDigiLockerSetuAdapter:
    @pytest.fixture
    def adapter(self) -> DigiLockerSetuAdapter:
        return DigiLockerSetuAdapter(api_secret="test_setu_secret_2026")

    def test_valid_webhook_signature_and_parsing(self, adapter: DigiLockerSetuAdapter):
        payload_dict = {
            "txn_id": "tx_setu_998877",
            "apaar_id": "APAAR-2026-IN-123456",
            "doc_type": "CAPABILITY_CREDENTIAL_V2",
            "status": "SUCCESS",
            "timestamp": "2026-08-20T12:00:00Z",
        }
        raw_body = json.dumps(payload_dict).encode("utf-8")
        sig = hmac.new(b"test_setu_secret_2026", raw_body, hashlib.sha256).hexdigest()

        is_valid, event, err = adapter.parse_webhook_event(raw_body, sig)
        assert is_valid is True
        assert err is None
        assert isinstance(event, SetuWebhookEvent)
        assert event.txn_id == "tx_setu_998877"
        assert event.apaar_id == "APAAR-2026-IN-123456"

    def test_invalid_signature_rejected(self, adapter: DigiLockerSetuAdapter):
        raw_body = b'{"txn_id": "tx_bad", "status": "FAIL"}'
        is_valid, event, err = adapter.parse_webhook_event(raw_body, "bad_signature_hex")
        assert is_valid is False
        assert event is None
        assert "invalid" in err.lower()

    def test_build_setu_push_document(self, adapter: DigiLockerSetuAdapter):
        doc = adapter.build_setu_push_document(
            apaar_id="APAAR-9988",
            verifiable_credential={"id": "urn:uuid:cred-01", "type": ["VerifiableCredential"]},
        )
        assert doc["apaar_id"] == "APAAR-9988"
        assert doc["doc_type"] == "CAPABILITY_CREDENTIAL_V2"
        assert doc["status"] == "ISSUED"
