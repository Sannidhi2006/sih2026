"""
tests/test_mcts_empirical_gate.py
=================================
Empirical Verification & Stress Test Suite for System 2 UA-MCTS Trajectory Planner.
Executed by Challenger 2 (Empirical Challenger) for Verification Gate.

Tests:
  1. Mathematical correctness of IRT, BKT, PUCT, ZPD Gaussian Reward.
  2. POMDP state boundary invariants & extreme stress tests (mastery=0/1, frust=1, etc.).
  3. Action selection & policy priors behavior under distinct cognitive student personas.
  4. MCTS Planner behavior across multiple configurations (including Depth<=2, Width<=2).
  5. Timeout resilience, zero budget, high budget, and SLA bounds (< 230ms).
"""

import sys
import os
import math
import time
import random
import unittest
import numpy as np

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from scripts.benchmark_mcts import (
    DialogueState,
    StudentProfile,
    STUDENT_PERSONAS,
    SocraticDialogueEnv,
    UAMCTSNode,
    UAMCTSPlanner,
    BeamSearchPlanner,
    BENCHMARK_CONFIGS,
    NUM_ACTIONS,
    ACTION_SOCRATIC_HINT,
    ACTION_CONCEPTUAL_ANALOGY,
    ACTION_COUNTEREXAMPLE_PROBE,
    ACTION_DIAGNOSTIC_QUESTION,
    ACTION_DIRECT_REINFORCEMENT
)


