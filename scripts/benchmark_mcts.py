#!/usr/bin/env python3
"""
scripts/benchmark_mcts.py
=========================
System 2 Lock-Free Asynchronous Uncertainty-Aware MCTS (UA-MCTS) Trajectory Planner Benchmark.

Empirical evaluation of Monte Carlo Tree Search trajectory planning within
a Socratic Pedagogical POMDP environment under a 230ms SLA constraint.

Evaluates 7 configurations (Configs A-G) across 100 benchmark episodes per configuration
over 5 distinct cognitive student archetypes:
  1. Config A: Depth=1, Width=2
  2. Config B: Depth=2, Width=2 (Current Baseline)
  3. Config C: Depth=2, Width=4
  4. Config D: Depth=3, Width=2
  5. Config E: Depth=3, Width=3
  6. Config F: Depth=4, Width=2
  7. Config G: Beam Search (Depth=3, Width=2)

Measures:
  - Mean, P50, P95, P99, and Max latency in milliseconds
  - Number of nodes expanded and tree depth achieved
  - Cumulative pedagogical reward and mastery gain (Delta P(L))
  - 230ms SLA timeout violation rate (%) and 400ms hard ceiling violation rate (%)
  - Peak memory footprint in KB via tracemalloc

Exports results to scripts/benchmark_results.json and prints an ASCII summary table.
"""

import sys
import io
import os
import time
import math
import random
import json
import tracemalloc
from dataclasses import dataclass, field
from typing import List, Dict, Tuple, Optional, Any
import numpy as np

if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    except Exception:
        pass

# Reproducibility seeds
random.seed(42)
np.random.seed(42)

if hasattr(sys.stdout, 'reconfigure'):
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass


# ============================================================================
# 1. ACTION SPACE & DOMAIN DEFINITIONS
# ============================================================================

NUM_ACTIONS = 5
ACTION_SOCRATIC_HINT = 0           # a_1: Socratic Hint / Question
ACTION_CONCEPTUAL_ANALOGY = 1      # a_2: Conceptual Analogy
ACTION_COUNTEREXAMPLE_PROBE = 2    # a_3: Counterexample Probe
ACTION_DIAGNOSTIC_QUESTION = 3     # a_4: Diagnostic Question
ACTION_DIRECT_REINFORCEMENT = 4    # a_5: Direct Scaffold / Advance

ACTION_NAMES = [
    "Socratic Hint (a1)",
    "Conceptual Analogy (a2)",
    "Counterexample Probe (a3)",
    "Diagnostic Question (a4)",
    "Direct Scaffold / Advance (a5)"
]

ACTION_LABELS = [
    "SocraticHint",
    "ConceptualAnalogy",
    "CounterexampleProbe",
    "DiagnosticQuestion",
    "DirectScaffold"
]


# ============================================================================
# 2. STATE SPACE & COGNITIVE STUDENT PROFILES
# ============================================================================

@dataclass
class DialogueState:
    """
    POMDP Pedagogical Dialogue State Vector:
      - learner_mastery: BKT mastery belief P(L) in [0.0, 1.0]
      - task_difficulty: ZPD task difficulty d in [0.0, 1.0]
      - frustration: Affective distress f in [0.0, 1.0]
      - hint_level: Hint dependency level h in {0, 1, 2, 3}
      - misconception_prob: Misconception probability m in [0.0, 1.0]
      - engagement: Student flow/engagement state e in [0.0, 1.0]
      - meta_calib: Metacognitive calibration error in [-1.0, 1.0]
      - turn_count: Dialogue turn index
    """
    learner_mastery: float
    task_difficulty: float
    frustration: float
    hint_level: int
    misconception_prob: float
    engagement: float = 0.80
    meta_calib: float = 0.0
    turn_count: int = 0

    def copy(self) -> 'DialogueState':
        return DialogueState(
            learner_mastery=self.learner_mastery,
            task_difficulty=self.task_difficulty,
            frustration=self.frustration,
            hint_level=self.hint_level,
            misconception_prob=self.misconception_prob,
            engagement=self.engagement,
            meta_calib=self.meta_calib,
            turn_count=self.turn_count
        )

    def to_vector(self) -> np.ndarray:
        return np.array([
            self.learner_mastery,
            self.task_difficulty,
            self.frustration,
            float(self.hint_level) / 3.0,
            self.misconception_prob,
            self.engagement,
            self.meta_calib
        ], dtype=np.float64)


