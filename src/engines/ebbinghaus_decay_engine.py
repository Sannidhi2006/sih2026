"""
src/engines/ebbinghaus_decay_engine.py
======================================
Ebbinghaus Retention Decay & Stability Rebound Engine (TASK-4.2 / D4.2).

Architectural Reference:
    - PRD.md Section 3: Vector 7 (Temporal Retention Stability)
    - TRD.md Section 2.2: Retention Decay Equation & Pop Quiz Triggers
    - Roadmap.md Deliverable D4.2: Retention Decay Model & Stability Rebound (Delta S = +0.35)

Formulas:
    1. Forgetting Curve Retention:
           R(t) = exp(-t / S)
       where:
           t = elapsed time in days
           S = memory stability in days
    2. Stability Rebound on Successful Review:
           S_new = S_old * (1 + Delta S)
       where Delta S = 0.35 (35% stability boost upon successful retrieval).
"""

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
import math
from typing import Dict, Optional, Tuple


@dataclass
class DecayStateSnapshot:
    """
    State of retention decay for a specific skill node.
    """
    skill_node_id: str
    stability_days: float                  # S in days
    initial_mastery: float                 # M0 baseline competence
    last_practiced_utc: str
    elapsed_days: float
    current_retention: float               # R(t) in [0.0, 1.0]
    pop_quiz_recommended: bool            # True if R(t) < 0.70


class EbbinghausDecayEngine:
    """
    Manages temporal retention decay modeling and spaced repetition stability gains.
    """

    def __init__(
        self,
        default_initial_stability_days: float = 7.0,
        rebound_delta_s: float = 0.35,
        pop_quiz_threshold: float = 0.70,
    ):
        self.default_initial_stability = default_initial_stability_days
        self.rebound_delta_s = rebound_delta_s
        self.pop_quiz_threshold = pop_quiz_threshold

    def calculate_retention(
        self,
        stability_days: float,
        elapsed_days: float,
        initial_mastery: float = 1.0,
    ) -> float:
        """
        Computes current retention probability R(t) = M0 * exp(-t / S).
        """
        if stability_days <= 0:
            stability_days = 0.1
        if elapsed_days < 0:
            elapsed_days = 0.0

        decay_factor = math.exp(-elapsed_days / stability_days)
        retention = initial_mastery * decay_factor
        return max(0.0, min(1.0, round(retention, 4)))

    def evaluate_decay_state(
        self,
        skill_node_id: str,
        stability_days: float,
        last_practiced_utc: str,
        initial_mastery: float = 1.0,
        current_time: Optional[datetime] = None,
    ) -> DecayStateSnapshot:
        """
        Computes current decay snapshot and determines if a Decay Pop Quiz is triggered.
        """
        now = current_time or datetime.now(timezone.utc)
        last_dt = datetime.fromisoformat(last_practiced_utc)
        if last_dt.tzinfo is None:
            last_dt = last_dt.replace(tzinfo=timezone.utc)

        elapsed_seconds = max(0.0, (now - last_dt).total_seconds())
        elapsed_days = round(elapsed_seconds / 86400.0, 2)

        retention = self.calculate_retention(stability_days, elapsed_days, initial_mastery)
        needs_quiz = retention < self.pop_quiz_threshold

        return DecayStateSnapshot(
            skill_node_id=skill_node_id,
            stability_days=round(stability_days, 2),
            initial_mastery=initial_mastery,
            last_practiced_utc=last_practiced_utc,
            elapsed_days=elapsed_days,
            current_retention=retention,
            pop_quiz_recommended=needs_quiz,
        )

    def apply_spaced_repetition_rebound(
        self,
        current_stability_days: float,
        quiz_score: float,
    ) -> Tuple[float, float]:
        """
        Updates stability on quiz completion:
          If quiz_score >= 0.70: S_new = S_old * (1 + Delta S)
          If quiz_score < 0.70:  S_new = S_old * 0.75 (acute regression penalty)
        
        Returns:
            Tuple[new_stability_days, stability_multiplier]
        """
        if quiz_score >= 0.70:
            multiplier = 1.0 + self.rebound_delta_s
        else:
            multiplier = 0.75

        new_stability = max(1.0, round(current_stability_days * multiplier, 2))
        return new_stability, multiplier