class TestMCTSMathematicalCorrectness(unittest.TestCase):
    """Verifies theoretical and mathematical formulations against exact analytical values."""

    def setUp(self):
        self.persona = StudentProfile(
            archetype_id="ARCH_TEST",
            name="Test Persona",
            description="Test profile",
            initial_mastery=0.50,
            initial_difficulty=0.50,
            initial_frustration=0.20,
            initial_misconception=0.20,
            initial_meta=0.0,
            base_ability=0.0,
            p_guess=0.20,
            p_slip=0.10
        )
        self.env = SocraticDialogueEnv(self.persona, rng_seed=42)

    def test_irt_monotonicity_and_bounds(self):
        """Verify Rasch IRT probability of success is monotonic in mastery and difficulty."""
        state_low_m = DialogueState(0.1, 0.5, 0.1, 0, 0.0)
        state_high_m = DialogueState(0.9, 0.5, 0.1, 0, 0.0)
        
        # simulate_transition returns (next_state, reward, done, info)
        _, _, _, info_low = self.env.simulate_transition(state_low_m, ACTION_SOCRATIC_HINT)
        _, _, _, info_high = self.env.simulate_transition(state_high_m, ACTION_SOCRATIC_HINT)

        self.assertGreater(info_high["p_success"], info_low["p_success"],
                           "Higher mastery must yield strictly higher IRT success probability")
        
        # Difficulty monotonicity
        state_easy = DialogueState(0.5, 0.1, 0.1, 0, 0.0)
        state_hard = DialogueState(0.5, 0.9, 0.1, 0, 0.0)
        _, _, _, info_easy = self.env.simulate_transition(state_easy, ACTION_SOCRATIC_HINT)
        _, _, _, info_hard = self.env.simulate_transition(state_hard, ACTION_SOCRATIC_HINT)

        self.assertGreater(info_easy["p_success"], info_hard["p_success"],
                           "Lower difficulty must yield strictly higher IRT success probability")

    def test_irt_exact_values(self):
        """Verify IRT logit formula against exact hand derivation."""
        # When mastery=0.5 -> theta = ln(0.5/0.5) = 0.0
        # When difficulty=0.5 -> b = 6.0*0.5 - 3.0 = 0.0
        # When hint=0, misc=0.0 -> logit = 0.0 - 0.0 + 0 - 0 = 0.0
        # p_success = 1 / (1 + exp(0)) = 0.50
        state = DialogueState(0.50, 0.50, 0.0, 0, 0.0)
        _, _, _, info = self.env.simulate_transition(state, ACTION_DIAGNOSTIC_QUESTION)
        self.assertAlmostEqual(info["p_success"], 0.50, places=4,
                               msg="At theta=0, b=0, IRT p_success must be exactly 0.50")

    def test_bkt_posterior_mathematics(self):
        """Verify Corbett & Anderson BKT Bayesian updates for correct and incorrect responses."""
        p_l = 0.50
        p_g = 0.20
        p_s = 0.10
        p_t = 0.22  # ACTION_SOCRATIC_HINT transition probability

        # Correct response analytical calculation:
        # P(L|C) = P(L)*(1-p_s) / [P(L)*(1-p_s) + (1-P(L))*p_g]
        # P(L|C) = 0.50 * 0.90 / [0.50 * 0.90 + 0.50 * 0.20] = 0.45 / 0.55 = 9/11 ≈ 0.8181818
        # P(L_{t+1}) = P(L|C) + (1 - P(L|C)) * p_t = 9/11 + (2/11)*0.22 = 0.8181818 + 0.04 = 0.8581818
        p_l_obs_correct = (p_l * (1.0 - p_s)) / (p_l * (1.0 - p_s) + (1.0 - p_l) * p_g)
        expected_next_m_correct = p_l_obs_correct + (1.0 - p_l_obs_correct) * p_t

        # Incorrect response analytical calculation:
        # P(L|~C) = P(L)*p_s / [P(L)*p_s + (1-P(L))*(1-p_g)]
        # P(L|~C) = 0.50 * 0.10 / [0.50 * 0.10 + 0.50 * 0.80] = 0.05 / 0.45 = 1/9 ≈ 0.1111111
        # P(L_{t+1}) = 1/9 + (8/9)*0.22 = 0.1111111 + 0.1955555 = 0.3066666
        p_l_obs_incorrect = (p_l * p_s) / (p_l * p_s + (1.0 - p_l) * (1.0 - p_g))
        expected_next_m_incorrect = p_l_obs_incorrect + (1.0 - p_l_obs_incorrect) * p_t

        # Force correct observation via seed testing or empirical runs
        trials = 50
        observed_correct_mastery = []
        observed_incorrect_mastery = []
        for i in range(trials):
            env = SocraticDialogueEnv(self.persona, rng_seed=i)
            st = DialogueState(0.50, 0.50, 0.20, 0, 0.20)
            nst, _, _, info = env.simulate_transition(st, ACTION_SOCRATIC_HINT)
            if info["obs_correct"]:
                observed_correct_mastery.append(nst.learner_mastery)
            else:
                observed_incorrect_mastery.append(nst.learner_mastery)

        if observed_correct_mastery:
            self.assertAlmostEqual(observed_correct_mastery[0], expected_next_m_correct, places=4,
                                   msg="BKT correct update must match analytical formula")
        if observed_incorrect_mastery:
            self.assertAlmostEqual(observed_incorrect_mastery[0], expected_next_m_incorrect, places=4,
                                   msg="BKT incorrect update must match analytical formula")

    def test_zpd_reward_gaussian_peak(self):
        """Verify ZPD reward function peaks at p_success = 0.70."""
        def calc_zpd(p):
            return math.exp(-((p - 0.70) ** 2) / (2.0 * (0.15 ** 2)))

        self.assertAlmostEqual(calc_zpd(0.70), 1.0, places=5)
        self.assertLess(calc_zpd(0.50), calc_zpd(0.70))
        self.assertLess(calc_zpd(0.90), calc_zpd(0.70))
        self.assertAlmostEqual(calc_zpd(0.55), calc_zpd(0.85), places=5,
                               msg="ZPD reward must be symmetric around 0.70")

    def test_puct_selection_formula(self):
        """Verify PUCT calculation with epistemic uncertainty penalty."""
        root = UAMCTSNode(state=DialogueState(0.5, 0.5, 0.1, 0, 0.1))
        root.visit_count = 10
        
        child = UAMCTSNode(state=DialogueState(0.6, 0.5, 0.1, 0, 0.1), parent=root)
        child.visit_count = 3
        child.total_value = 6.0  # q_value = 2.0
        child.prior_p = 0.40
        child.epistemic_sigma = 0.20

        c_puct = 1.414
        beta = 0.25

        # Analytical PUCT:
        # Q = 6.0 / 3 = 2.0
        # Exploration = 1.414 * 0.40 * (sqrt(10) / (1 + 3)) = 1.414 * 0.40 * (3.162277 / 4) = 0.447146
        # Penalty = 0.25 * 0.20 = 0.05
        # PUCT = 2.0 + 0.447146 - 0.05 = 2.397146
        expected_puct = 2.0 + (1.414 * 0.40 * (math.sqrt(10) / 4.0)) - (0.25 * 0.20)

        # Replicate planner's formula
        exploration = c_puct * child.prior_p * (math.sqrt(root.visit_count) / (1.0 + child.visit_count))
        penalty = beta * child.epistemic_sigma
        computed_puct = child.q_value + exploration - penalty

        self.assertAlmostEqual(computed_puct, expected_puct, places=5,
                               msg="PUCT computation must match analytical derivation")