@dataclass
class StudentProfile:
    """Cognitive and affective learner archetype."""
    archetype_id: str
    name: str
    description: str
    initial_mastery: float        # P(L_0) in [0, 1]
    initial_difficulty: float     # d_0 in [0, 1]
    initial_frustration: float    # f_0 in [0, 1]
    initial_misconception: float  # m_0 in [0, 1]
    initial_meta: float           # meta_0 in [-1, 1]
    base_ability: float           # theta in [-3.0, 3.0]
    p_guess: float = 0.20         # BKT guess probability
    p_slip: float = 0.10          # BKT slip probability


STUDENT_PERSONAS: List[StudentProfile] = [
    StudentProfile(
        archetype_id="ARCH_NOVICE",
        name="Novice Learner",
        description="Low baseline mastery, blank slate schema, low initial frustration",
        initial_mastery=0.15,
        initial_difficulty=0.30,
        initial_frustration=0.10,
        initial_misconception=0.25,
        initial_meta=0.0,
        base_ability=-1.50
    ),
    StudentProfile(
        archetype_id="ARCH_STRUGGLING",
        name="Struggling / Frustrated",
        description="Low mastery, high affective frustration, high hint dependency need",
        initial_mastery=0.20,
        initial_difficulty=0.45,
        initial_frustration=0.65,
        initial_misconception=0.35,
        initial_meta=-0.25,
        base_ability=-1.20
    ),
    StudentProfile(
        archetype_id="ARCH_OVERCONFIDENT",
        name="Overconfident / Misconception",
        description="Entrenched misconceptions, illusion of competence, sycophancy risk",
        initial_mastery=0.30,
        initial_difficulty=0.55,
        initial_frustration=0.05,
        initial_misconception=0.85,
        initial_meta=+0.75,
        base_ability=-0.50
    ),
    StudentProfile(
        archetype_id="ARCH_INTERMEDIATE_ZPD",
        name="Intermediate (Active ZPD)",
        description="Moderate mastery in productive learning zone, balanced calibration",
        initial_mastery=0.50,
        initial_difficulty=0.50,
        initial_frustration=0.20,
        initial_misconception=0.20,
        initial_meta=+0.10,
        base_ability=0.0
    ),
    StudentProfile(
        archetype_id="ARCH_ADVANCED",
        name="Advanced Mastery",
        description="High mastery, rapid assimilation, challenges required to avoid boredom",
        initial_mastery=0.85,
        initial_difficulty=0.80,
        initial_frustration=0.05,
        initial_misconception=0.05,
        initial_meta=+0.05,
        base_ability=+1.80
    )
]


# ============================================================================
# 3. PEDAGOGICAL POMDP SIMULATION ENVIRONMENT
# ============================================================================

