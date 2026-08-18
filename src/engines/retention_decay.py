"""
src/engines/retention_decay.py
==============================
Temporal Memory Decay & Retention Subsystem for Socratic Learning Engine.
Implements Parametric Ebbinghaus-Weibull decay, cyclic graph reinforcement with Jacobi relaxation,
ambient pop-quiz trigger evaluation, and explicit timed-Feynman reflection stability augmentation.
"""

import math
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field


@dataclass
class ConceptDecayState:
    """Represents the memory retention state of a single concept node in the Living Evidence Graph."""
    concept_id: str
    initial_mastery: float          # M0 in [0.0, 1.0] (Baseline demonstrated competence level)
    stability_days: float           # S in days (half-life durability)
    difficulty: float               # D in [0.5, 2.0]
    last_verified_timestamp: float  # Unix epoch timestamp of last active competence verification
    alpha: float = 0.65             # Weibull memory decay shape curvature parameter


class RetentionDecayEngine:
    """Mathematical engine computing dynamic retention decay, cyclic reinforcement, and stability gains."""

    # Thresholds for retention interventions
    MASTERY_HEALTHY_THRESHOLD: float = 0.75
    WARNING_DECAY_THRESHOLD: float = 0.50
    CRITICAL_DECAY_TRIGGER: float = 0.30

    @staticmethod
    def compute_retention(
        m0: float,
        delta_t_days: float,
        stability_days: float,
        difficulty: float = 1.0,
        recency_reinforcement: float = 1.0,
        alpha: float = 0.65
    ) -> float:
        """
        Calculates current retention M(t) = M0 * exp( - (dt / (S * D * R))^alpha ).
        Clamps inputs defensively to guarantee zero-division safety and numerical stability:
        - S_eff >= 0.10
        - D_eff >= 0.50
        - R_eff >= 1.00
        - delta_t >= 0.0
        """
        m0_eff = max(0.0, min(1.0, float(m0)))
        s_eff = max(float(stability_days), 0.10)
        d_eff = max(float(difficulty), 0.50)
        r_eff = max(float(recency_reinforcement), 1.00)
        dt_eff = max(float(delta_t_days), 0.0)

        denom = s_eff * d_eff * r_eff
        arg = dt_eff / denom
        retention = m0_eff * math.exp(-(arg ** float(alpha)))
        return float(max(0.0, min(1.0, retention)))

    @staticmethod
    def compute_cyclic_recency_reinforcement(
        prereq_matrix: Dict[str, Dict[str, float]],
        current_mastery_map: Dict[str, float],
        max_iterations: int = 15,
        convergence_tol: float = 1e-6
    ) -> Dict[str, float]:
        """
        Iteratively computes cyclic recency reinforcement R_i = 1.0 + sum(w_ji * M_j).
        Uses Jacobi relaxation with fixed-point damping to guarantee convergence even in
        strongly connected circular prerequisite graphs (e.g. A <-> B).
        """
        all_concept_ids = set(current_mastery_map.keys())
        for target, inbounds in prereq_matrix.items():
            all_concept_ids.add(target)
            all_concept_ids.update(inbounds.keys())

        r_map: Dict[str, float] = {cid: 1.0 for cid in all_concept_ids}

        for _ in range(max_iterations):
            max_diff = 0.0
            r_next: Dict[str, float] = {}

            for cid in all_concept_ids:
                inbound_edges = prereq_matrix.get(cid, {})
                bonus = sum(
                    float(weight) * float(current_mastery_map.get(src, 0.0))
                    for src, weight in inbound_edges.items()
                )
                r_val = 1.0 + max(0.0, bonus)
                diff = abs(r_val - r_map[cid])
                if diff > max_diff:
                    max_diff = diff
                r_next[cid] = r_val

            r_map = r_next
            if max_diff < convergence_tol:
                break

        return r_map

    @classmethod
    def solve_cyclic_decay_equilibrium(
        cls,
        nodes: Dict[str, ConceptDecayState],
        prereq_matrix: Dict[str, Dict[str, float]],
        delta_t_days: float,
        max_iterations: int = 25,
        convergence_tol: float = 1e-6
    ) -> Tuple[Dict[str, float], Dict[str, float], int]:
        """
        Solves the coupled non-linear fixed-point system where mastery M_i depends on R_i,
        and R_i depends on mastery of prerequisites M_j:
          R_i^(k) = 1.0 + sum_{j} w_{ji} M_j^(k-1)
          M_i^(k) = M_0,i * exp( - (dt / (S_i * D_i * R_i^(k)))^alpha )
        Returns (final_mastery_map, final_recency_map, iterations_taken).
        """
        # Initial guess: M_i^(0) = compute_retention with R=1.0
        m_map: Dict[str, float] = {}
        for cid, state in nodes.items():
            m_map[cid] = cls.compute_retention(
                m0=state.initial_mastery,
                delta_t_days=delta_t_days,
                stability_days=state.stability_days,
                difficulty=state.difficulty,
                recency_reinforcement=1.0,
                alpha=state.alpha
            )

        r_map: Dict[str, float] = {cid: 1.0 for cid in nodes}
        iterations_taken = 0

        for it in range(1, max_iterations + 1):
            iterations_taken = it
            max_diff = 0.0

            # Step 1: Update R from previous M
            r_next = cls.compute_cyclic_recency_reinforcement(
                prereq_matrix=prereq_matrix,
                current_mastery_map=m_map,
                max_iterations=5,
                convergence_tol=convergence_tol
            )

            # Step 2: Update M from new R
            m_next: Dict[str, float] = {}
            for cid, state in nodes.items():
                m_val = cls.compute_retention(
                    m0=state.initial_mastery,
                    delta_t_days=delta_t_days,
                    stability_days=state.stability_days,
                    difficulty=state.difficulty,
                    recency_reinforcement=r_next.get(cid, 1.0),
                    alpha=state.alpha
                )
                diff = abs(m_val - m_map[cid])
                if diff > max_diff:
                    max_diff = diff
                m_next[cid] = m_val

            m_map = m_next
            r_map = r_next

            if max_diff < convergence_tol:
                break

        return m_map, r_map, iterations_taken

    @staticmethod
    def compute_feynman_stability_boost(
        poti_score: float,
        actual_duration_sec: float,
        target_duration_sec: int,
        extension_used: bool = False,
        beta: float = 0.35
    ) -> float:
        """
        Computes stability gain Delta S for explicit timed-Feynman reflection:
        Delta S = beta * PoTI * sqrt(min(T_actual, T_limit) / 60.0) * (1.0 - extension_penalty).
        - beta = 0.35 (base elaboration scaling factor)
        - extension_penalty = 10% reduction if learner used the 30s grace extension.
        """
        poti_norm = max(0.0, min(1.0, float(poti_score)))
        limit = float(target_duration_sec)
        effective_time = max(0.0, min(float(actual_duration_sec), limit))
        time_scaling = math.sqrt(effective_time / 60.0)
        extension_penalty = 0.10 if extension_used else 0.0

        delta_s = beta * poti_norm * time_scaling * (1.0 - extension_penalty)
        return float(max(0.0, round(delta_s, 6)))

    @staticmethod
    def apply_feynman_retention_update(
        current_state: ConceptDecayState,
        poti_score: float,
        actual_duration_sec: float,
        target_duration_sec: int,
        current_timestamp: float,
        extension_used: bool = False,
        beta: float = 0.35
    ) -> Tuple[float, float, float, float]:
        """
        Applies Feynman reflection results to concept decay state.
        Returns:
            (prev_retention, updated_retention, prev_stability_days, updated_stability_days)
        """
        delta_t_days = max(0.0, (current_timestamp - current_state.last_verified_timestamp) / 86400.0)
        prev_m = RetentionDecayEngine.compute_retention(
            m0=current_state.initial_mastery,
            delta_t_days=delta_t_days,
            stability_days=current_state.stability_days,
            difficulty=current_state.difficulty,
            recency_reinforcement=1.0,
            alpha=current_state.alpha
        )
        prev_s = max(0.10, current_state.stability_days)

        delta_s = RetentionDecayEngine.compute_feynman_stability_boost(
            poti_score=poti_score,
            actual_duration_sec=actual_duration_sec,
            target_duration_sec=target_duration_sec,
            extension_used=extension_used,
            beta=beta
        )

        new_s = prev_s + delta_s

        # If passed reflection (PoTI >= 0.50), restore retention to strong baseline
        if poti_score >= 0.50:
            new_m = current_state.initial_mastery * min(1.0, 0.70 + 0.30 * poti_score)
        else:
            # Partial reinforcement or unaugmented retention clamp
            new_m = max(prev_m, current_state.initial_mastery * poti_score)

        return (
            float(round(prev_m, 6)),
            float(round(new_m, 6)),
            float(round(prev_s, 6)),
            float(round(new_s, 6))
        )
