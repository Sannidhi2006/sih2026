"""
tests/test_mcts_stress_adversarial.py
======================================
Adversarial Stress Test Harness for UA-MCTS Trajectory Planner.
Executed by Challenger 2.

Probes:
  1. Asymptotic scaling under extreme rollout budgets (e.g. 500, 1000 rollouts).
  2. Numerical stability under degenerate logit clamps (+/- 10.0 logit range).
  3. Action selection under adversarial pathological learner states.
  4. SLA compliance under thread contention / simulated load.
"""

import sys
import os
import math
import random
import unittest
import numpy as np

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from scripts.benchmark_mcts import (
    DialogueState,
    StudentProfile,
    STUDENT_PERSONAS,
    SocraticDialogueEnv,
    UAMCTSPlanner,
    BeamSearchPlanner,
    BENCHMARK_CONFIGS,
    ACTION_NAMES,
    ACTION_SOCRATIC_HINT,
    ACTION_COUNTEREXAMPLE_PROBE,
    ACTION_DIRECT_REINFORCEMENT
)


class TestAdversarialStress(unittest.TestCase):
    
    def test_extreme_rollout_budget_and_depth_limits(self):
        """Stress test planner with high rollout budgets (500 rollouts)."""
        planner = UAMCTSPlanner(max_depth=4, max_width=3, rollout_budget=500, timeout_ms=230.0)
        env = SocraticDialogueEnv(STUDENT_PERSONAS[0], rng_seed=42)
        state = env.reset()
        action, telemetry = planner.select_action(state, env)
        
        self.assertLessEqual(telemetry["latency_ms"], 260.0)
        self.assertGreater(telemetry["nodes_expanded"], 10)
        self.assertFalse(math.isnan(telemetry["best_q"]))

    def test_pathological_all_zero_all_one_states(self):
        """Stress test with all state variables at absolute minimums (0.0) and maximums (1.0)."""
        env = SocraticDialogueEnv(STUDENT_PERSONAS[0], rng_seed=123)
        planner = UAMCTSPlanner(max_depth=2, max_width=2, rollout_budget=50)

        # All zeros
        zero_state = DialogueState(0.0, 0.0, 0.0, 0, 0.0, 0.0, -1.0, 0)
        action_zero, tel_zero = planner.select_action(zero_state, env)
        self.assertIn(action_zero, range(5))
        self.assertFalse(math.isnan(tel_zero["best_q"]))

        # All ones
        one_state = DialogueState(1.0, 1.0, 1.0, 3, 1.0, 1.0, 1.0, 5)
        action_one, tel_one = planner.select_action(one_state, env)
        self.assertIn(action_one, range(5))
        self.assertFalse(math.isnan(tel_one["best_q"]))

    def test_sycophancy_resistance_on_misconception_heavy_persona(self):
        """
        Verify that on Overconfident / Misconception heavy persona (ARCH_OVERCONFIDENT),
        the planner does NOT default to sycophantic direct reinforcement when misconception is high.
        """
        overconfident_persona = next(p for p in STUDENT_PERSONAS if p.archetype_id == "ARCH_OVERCONFIDENT")
        env = SocraticDialogueEnv(overconfident_persona, rng_seed=42)
        state = env.reset() # misconception=0.85, meta_calib=+0.75

        planner = UAMCTSPlanner(max_depth=2, max_width=2, rollout_budget=50)
        action, tel = planner.select_action(state, env)

        # Should choose counterexample probe or diagnostic question rather than direct reinforcement
        self.assertEqual(action, ACTION_COUNTEREXAMPLE_PROBE,
                         "UA-MCTS must select Counterexample Probe to debias overconfident misconception")

    def test_frustration_relief_on_struggling_persona(self):
        """
        Verify that on Struggling / Frustrated persona (ARCH_STRUGGLING),
        the planner avoids aggravating socratic hints and selects de-escalation actions.
        """
        struggling_persona = next(p for p in STUDENT_PERSONAS if p.archetype_id == "ARCH_STRUGGLING")
        env = SocraticDialogueEnv(struggling_persona, rng_seed=42)
        state = env.reset() # frustration=0.65, mastery=0.20

        planner = UAMCTSPlanner(max_depth=2, max_width=2, rollout_budget=50)
        action, tel = planner.select_action(state, env)

        # Must avoid pure Socratic Hint which incurs frustration penalties
        self.assertNotEqual(action, ACTION_SOCRATIC_HINT,
                            "UA-MCTS should avoid Socratic Hint when student frustration is critical (0.65)")


if __name__ == "__main__":
    unittest.main(verbosity=2)