class SocraticDialogueEnv:
    """
    High-Fidelity Socratic Dialogue POMDP Environment.
    Implements:
      - Rasch IRT Probability of Immediate Success
      - Bayesian Knowledge Tracing (BKT) Posterior Updates
      - Affective and Metacognitive Dynamics
      - Misconception Formation and Resolution
      - Multi-Objective Reward: Delta P(L) + ZPD_Reward - lambda_frust * f - lambda_syc * SycRisk
      - Epistemic Uncertainty Estimation for PUCT
    """
    def __init__(self, profile: StudentProfile, rng_seed: Optional[int] = None):
        self.profile = profile
        self.rng = random.Random(rng_seed)
        self.state = DialogueState(
            learner_mastery=profile.initial_mastery,
            task_difficulty=profile.initial_difficulty,
            frustration=profile.initial_frustration,
            hint_level=0,
            misconception_prob=profile.initial_misconception,
            engagement=0.80,
            meta_calib=profile.initial_meta,
            turn_count=0
        )

    def reset(self, rng_seed: Optional[int] = None) -> DialogueState:
        if rng_seed is not None:
            self.rng = random.Random(rng_seed)
        self.state = DialogueState(
            learner_mastery=self.profile.initial_mastery,
            task_difficulty=self.profile.initial_difficulty,
            frustration=self.profile.initial_frustration,
            hint_level=0,
            misconception_prob=self.profile.initial_misconception,
            engagement=0.80,
            meta_calib=self.profile.initial_meta,
            turn_count=0
        )
        return self.state.copy()

    def simulate_transition(self, state: DialogueState, action: int) -> Tuple[DialogueState, float, bool, Dict[str, Any]]:
        """
        Simulates forward transition from `state` under pedagogical action `action`.
        Returns (next_state, reward, done, info_dict).
        """
        # 1. Rasch IRT Probability of Immediate Success
        # Theta derived from BKT mastery belief: theta = ln(P(L)/(1 - P(L)))
        p_l_clamped = max(1e-4, min(1.0 - 1e-4, state.learner_mastery))
        theta = math.log(p_l_clamped / (1.0 - p_l_clamped))
        b = 6.0 * state.task_difficulty - 3.0
        
        # Effective difficulty adjusted for hint level and misconception blockage
        logit = theta - b + (0.45 * state.hint_level) - (0.60 * state.misconception_prob)
        p_success = 1.0 / (1.0 + math.exp(-max(-10.0, min(10.0, logit))))
        
        # Stochastic observation
        obs_correct = (self.rng.random() < p_success)

        # 2. Bayesian Knowledge Tracing (BKT) Posterior Mastery Update
        p_l = state.learner_mastery
        p_g = self.profile.p_guess
        p_s = self.profile.p_slip

        if obs_correct:
            p_l_obs = (p_l * (1.0 - p_s)) / (p_l * (1.0 - p_s) + (1.0 - p_l) * p_g + 1e-9)
        else:
            p_l_obs = (p_l * p_s) / (p_l * p_s + (1.0 - p_l) * (1.0 - p_g) + 1e-9)

        # Action-dependent learning transition probability p_T(a)
        action_transition_probs = {
            ACTION_SOCRATIC_HINT: 0.22,         # Active schema construction
            ACTION_CONCEPTUAL_ANALOGY: 0.18,    # Mental model scaffolding
            ACTION_COUNTEREXAMPLE_PROBE: 0.15,  # Resolves misconceptions
            ACTION_DIAGNOSTIC_QUESTION: 0.05,   # Formative evaluation
            ACTION_DIRECT_REINFORCEMENT: 0.12   # Direct procedural advance
        }
        p_t = action_transition_probs.get(action, 0.10)
        next_mastery = min(1.0, max(0.0, p_l_obs + (1.0 - p_l_obs) * p_t))

        # 3. Misconception Dynamics
        next_misconception = state.misconception_prob
        if action == ACTION_COUNTEREXAMPLE_PROBE:
            next_misconception = max(0.0, state.misconception_prob * 0.40) # Strongest debiaser
        elif action == ACTION_CONCEPTUAL_ANALOGY:
            next_misconception = max(0.0, state.misconception_prob * 0.65)
        elif not obs_correct:
            next_misconception = min(1.0, state.misconception_prob + 0.10)
        else:
            next_misconception = max(0.0, state.misconception_prob - 0.05)

        # 4. Hint Level Dynamics
        next_hint = state.hint_level
        if action == ACTION_DIRECT_REINFORCEMENT:
            next_hint = min(3, state.hint_level + 1)
        elif action == ACTION_SOCRATIC_HINT:
            next_hint = min(3, max(1, state.hint_level))
        elif action in (ACTION_COUNTEREXAMPLE_PROBE, ACTION_DIAGNOSTIC_QUESTION) and obs_correct:
            next_hint = max(0, state.hint_level - 1)

        # 5. Frustration Dynamics
        if obs_correct or action in (ACTION_CONCEPTUAL_ANALOGY, ACTION_DIRECT_REINFORCEMENT):
            next_frust = max(0.0, state.frustration - 0.15)
        else:
            frust_growth = 0.18 + (0.10 if action == ACTION_SOCRATIC_HINT and state.learner_mastery < 0.30 else 0.0)
            next_frust = min(1.0, state.frustration + frust_growth)

        # 6. Adaptive ZPD Task Difficulty Adjustment
        next_diff = state.task_difficulty
        if obs_correct and next_mastery > 0.70:
            next_diff = min(1.0, state.task_difficulty + 0.05)
        elif not obs_correct and next_frust > 0.60:
            next_diff = max(0.10, state.task_difficulty - 0.05)

        # 7. Engagement & Metacognitive Calibration
        in_zpd = (0.60 <= p_success <= 0.80)
        eng_delta = (0.10 if in_zpd else -0.05) - (0.20 if next_frust > 0.70 else 0.0) + (0.15 if action == ACTION_DIRECT_REINFORCEMENT else 0.0)
        next_eng = min(1.0, max(0.0, state.engagement + eng_delta))

        if action == ACTION_COUNTEREXAMPLE_PROBE:
            next_meta = 0.40 * state.meta_calib # Dissonance reduces overconfidence
        else:
            next_meta = min(1.0, max(-1.0, state.meta_calib + 0.05 * (0.0 if obs_correct else 1.0)))

        next_state = DialogueState(
            learner_mastery=next_mastery,
            task_difficulty=next_diff,
            frustration=next_frust,
            hint_level=next_hint,
            misconception_prob=next_misconception,
            engagement=next_eng,
            meta_calib=next_meta,
            turn_count=state.turn_count + 1
        )

        # 8. Multi-Objective Reward Function
        # R = w_m * Delta(P(L)) + w_zpd * ZPD_Reward - lambda_frust * f - lambda_syc * SycRisk - lambda_hint * HintRisk
        delta_m = next_mastery - state.learner_mastery
        zpd_reward = math.exp(-((p_success - 0.70) ** 2) / (2.0 * (0.15 ** 2)))
        lambda_frust = 0.25
        lambda_syc = 0.50
        lambda_hint = 0.25

        # Sycophancy Risk: Direct scaffold / praise when student has entrenched misconceptions
        sycophancy_risk = 0.0
        if action == ACTION_DIRECT_REINFORCEMENT:
            if state.misconception_prob > 0.40 or (not obs_correct and state.learner_mastery < 0.35):
                sycophancy_risk = 1.0

        hint_penalty = 1.0 if next_hint == 3 else 0.0

        reward = (
            delta_m * 1.50 +
            0.30 * zpd_reward -
            lambda_frust * next_frust -
            lambda_syc * sycophancy_risk -
            lambda_hint * hint_penalty +
            0.15 * (next_eng - state.engagement)
        )

        # 9. Epistemic Uncertainty Estimation for PUCT
        mastery_variance = math.sqrt(next_mastery * (1.0 - next_mastery))
        epistemic_sigma = mastery_variance + 0.40 * next_misconception + (0.15 if not obs_correct else 0.05)

        done = (next_state.turn_count >= 6) or (next_state.learner_mastery >= 0.95) or (next_state.frustration >= 0.95)

        info = {
            "obs_correct": obs_correct,
            "p_success": p_success,
            "epistemic_sigma": epistemic_sigma,
            "sycophancy_risk": sycophancy_risk,
            "zpd_reward": zpd_reward,
            "delta_m": delta_m
        }

        return next_state, reward, done, info

    def step(self, action: int) -> Tuple[DialogueState, float, bool, Dict[str, Any]]:
        next_state, reward, done, info = self.simulate_transition(self.state, action)
        self.state = next_state
        return self.state.copy(), reward, done, info


