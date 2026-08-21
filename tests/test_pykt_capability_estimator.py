"""
tests/test_pykt_capability_estimator.py
======================================
Unit Tests for pyKT Capability Estimator & 7 Evidence Vector Aggregator (TASK-4.1 / D4.1).
"""

import pytest

from src.engines.pykt_capability_estimator import (
    CapabilityAssessmentResult,
    EvidenceVectorScores,
    PyktCapabilityEstimator,
)


class TestPyktCapabilityEstimator:
    @pytest.fixture
    def estimator(self) -> PyktCapabilityEstimator:
        return PyktCapabilityEstimator(competence_threshold=0.85)

    def test_high_evidence_scores_grant_demonstrated_competence(self, estimator: PyktCapabilityEstimator):
        scores = EvidenceVectorScores(
            v1_questioning=0.90,
            v2_application=0.92,
            v3_transfer=0.85,
            v4_explanation=0.88,
            v5_failure=0.80,
            v6_recovery=0.85,
            v7_retention=0.90,
        )

        res = estimator.evaluate_capability(
            learner_id="learner_001",
            skill_node_id="rmsnorm_scaling",
            vector_scores=scores,
            prior_probability=0.20,
        )

        assert isinstance(res, CapabilityAssessmentResult)
        assert res.composite_probability >= 0.85
        assert res.demonstrated_competence is True
        assert len(res.evidence_chain_hash) == 64

    def test_nascent_evidence_scores_below_competence_threshold(self, estimator: PyktCapabilityEstimator):
        scores = EvidenceVectorScores(
            v1_questioning=0.20,
            v2_application=0.25,
            v3_transfer=0.10,
            v4_explanation=0.15,
            v5_failure=0.05,
            v6_recovery=0.10,
            v7_retention=0.20,
        )

        res = estimator.evaluate_capability(
            learner_id="learner_002",
            skill_node_id="quantum_phase_estimation",
            vector_scores=scores,
            prior_probability=0.10,
        )

        assert res.composite_probability < 0.85
        assert res.demonstrated_competence is False
