"""
src/engines/pykt_capability_estimator.py
========================================
Multidimensional Capability Estimator & 7 Evidence Vector Evaluator (TASK-4.1 / D4.1).

Architectural Reference:
    - PRD.md Section 3: The 7 Evidence Vectors of Demonstrated Competence
    - TRD.md Section 2.1 & Section 4.1: pyKT Capability Tracking Engine
    - Roadmap.md Deliverable D4.1: pyKT Deep Knowledge Tracing & Evidence Aggregation

7 Evidence Vectors:
    v1: Questioning Depth (curiosity, inquiry density)
    v2: Application & Step Validity (rigorous step execution)
    v3: Transfer Distance (near/far domain projection)
    v4: Explanation Precision (Feynman accessibility, low jargon)
    v5: Failure Resilience & Cognitive Friction (struggle recovery)
    v6: Recovery Efficiency (hint consumption & rebound rate)
    v7: Temporal Retention Stability (Ebbinghaus half-life)

Terminal State Gate:
    Demonstrated Competence is granted when composite capability probability P(L_t) >= 0.85.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
import math
from typing import Any, Dict, List, Optional, Tuple


@dataclass
class EvidenceVectorScores:
    """
    Normalized scores [0.0, 1.0] across all 7 Evidence Vectors.
    """
    v1_questioning: float = 0.0
    v2_application: float = 0.0
    v3_transfer: float = 0.0
    v4_explanation: float = 0.0
    v5_failure: float = 0.0
    v6_recovery: float = 0.0
    v7_retention: float = 0.0

    def to_dict(self) -> Dict[str, float]:
        return {
            "v1_questioning": round(self.v1_questioning, 4),
            "v2_application": round(self.v2_application, 4),
            "v3_transfer": round(self.v3_transfer, 4),
            "v4_explanation": round(self.v4_explanation, 4),
            "v5_failure": round(self.v5_failure, 4),
            "v6_recovery": round(self.v6_recovery, 4),
            "v7_retention": round(self.v7_retention, 4),
        }


@dataclass
class CapabilityAssessmentResult:
    """
    Output of a pyKT capability assessment evaluation.
    """
    learner_id: str
    skill_node_id: str
    composite_probability: float           # P(L_t) in [0.0, 1.0]
    demonstrated_competence: bool          # P(L_t) >= 0.85
    vector_scores: EvidenceVectorScores
    assessment_timestamp_utc: str
    evidence_chain_hash: str


class PyktCapabilityEstimator:
    """
    Deep Knowledge Tracing & multi-vector evidence aggregator.
    Weights evidence vectors to determine whether the learner has achieved Demonstrated Competence.
    """

    # Normalized weights summing to 1.0
    DEFAULT_WEIGHTS: Dict[str, float] = {
        "v1_questioning": 0.15,
        "v2_application": 0.20,
        "v3_transfer": 0.15,
        "v4_explanation": 0.15,
        "v5_failure": 0.10,
        "v6_recovery": 0.10,
        "v7_retention": 0.15,
    }

    def __init__(
        self,
        competence_threshold: float = 0.85,
        weights: Optional[Dict[str, float]] = None,
    ):
        self.competence_threshold = competence_threshold
        self.weights = weights or self.DEFAULT_WEIGHTS

    def evaluate_capability(
        self,
        learner_id: str,
        skill_node_id: str,
        vector_scores: EvidenceVectorScores,
        prior_probability: float = 0.20,
    ) -> CapabilityAssessmentResult:
        """
        Calculates composite Demonstrated Competence probability P(L_t).
        """
        # Weighted evidence aggregation
        raw_weighted_sum = (
            self.weights["v1_questioning"] * vector_scores.v1_questioning +
            self.weights["v2_application"] * vector_scores.v2_application +
            self.weights["v3_transfer"] * vector_scores.v3_transfer +
            self.weights["v4_explanation"] * vector_scores.v4_explanation +
            self.weights["v5_failure"] * vector_scores.v5_failure +
            self.weights["v6_recovery"] * vector_scores.v6_recovery +
            self.weights["v7_retention"] * vector_scores.v7_retention
        )

        # Bayesian capability transition update
        # P(L_t | Evidence) = P(L_{t-1}) + (1 - P(L_{t-1})) * EvidenceFactor
        p_t = prior_probability + ((1.0 - prior_probability) * raw_weighted_sum)
        p_t_clamped = max(0.0, min(1.0, round(p_t, 4)))

        is_competent = p_t_clamped >= self.competence_threshold
        now_str = datetime.now(timezone.utc).isoformat()

        # Deterministic evidence chain hash
        import hashlib
        payload = f"{learner_id}:{skill_node_id}:{p_t_clamped}:{now_str}".encode("utf-8")
        chain_hash = hashlib.sha256(payload).hexdigest()

        return CapabilityAssessmentResult(
            learner_id=learner_id,
            skill_node_id=skill_node_id,
            composite_probability=p_t_clamped,
            demonstrated_competence=is_competent,
            vector_scores=vector_scores,
            assessment_timestamp_utc=now_str,
            evidence_chain_hash=chain_hash,
        )