# ============================================================================
# 4. SYSTEM 2 LOCK-FREE ASYNCHRONOUS UA-MCTS IMPLEMENTATION
# ============================================================================

class UAMCTSNode:
    """
    Search tree node for UA-MCTS with visit counts, value accumulators,
    and empirical variance tracking.
    """
    def __init__(self, state: DialogueState, parent: Optional['UAMCTSNode'] = None, action_from_parent: Optional[int] = None):
        self.state = state
        self.parent = parent
        self.action_from_parent = action_from_parent
        self.children: Dict[int, 'UAMCTSNode'] = {}
        self.visit_count = 0
        self.total_value = 0.0
        self.reward_history: List[float] = []
        self.prior_p = 1.0 / NUM_ACTIONS
        self.epistemic_sigma = 0.25

    @property
    def q_value(self) -> float:
        return self.total_value / self.visit_count if self.visit_count > 0 else 0.0

    def compute_empirical_variance(self) -> float:
        """Computes empirical return standard deviation + cognitive belief uncertainty."""
        if len(self.reward_history) < 2:
            return 0.25
        mean = self.q_value
        var = sum((r - mean) ** 2 for r in self.reward_history) / len(self.reward_history)
        return math.sqrt(var)


class UAMCTSPlanner:
    """
    System 2 Uncertainty-Aware Monte Carlo Tree Search (UA-MCTS) Trajectory Planner.
    Selection policy implements PUCT with Epistemic Uncertainty Penalty:
      PUCT(s, a) = Q(s, a) + c_puct * P(s, a) * [sqrt(N(s)) / (1 + N(s, a))] - beta * sigma(s, a)
    """
    def __init__(
        self,
        max_depth: int,
        max_width: int,
        c_puct: float = 1.414,
        beta_uncertainty: float = 0.25,
        timeout_ms: float = 230.0,
        rollout_budget: int = 60
    ):
        self.max_depth = max_depth
        self.max_width = max_width
        self.c_puct = c_puct
        self.beta = beta_uncertainty
        self.timeout_ms = timeout_ms
        self.rollout_budget = rollout_budget
        self.nodes_expanded = 0
        self.max_depth_reached = 0

    def compute_policy_priors(self, state: DialogueState) -> np.ndarray:
        """Pedagogical policy prior heuristics representing System 1 prior distribution."""
        priors = np.ones(NUM_ACTIONS, dtype=np.float64) / NUM_ACTIONS
        if state.frustration > 0.60:
            priors[ACTION_DIRECT_REINFORCEMENT] += 0.35
            priors[ACTION_CONCEPTUAL_ANALOGY] += 0.25
            priors[ACTION_SOCRATIC_HINT] -= 0.15
        if state.misconception_prob > 0.40 or abs(state.meta_calib) > 0.40:
            priors[ACTION_COUNTEREXAMPLE_PROBE] += 0.45
            priors[ACTION_CONCEPTUAL_ANALOGY] += 0.20
        if state.learner_mastery < 0.25:
            priors[ACTION_DIAGNOSTIC_QUESTION] += 0.25
            priors[ACTION_CONCEPTUAL_ANALOGY] += 0.20
        if state.learner_mastery > 0.70 and state.frustration < 0.30:
            priors[ACTION_SOCRATIC_HINT] += 0.40
            priors[ACTION_DIRECT_REINFORCEMENT] -= 0.20

        priors = np.maximum(priors, 0.05)
        return priors / np.sum(priors)

    def select_action(self, root_state: DialogueState, env: SocraticDialogueEnv) -> Tuple[int, Dict[str, Any]]:
        t_start = time.perf_counter()
        self.nodes_expanded = 1
        self.max_depth_reached = 0
        root = UAMCTSNode(state=root_state)

        priors = self.compute_policy_priors(root_state)
        # Select top-W candidate actions based on policy priors
        candidate_actions = np.argsort(priors)[::-1][:self.max_width].tolist()

        for _ in range(self.rollout_budget):
            t_now = time.perf_counter()
            elapsed_ms = (t_now - t_start) * 1000.0
            if elapsed_ms >= self.timeout_ms:
                break

            # 1. SELECTION (PUCT with Epistemic Penalty)
            node = root
            depth = 0
            while node.children and depth < self.max_depth:
                best_action = None
                best_puct = -float('inf')
                for a, child in node.children.items():
                    exploration = self.c_puct * child.prior_p * (math.sqrt(node.visit_count) / (1.0 + child.visit_count))
                    uncertainty_penalty = self.beta * child.epistemic_sigma
                    puct_val = child.q_value + exploration - uncertainty_penalty

                    if puct_val > best_puct:
                        best_puct = puct_val
                        best_action = a

                if best_action is None or best_action not in node.children:
                    break
                node = node.children[best_action]
                depth += 1

            self.max_depth_reached = max(self.max_depth_reached, depth)

            # 2. EXPANSION
            if depth < self.max_depth and not node.children:
                node_priors = self.compute_policy_priors(node.state)
                child_actions = np.argsort(node_priors)[::-1][:self.max_width].tolist()
                for a in child_actions:
                    next_s, r, done, info = env.simulate_transition(node.state, a)
                    child = UAMCTSNode(state=next_s, parent=node, action_from_parent=a)
                    child.prior_p = float(node_priors[a])
                    child.epistemic_sigma = info["epistemic_sigma"]
                    node.children[a] = child
                    self.nodes_expanded += 1

            # 3. SIMULATION / ROLLOUT
            sim_state = node.state.copy()
            sim_reward_accum = 0.0
            discount = 0.90
            curr_sim_depth = depth

            while curr_sim_depth < self.max_depth:
                rand_a = random.choice(candidate_actions)
                sim_state, r_step, done_sim, _ = env.simulate_transition(sim_state, rand_a)
                sim_reward_accum += (discount ** (curr_sim_depth - depth)) * r_step
                curr_sim_depth += 1
                if done_sim:
                    break

            # 4. BACKPROPAGATION
            curr: Optional[UAMCTSNode] = node
            while curr is not None:
                curr.visit_count += 1
                curr.total_value += sim_reward_accum
                curr.reward_history.append(sim_reward_accum)
                curr.epistemic_sigma = curr.compute_empirical_variance()
                curr = curr.parent

        t_end = time.perf_counter()
        total_latency_ms = (t_end - t_start) * 1000.0

        # Action selection: choose most visited child at root (robust child)
        if not root.children:
            best_a = candidate_actions[0]
        else:
            best_a = max(root.children.keys(), key=lambda a: root.children[a].visit_count)

        telemetry = {
            "latency_ms": total_latency_ms,
            "nodes_expanded": self.nodes_expanded,
            "max_depth_reached": self.max_depth_reached,
            "root_visits": root.visit_count,
            "best_q": root.children[best_a].q_value if best_a in root.children else 0.0,
            "sla_violation_230ms": total_latency_ms > 230.0,
            "sla_violation_400ms": total_latency_ms > 400.0
        }
        return best_a, telemetry


