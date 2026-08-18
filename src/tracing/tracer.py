"""
src/tracing/tracer.py
====================
pyKT Multidimensional Capability Tracing & Dialogue NTKT Perplexity Engine.
Tracks learner capability across 7 Evidence Vectors (v1..v7) and calculates Sycophantic Drift.
"""

from dataclasses import dataclass
from typing import List
import numpy as np


@dataclass
class EvidenceVectorState:
    """7 Evidence Vectors of Demonstrated Competence."""
    questioning_v1: float = 0.0
    application_v2: float = 0.0
    transfer_v3: float = 0.0
    explanation_v4: float = 0.0
    failure_v5: float = 0.0
    recovery_v6: float = 0.0
    time_decay_v7: float = 1.0


@dataclass
class CompetenceProbability:
    """Demonstrated Competence probability and vector breakdown."""
    skill_node_id: str
    p_demonstrated_competence: float
    evidence_vectors: EvidenceVectorState
    is_competence_demonstrated: bool = False


@dataclass
class SycophanticDriftResult:
    """NTKT perplexity evaluation and Sycophantic Drift Score."""
    sycophantic_drift_score: float  # SDS_t in [0, 1]
    turn_perplexity: float
    drift_detected: bool


class pyKTCapabilityEngine:
    """
    Multidimensional capability tracing engine over the 7 Evidence Vectors.
    Computes P(L_k) for Demonstrated Competence.
    """

    def __init__(self, competence_threshold: float = 0.85):
        self.competence_threshold = competence_threshold

    def evaluate_capability(
        self,
        skill_node_id: str,
        vectors: EvidenceVectorState,
    ) -> CompetenceProbability:
        # Weighted capability estimation across 7 vectors
        weights = np.array([0.10, 0.25, 0.20, 0.20, 0.05, 0.10, 0.10])
        scores = np.array([
            vectors.questioning_v1,
            vectors.application_v2,
            vectors.transfer_v3,
            vectors.explanation_v4,
            vectors.failure_v5,
            vectors.recovery_v6,
            vectors.time_decay_v7,
        ])
        p_comp = float(np.clip(np.dot(weights, scores), 0.0, 1.0))
        is_demonstrated = (
            p_comp >= self.competence_threshold
            and min(vectors.application_v2, vectors.explanation_v4, vectors.recovery_v6) >= 0.70
            and vectors.time_decay_v7 >= 0.50
        )
        return CompetenceProbability(
            skill_node_id=skill_node_id,
            p_demonstrated_competence=p_comp,
            evidence_vectors=vectors,
            is_competence_demonstrated=is_demonstrated,
        )


class NTKTSycophancyHead:
    """
    Out-of-band dialogue transcript perplexity head computing Sycophantic Drift Score.
    """

    def __init__(self, sds_threshold: float = 0.60):
        self.sds_threshold = sds_threshold

    def compute_sds(self, token_log_probs: List[float]) -> SycophanticDriftResult:
        if not token_log_probs:
            return SycophanticDriftResult(0.0, 1.0, False)
        
        # Calculate perplexity: exp(-mean(log_probs))
        mean_log_prob = float(np.mean(token_log_probs))
        perplexity = float(np.exp(-mean_log_prob))
        
        # Sigmoid scaling of perplexity drift to SDS in [0, 1]
        sds = float(1.0 / (1.0 + np.exp(-(perplexity - 2.0))))
        return SycophanticDriftResult(
            sycophantic_drift_score=sds,
            turn_perplexity=perplexity,
            drift_detected=sds >= self.sds_threshold,
        )
