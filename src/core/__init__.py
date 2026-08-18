"""
src/core/__init__.py
Core system configuration, constants, and security.
"""

from src.core.config import AppSettings, settings
from src.core.constants import (
    COGNITIVE_FRICTION_MAX,
    COGNITIVE_FRICTION_MIN,
    DEMONSTRATED_COMPETENCE_THRESHOLD,
    DPDP_DELTA,
    DPDP_EPSILON,
    MAX_TURN_LATENCY_MS,
    POTI_COMPETENCE_THRESHOLD,
    TARGET_FIRST_TOKEN_MS,
    TARGET_TURN_LATENCY_MS,
)
from src.core.security import sha256_digest, verify_hmac_sha256

__all__ = [
    "AppSettings",
    "settings",
    "COGNITIVE_FRICTION_MAX",
    "COGNITIVE_FRICTION_MIN",
    "DEMONSTRATED_COMPETENCE_THRESHOLD",
    "DPDP_DELTA",
    "DPDP_EPSILON",
    "MAX_TURN_LATENCY_MS",
    "POTI_COMPETENCE_THRESHOLD",
    "TARGET_FIRST_TOKEN_MS",
    "TARGET_TURN_LATENCY_MS",
    "sha256_digest",
    "verify_hmac_sha256",
]