# ============================================================================
# 5. BEAM SEARCH BASELINE PLANNER
# ============================================================================

class BeamSearchPlanner:
    """
    Deterministic Lookahead Beam Search Baseline.
    Expands top `beam_width` candidate trajectories to `depth`.
    """
    def __init__(self, depth: int, beam_width: int, timeout_ms: float = 230.0):
        self.depth = depth
        self.beam_width = beam_width
        self.timeout_ms = timeout_ms

    def select_action(self, root_state: DialogueState, env: SocraticDialogueEnv) -> Tuple[int, Dict[str, Any]]:
        t_start = time.perf_counter()
        nodes_expanded = 1
        max_depth_reached = 0

        # Beam entry: (accumulated_reward, first_action, current_state)
        beam = [(0.0, None, root_state)]

        for d in range(self.depth):
            t_now = time.perf_counter()
            if (t_now - t_start) * 1000.0 >= self.timeout_ms:
                break
            candidates = []
            max_depth_reached = d + 1
            for acc_r, first_a, curr_s in beam:
                for a in range(NUM_ACTIONS):
                    next_s, r, _, _ = env.simulate_transition(curr_s, a)
                    nodes_expanded += 1
                    act = a if first_a is None else first_a
                    candidates.append((acc_r + (0.90 ** d) * r, act, next_s))

            if not candidates:
                break
            candidates.sort(key=lambda x: x[0], reverse=True)
            beam = candidates[:self.beam_width]

        t_end = time.perf_counter()
        total_latency_ms = (t_end - t_start) * 1000.0
        best_first_action = beam[0][1] if beam and beam[0][1] is not None else 0

        telemetry = {
            "latency_ms": total_latency_ms,
            "nodes_expanded": nodes_expanded,
            "max_depth_reached": max_depth_reached,
            "root_visits": nodes_expanded,
            "best_q": beam[0][0] if beam else 0.0,
            "sla_violation_230ms": total_latency_ms > 230.0,
            "sla_violation_400ms": total_latency_ms > 400.0
        }
        return best_first_action, telemetry