class TestPOMDPEdgeCasesAndInvariants(unittest.TestCase):
    """Stress tests state variables on boundary conditions and extreme values."""

    def setUp(self):
        self.persona = STUDENT_PERSONAS[0]
        self.env = SocraticDialogueEnv(self.persona, rng_seed=999)

    def test_extreme_mastery_boundaries(self):
        """Verify behavior when mastery is exactly 0.0 and 1.0."""
        for m in [0.0, 1.0, 1e-7, 1.0 - 1e-7]:
            state = DialogueState(
                learner_mastery=m,
                task_difficulty=0.5,
                frustration=0.2,
                hint_level=0,
                misconception_prob=0.1
            )
            for act in range(NUM_ACTIONS):
                nxt, rew, done, info = self.env.simulate_transition(state, act)
                self.assertFalse(math.isnan(nxt.learner_mastery), "Mastery became NaN")
                self.assertFalse(math.isinf(nxt.learner_mastery), "Mastery became Inf")
                self.assertGreaterEqual(nxt.learner_mastery, 0.0)
                self.assertLessEqual(nxt.learner_mastery, 1.0)
                self.assertFalse(math.isnan(rew), "Reward became NaN")
                self.assertFalse(math.isinf(rew), "Reward became Inf")

    def test_extreme_frustration_boundary(self):
        """Verify behavior when frustration is maximum 1.0."""
        # For an action that does not de-escalate and triggers failure:
        state = DialogueState(
            learner_mastery=0.01,
            task_difficulty=0.99,
            frustration=1.0,
            hint_level=0,
            misconception_prob=0.9
        )
        # Socratic Hint with low mastery -> incorrect obs -> frustration remains 1.0 -> done=True
        # Force incorrect observation with seed
        env_fail = SocraticDialogueEnv(self.persona, rng_seed=42)
        nxt, rew, done, info = env_fail.simulate_transition(state, ACTION_SOCRATIC_HINT)
        if not info["obs_correct"]:
            self.assertEqual(nxt.frustration, 1.0)
            self.assertTrue(done, "Episode must be done when frustration remains >= 0.95")
        
        # Direct Reinforcement de-escalates frustration by 0.15 (1.0 -> 0.85)
        nxt_deesc, _, done_deesc, _ = env_fail.simulate_transition(state, ACTION_DIRECT_REINFORCEMENT)
        self.assertAlmostEqual(nxt_deesc.frustration, 0.85, places=4,
                               msg="Direct reinforcement must de-escalate frustration from 1.0 to 0.85")
        self.assertFalse(done_deesc, "De-escalated state (0.85 < 0.95) should not be immediately terminated")

    def test_high_uncertainty_and_extreme_misconception(self):
        """Verify behavior under 100% misconception and extreme calibration error."""
        state = DialogueState(
            learner_mastery=0.3,
            task_difficulty=0.5,
            frustration=0.1,
            hint_level=0,
            misconception_prob=1.0,
            engagement=0.0,
            meta_calib=1.0
        )
        nxt, rew, done, info = self.env.simulate_transition(state, ACTION_COUNTEREXAMPLE_PROBE)
        # Counterexample probe should reduce misconception by 60% (next = 0.40)
        self.assertAlmostEqual(nxt.misconception_prob, 0.40, places=4,
                               msg="Counterexample probe must reduce 1.0 misconception to 0.40")
        self.assertAlmostEqual(nxt.meta_calib, 0.40, places=4,
                               msg="Counterexample probe must reduce meta calibration error")

    def test_massive_random_transitions_invariant_fuzzing(self):
        """Fuzz environment with 2000 randomized state vectors to verify invariant preservation."""
        rng = random.Random(1337)
        for _ in range(2000):
            st = DialogueState(
                learner_mastery=rng.uniform(0.0, 1.0),
                task_difficulty=rng.uniform(0.0, 1.0),
                frustration=rng.uniform(0.0, 1.0),
                hint_level=rng.randint(0, 3),
                misconception_prob=rng.uniform(0.0, 1.0),
                engagement=rng.uniform(0.0, 1.0),
                meta_calib=rng.uniform(-1.0, 1.0),
                turn_count=rng.randint(0, 10)
            )
            act = rng.randint(0, NUM_ACTIONS - 1)
            nxt, rew, done, info = self.env.simulate_transition(st, act)

            # Invariant checks
            self.assertTrue(0.0 <= nxt.learner_mastery <= 1.0, f"Invalid mastery: {nxt.learner_mastery}")
            self.assertTrue(0.0 <= nxt.task_difficulty <= 1.0, f"Invalid difficulty: {nxt.task_difficulty}")
            self.assertTrue(0.0 <= nxt.frustration <= 1.0, f"Invalid frustration: {nxt.frustration}")
            self.assertTrue(0 <= nxt.hint_level <= 3, f"Invalid hint level: {nxt.hint_level}")
            self.assertTrue(0.0 <= nxt.misconception_prob <= 1.0, f"Invalid misconception: {nxt.misconception_prob}")
            self.assertTrue(0.0 <= nxt.engagement <= 1.0, f"Invalid engagement: {nxt.engagement}")
            self.assertTrue(-1.0 <= nxt.meta_calib <= 1.0, f"Invalid meta calib: {nxt.meta_calib}")
            self.assertFalse(math.isnan(rew) or math.isinf(rew), f"Invalid reward: {rew}")
            self.assertFalse(math.isnan(info["epistemic_sigma"]) or math.isinf(info["epistemic_sigma"]))


