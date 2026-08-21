"""
src/core/security.py
===================
Security primitives: HMAC-SHA256, token verification, and hashes.
"""

import hashlib
import hmac


def verify_hmac_sha256(key: str, data: bytes, expected_signature: str) -> bool:
    """Verifies HMAC-SHA256 signature against expected hex digest."""
    computed = hmac.new(key.encode("utf-8"), data, hashlib.sha256).hexdigest()
    return hmac.compare_digest(computed.lower(), expected_signature.lower())


def sha256_digest(data: bytes) -> str:
    """Calculates lowercase hex SHA-256 digest."""
    return hashlib.sha256(data).hexdigest().lower()