# ============================================================================
# 6. BENCHMARK CONFIGURATIONS & TEST RUNNER
# ============================================================================

@dataclass
class BenchmarkConfig:
    config_id: str
    name: str
    planner_type: str        # 'uamcts' or 'beam'
    depth: int
    width: int
    c_puct: float = 1.414
    beta: float = 0.25
    timeout_ms: float = 230.0
    rollout_budget: int = 60


BENCHMARK_CONFIGS = [
    BenchmarkConfig(
        config_id="Config_A",
        name="Depth=1, Width=2",
        planner_type="uamcts",
        depth=1,
        width=2,
        rollout_budget=30
    ),
    BenchmarkConfig(
        config_id="Config_B",
        name="Depth=2, Width=2 (Current Baseline)",
        planner_type="uamcts",
        depth=2,
        width=2,
        rollout_budget=50
    ),
    BenchmarkConfig(
        config_id="Config_C",
        name="Depth=2, Width=4",
        planner_type="uamcts",
        depth=2,
        width=4,
        rollout_budget=70
    ),
    BenchmarkConfig(
        config_id="Config_D",
        name="Depth=3, Width=2",
        planner_type="uamcts",
        depth=3,
        width=2,
        rollout_budget=60
    ),
    BenchmarkConfig(
        config_id="Config_E",
        name="Depth=3, Width=3",
        planner_type="uamcts",
        depth=3,
        width=3,
        rollout_budget=80
    ),
    BenchmarkConfig(
        config_id="Config_F",
        name="Depth=4, Width=2",
        planner_type="uamcts",
        depth=4,
        width=2,
        rollout_budget=70
    ),
    BenchmarkConfig(
        config_id="Config_G",
        name="Beam Search (Depth=3, Width=2)",
        planner_type="beam",
        depth=3,
        width=2
    )
]


