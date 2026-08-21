"""
src/core/constants.py
====================
System SLAs, thresholds, and mathematical invariants.
"""

MAX_TURN_LATENCY_MS: int = 1800
TARGET_TURN_LATENCY_MS: int = 1200
TARGET_FIRST_TOKEN_MS: int = 750

DEMONSTRATED_COMPETENCE_THRESHOLD: float = 0.85
POTI_COMPETENCE_THRESHOLD: float = 0.85

COGNITIVE_FRICTION_MIN: float = 0.45
COGNITIVE_FRICTION_MAX: float = 0.65

DPDP_EPSILON: float = 0.5
DPDP_DELTA: float = 1e-6
