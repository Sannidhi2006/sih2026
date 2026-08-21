"""
tests/test_ebbinghaus_decay_engine.py
=====================================
Unit Tests for Ebbinghaus Retention Decay & Stability Rebound Engine (TASK-4.2 / D4.2).
"""

from datetime import datetime, timedelta, timezone
import pytest

from src.engines.ebbinghaus_decay_engine import (
    DecayStateSnapshot,
    EbbinghausDecayEngine,
)


class TestEbbinghausDecayEngine:
    @pytest.fixture
    def engine(self) -> EbbinghausDecayEngine:
        return EbbinghausDecayEngine(
            default_initial_stability_days=7.0,
            rebound_delta_s=0.35,
            pop_quiz_threshold=0.70,
        )

    def test_retention_calculation_and_decay(self, engine: EbbinghausDecayEngine):
        # Day 0: R(0) = 1.0
        r0 = engine.calculate_retention(stability_days=7.0, elapsed_days=0.0)
        assert r0 == 1.0

        # Day 7 (elapsed == stability): R(7) = e^-1 ≈ 0.3679
        r7 = engine.calculate_retention(stability_days=7.0, elapsed_days=7.0)
        assert 0.36 <= r7 <= 0.37

    def test_pop_quiz_trigger_on_decay(self, engine: EbbinghausDecayEngine):
        now = datetime.now(timezone.utc)
        # 5 days ago with 7 day stability => R(5) = e^(-5/7) ≈ 0.489 < 0.70
        last_dt = now - timedelta(days=5)

        snapshot = engine.evaluate_decay_state(
            skill_node_id="layernorm",
            stability_days=7.0,
            last_practiced_utc=last_dt.isoformat(),
            initial_mastery=1.0,
            current_time=now,
        )

        assert isinstance(snapshot, DecayStateSnapshot)
        assert snapshot.elapsed_days == 5.0
        assert snapshot.current_retention < 0.70
        assert snapshot.pop_quiz_recommended is True

    def test_spaced_repetition_rebound_gain(self, engine: EbbinghausDecayEngine):
        current_s = 10.0
        
        # High quiz score (0.85 >= 0.70) -> +35% stability boost
        new_s, mult = engine.apply_spaced_repetition_rebound(current_s, quiz_score=0.85)
        assert mult == 1.35
        assert new_s == 13.50

        # Poor quiz score (0.40 < 0.70) -> regression penalty
        penalized_s, pen_mult = engine.apply_spaced_repetition_rebound(current_s, quiz_score=0.40)
        assert pen_mult == 0.75
        assert penalized_s == 7.50