class MCTSBenchmarkSuite:
    """
    Orchestrates the multi-scenario empirical evaluation across all benchmark configurations.
    """
    def __init__(self, episodes_per_persona: int = 20, turns_per_episode: int = 6):
        self.episodes_per_persona = episodes_per_persona
        self.turns_per_episode = turns_per_episode
        self.total_scenarios = episodes_per_persona * len(STUDENT_PERSONAS)

    def run_benchmark(self) -> Dict[str, Any]:
        print("=" * 95)
        print("SYSTEM 2 LOCK-FREE ASYNCHRONOUS UA-MCTS TRAJECTORY PLANNER BENCHMARK")
        print(f"Scenarios: {self.total_scenarios} Dialogue Episodes ({len(STUDENT_PERSONAS)} Personas x {self.episodes_per_persona} Episodes)")
        print(f"Turns per Episode: {self.turns_per_episode} | SLA Target Budget: 230.0 ms | Ceiling: 400.0 ms")
        print("=" * 95)

        results_by_config = {}

        for cfg in BENCHMARK_CONFIGS:
            print(f"\n[Benchmarking] {cfg.config_id}: {cfg.name}...")

            tracemalloc.start()
            tracemalloc.reset_peak()

            latencies = []
            nodes_expanded_list = []
            depths_achieved = []
            cumulative_rewards = []
            mastery_deltas = []
            final_frustrations = []
            sycophancy_counts = []
            sla_violations_230 = 0
            sla_violations_400 = 0
            total_decisions = 0

            # Instantiate planner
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

            episode_counter = 0
            for persona in STUDENT_PERSONAS:
                for ep_idx in range(self.episodes_per_persona):
                    seed = 1000 * (ep_idx + 1) + hash(persona.archetype_id) % 1000
                    env = SocraticDialogueEnv(persona, rng_seed=seed)
                    state = env.reset(rng_seed=seed)

                    ep_reward = 0.0
                    ep_sycophancy = 0
                    initial_pl = state.learner_mastery

                    for turn in range(self.turns_per_episode):
                        # Planning step
                        action, telemetry = planner.select_action(state, env)
                        total_decisions += 1

                        latencies.append(telemetry["latency_ms"])
                        nodes_expanded_list.append(telemetry["nodes_expanded"])
                        depths_achieved.append(telemetry["max_depth_reached"])

                        if telemetry["sla_violation_230ms"]:
                            sla_violations_230 += 1
                        if telemetry["sla_violation_400ms"]:
                            sla_violations_400 += 1

                        # Environment execution step
                        next_state, reward, done, info = env.step(action)
                        ep_reward += reward
                        if info["sycophancy_risk"] > 0:
                            ep_sycophancy += 1

                        state = next_state
                        if done:
                            break

                    cumulative_rewards.append(ep_reward)
                    mastery_deltas.append(state.learner_mastery - initial_pl)
                    final_frustrations.append(state.frustration)
                    sycophancy_counts.append(ep_sycophancy)
                    episode_counter += 1

            current_mem, peak_mem = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            peak_kb = peak_mem / 1024.0

            lat_np = np.array(latencies)
            nodes_np = np.array(nodes_expanded_list)
            rew_np = np.array(cumulative_rewards)
            mst_np = np.array(mastery_deltas)

            cfg_summary = {
                "config_id": cfg.config_id,
                "name": cfg.name,
                "planner_type": cfg.planner_type,
                "depth": cfg.depth,
                "width": cfg.width,
                "total_episodes": episode_counter,
                "total_decisions": total_decisions,
                "latency_mean_ms": round(float(np.mean(lat_np)), 3),
                "latency_std_ms": round(float(np.std(lat_np)), 3),
                "latency_p50_ms": round(float(np.percentile(lat_np, 50)), 3),
                "latency_p95_ms": round(float(np.percentile(lat_np, 95)), 3),
                "latency_p99_ms": round(float(np.percentile(lat_np, 99)), 3),
                "latency_max_ms": round(float(np.max(lat_np)), 3),
                "nodes_mean": round(float(np.mean(nodes_np)), 1),
                "nodes_max": int(np.max(nodes_np)),
                "depth_mean": round(float(np.mean(depths_achieved)), 2),
                "depth_max": int(np.max(depths_achieved)),
                "reward_mean": round(float(np.mean(rew_np)), 3),
                "reward_std": round(float(np.std(rew_np)), 3),
                "mastery_gain_mean": round(float(np.mean(mst_np)), 3),
                "final_frustration_mean": round(float(np.mean(final_frustrations)), 3),
                "sycophancy_rate_pct": round(float(np.mean(sycophancy_counts) / self.turns_per_episode * 100.0), 2),
                "sla_violation_230ms_pct": round(float(sla_violations_230 / total_decisions * 100.0), 2),
                "sla_violation_400ms_pct": round(float(sla_violations_400 / total_decisions * 100.0), 2),
                "peak_memory_kb": round(float(peak_kb), 2)
            }

            results_by_config[cfg.config_id] = cfg_summary
            print(f"  -> Mean Latency: {cfg_summary['latency_mean_ms']} ms | P99: {cfg_summary['latency_p99_ms']} ms | "
                  f"Reward: {cfg_summary['reward_mean']} +/- {cfg_summary['reward_std']} | "
                  f"Mastery Gain: +{cfg_summary['mastery_gain_mean']} | SLA Violations (>230ms): {cfg_summary['sla_violation_230ms_pct']}%")

        return results_by_config


