"""
tests/test_turing_novice_engine.py
==================================
Unit Tests for Lobotomized Turing Novice & PoTI Evaluator (TASK-3.3 / D3.3).
"""

import pytest

from src.engines.turing_novice_engine import (
    FeynmanEvaluationMetrics,
    FeynmanReflectionEvaluator,
    TuringNovicePersona,
)


class TestTuringNovicePersona:
    def test_persona_question_generation(self):
        persona = TuringNovicePersona(
            concept_id="layernorm",
            concept_name="LayerNorm",
            active_misconceptions=["BatchNorm across time"],
        )
        q = persona.generate_naive_question()
        assert "LayerNorm" in q
        assert "BatchNorm across time" in q


class TestFeynmanReflectionEvaluator:
    @pytest.fixture
    def evaluator(self) -> FeynmanReflectionEvaluator:
        return FeynmanReflectionEvaluator(competence_threshold=0.85)

    def test_high_fidelity_accessible_explanation_passes_poti(self, evaluator: FeynmanReflectionEvaluator):
        # Accessible, low-jargon, clear contrast explanation
        explanation = (
            "Layer normalization scales the numbers in each single sentence so they stay balanced. "
            "Unlike batch normalization, it does not depend on other sentences in the batch. "
            "This makes the model stable during training even when we process one sentence at a time."
        )

        metrics = evaluator.evaluate_session(
            session_id="feynman_sess_01",
            learner_id="learner_123",
            concept_id="layernorm",
            explanation_text=explanation,
            duration_seconds=54.2,
            key_concept_keywords=["normalization", "batch", "stable", "sentence"],
            novice_misconceptions=["batch normalization across sentences"],
        )

        assert isinstance(metrics, FeynmanEvaluationMetrics)
        assert metrics.simplicity_score >= 0.80
        assert metrics.concept_fidelity_score >= 0.80
        assert metrics.misconception_resolution_score >= 0.80
        assert metrics.poti_score >= 0.85
        assert metrics.demonstrated_competence is True
        assert len(metrics.detected_jargon_terms) == 0

    def test_jargon_heavy_explanation_penalized(self, evaluator: FeynmanReflectionEvaluator):
        # Excessively dense jargon explanation
        explanation = (
            "We construct a diffeomorphism over the orthonormal tangent space using gradient tensor "
            "asymptotic transformations and stochasticity bounds."
        )

        metrics = evaluator.evaluate_session(
            session_id="feynman_sess_02",
            learner_id="learner_456",
            concept_id="math_tensor",
            explanation_text=explanation,
            duration_seconds=42.0,
            key_concept_keywords=["orthonormal", "tensor"],
        )

        assert metrics.simplicity_score < 0.50
        assert len(metrics.detected_jargon_terms) >= 3
        assert metrics.demonstrated_competence is False