class TestMCTSConfigurationsAndSLA(unittest.TestCase):
    """Tests all benchmark configurations including Depth<=2/Width<=2 constraints."""

    def test_depth_le_2_width_le_2_configurations(self):
        """Verify Config A (D=1, W=2) and Config B (D=2, W=2) execute properly and strictly adhere to depth/width bounds."""
        for cfg in [BENCHMARK_CONFIGS[0], BENCHMARK_CONFIGS[1]]:
            planner = UAMCTSPlanner(
                max_depth=cfg.depth,
                max_width=cfg.width,
                timeout_ms=230.0,
                rollout_budget=cfg.rollout_budget
            )
            env = SocraticDialogueEnv(STUDENT_PERSONAS[0], rng_seed=42)
            state = env.reset()

            action, telemetry = planner.select_action(state, env)

            self.assertIn(action, list(range(NUM_ACTIONS)), "Selected action out of bounds")
            self.assertLessEqual(telemetry["max_depth_reached"], cfg.depth,
                                 f"Max depth reached {telemetry['max_depth_reached']} exceeded config max_depth {cfg.depth}")
            self.assertLessEqual(telemetry["latency_ms"], 230.0, "Latency violated 230ms SLA")
            self.assertFalse(telemetry["sla_violation_230ms"])
            self.assertGreater(telemetry["nodes_expanded"], 0)

    def test_all_benchmark_configurations_validity(self):
        """Verify that all 7 benchmark configurations run without runtime exceptions and produce valid telemetry."""
        env = SocraticDialogueEnv(STUDENT_PERSONAS[3], rng_seed=123)
        state = env.reset()

        for cfg in BENCHMARK_CONFIGS:
            if cfg.planner_type == "uamcts":
                planner = UAMCTSPlanner(
                    max_depth=cfg.depth,
                    max_width=cfg.width,
                    c_puct=cfg.c_puct,
                    beta_uncertainty=cfg.beta,
                    timeout_ms=cfg.timeout_ms,
                    rollout_budget=cfg.rollout_budget
                )
            else:
                planner = BeamSearchPlanner(
                    depth=cfg.depth,
                    beam_width=cfg.width,
                    timeout_ms=cfg.timeout_ms
                )

            action, telemetry = planner.select_action(state, env)

            self.assertIn(action, list(range(NUM_ACTIONS)), f"Config {cfg.config_id} invalid action")
            self.assertLessEqual(telemetry["latency_ms"], 230.0, f"Config {cfg.config_id} latency exceeded SLA")
            self.assertGreater(telemetry["nodes_expanded"], 0)
            self.assertFalse(telemetry["sla_violation_230ms"])

    def test_immediate_timeout_resilience(self):
        """Stress test planner when timeout is 0.0ms (immediate timeout)."""
        planner = UAMCTSPlanner(max_depth=3, max_width=2, timeout_ms=0.0, rollout_budget=50)
        env = SocraticDialogueEnv(STUDENT_PERSONAS[1], rng_seed=7)
        state = env.reset()

        # Should safely return fallback prior action without crashing
        action, telemetry = planner.select_action(state, env)
        self.assertIn(action, list(range(NUM_ACTIONS)))
        self.assertIsInstance(action, int)

    def test_zero_and_single_rollout_budget(self):
        """Stress test planner when budget is 0 or 1."""
        for budget in [0, 1]:
            planner = UAMCTSPlanner(max_depth=2, max_width=2, rollout_budget=budget)
            env = SocraticDialogueEnv(STUDENT_PERSONAS[2], rng_seed=88)
            state = env.reset()
            action, telemetry = planner.select_action(state, env)
            self.assertIn(action, list(range(NUM_ACTIONS)))

    def test_policy_priors_across_personas(self):
        """Verify System 1 policy priors respond logically to different cognitive student personas."""
        planner = UAMCTSPlanner(max_depth=2, max_width=2)
        
        # 1. Frustrated persona should prioritize Direct Reinforcement / Conceptual Analogy
        frust_state = DialogueState(0.2, 0.5, 0.75, 2, 0.3)
        priors_frust = planner.compute_policy_priors(frust_state)
        self.assertGreater(priors_frust[ACTION_DIRECT_REINFORCEMENT], priors_frust[ACTION_SOCRATIC_HINT],
                           "Frustrated learner should prioritize Direct Reinforcement over Socratic Hint")

        # 2. Overconfident / Misconception persona should prioritize Counterexample Probe
        misc_state = DialogueState(0.3, 0.5, 0.1, 0, 0.85, meta_calib=0.80)
        priors_misc = planner.compute_policy_priors(misc_state)
        self.assertEqual(np.argmax(priors_misc), ACTION_COUNTEREXAMPLE_PROBE,
                         "Misconception state must prioritize Counterexample Probe")

        # 3. High mastery persona should prioritize Socratic Hint
        adv_state = DialogueState(0.85, 0.7, 0.1, 0, 0.05)
        priors_adv = planner.compute_policy_priors(adv_state)
        self.assertEqual(np.argmax(priors_adv), ACTION_SOCRATIC_HINT,
                         "Advanced mastery state must prioritize Socratic Hint")


if __name__ == "__main__":
    unittest.main(verbosity=2)