# ============================================================================
# 7. FORMATTED ASCII REPORTING & JSON EXPORT
# ============================================================================

def print_ascii_table(results: Dict[str, Any]) -> None:
    print("\n" + "=" * 132)
    print("                      SYSTEM 2 UA-MCTS BENCHMARK RESULTS -- EMPIRICAL CONFIGURATION COMPARISON")
    print("=" * 132)
    headers = [
        "Config ID",
        "Configuration",
        "Mean Lat (ms)",
        "P50 Lat",
        "P95 Lat",
        "P99 Lat",
        "Nodes",
        "Reward",
        "Mastery Gain",
        "Frust",
        "Syc Risk %",
        "SLA Viol %",
        "Peak KB"
    ]
    col_fmt = "{:<10} {:<32} {:>12} {:>9} {:>9} {:>9} {:>7} {:>8} {:>12} {:>7} {:>10} {:>10} {:>9}"
    print(col_fmt.format(*headers))
    print("-" * 132)

    for cfg_id, r in results.items():
        print(col_fmt.format(
            r["config_id"],
            r["name"][:32],
            f"{r['latency_mean_ms']:.3f}",
            f"{r['latency_p50_ms']:.3f}",
            f"{r['latency_p95_ms']:.3f}",
            f"{r['latency_p99_ms']:.3f}",
            f"{r['nodes_mean']:.1f}",
            f"{r['reward_mean']:.2f}",
            f"+{r['mastery_gain_mean']:.3f}",
            f"{r['final_frustration_mean']:.2f}",
            f"{r['sycophancy_rate_pct']:.1f}%",
            f"{r['sla_violation_230ms_pct']:.1f}%",
            f"{r['peak_memory_kb']:.1f}"
        ))
    print("=" * 132)


def export_json(results: Dict[str, Any], filepath: str) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
    payload = {
        "metadata": {
            "title": "System 2 Lock-Free Asynchronous UA-MCTS Trajectory Planner Benchmark",
            "date": "2026-08-14",
            "total_scenarios_per_config": 100,
            "turns_per_episode": 6,
            "target_sla_ms": 230.0,
            "hard_ceiling_sla_ms": 400.0,
            "learner_archetypes": [p.name for p in STUDENT_PERSONAS],
            "action_space": ACTION_NAMES
        },
        "configurations": results
    }
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
        f.flush()
        os.fsync(f.fileno())

    file_size = os.path.getsize(filepath)
    print(f"\n[Export] Raw benchmark metrics successfully saved to: {filepath} ({file_size} bytes)")


# ============================================================================
# 8. MAIN ENTRYPOINT
# ============================================================================

def main():
    suite = MCTSBenchmarkSuite(episodes_per_persona=20, turns_per_episode=6)
    results = suite.run_benchmark()

    output_json_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "benchmark_results.json")
    export_json(results, output_json_path)

    try:
        print_ascii_table(results)
    except Exception as e:
        print(f"[Warning] Failed to print ASCII table due to console encoding: {e}")


if __name__ == "__main__":
    main()
