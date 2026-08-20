"""
src/engines/turing_novice_engine.py
===================================
Lobotomized Turing Novice & Reverse-Teaching Feynman Mode Evaluator (TASK-3.3 / D3.3).

Architectural Reference:
    - PRD.md Feature 4: Timed-Feynman Reflection Mode & Proof of Teaching Insight (PoTI)
    - TRD.md Section 2.4 & Section 4.1: PoTI Evaluator & 60-Second Feynman Telemetry Gate
    - Roadmap.md Deliverable D3.3: Lobotomized Turing Novice Persona & PoTI Calculation

Components:
    1. `TuringNovicePersona`: Naive novice persona with synthetic knowledge gaps and targeted misconceptions.
    2. `FeynmanEvaluationMetrics`: Granular score breakdown (simplicity, concept fidelity, misconception resolution).
    3. `FeynmanReflectionEvaluator`: Computes composite Proof of Teaching Insight (PoTI):
           PoTI = 0.40 * Fidelity + 0.30 * Simplicity + 0.30 * MisconceptionResolution
       Threshold: PoTI >= 0.85 indicates Demonstrated Competence.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
import math
import re
from typing import Any, Dict, List, Optional, Set, Tuple


@dataclass
class TuringNovicePersona:
    """
    Lobotomized Turing Novice persona model representing an inquisitive beginner.
    """
    concept_id: str
    concept_name: str
    active_misconceptions: List[str] = field(default_factory=list)
    confusion_points: List[str] = field(default_factory=list)
    initial_understanding_score: float = 0.15

    def generate_naive_question(self) -> str:
        """Generates a naive clarifying question reflecting a fundamental knowledge gap."""
        if self.active_misconceptions:
            return f"Wait, so is {self.concept_name} just the exact same thing as {self.active_misconceptions[0]}?"
        return f"I don't understand why we need {self.concept_name}. What happens if we just remove it completely?"


@dataclass
class FeynmanEvaluationMetrics:
    """
    Granular scoring breakdown for a 60-Second Feynman reverse-teaching session.
    """
    session_id: str
    learner_id: str
    concept_id: str
    explanation_text: str
    duration_seconds: float
    simplicity_score: float                # Low jargon, high accessibility (0.0 to 1.0)
    concept_fidelity_score: float          # Core mathematical/factual accuracy (0.0 to 1.0)
    misconception_resolution_score: float  # Addressed novice confusion (0.0 to 1.0)
    poti_score: float                      # Composite PoTI score (0.0 to 1.0)
    demonstrated_competence: bool          # True if PoTI >= 0.85
    detected_jargon_terms: List[str] = field(default_factory=list)
    feedback_narrative: str = ""


class FeynmanReflectionEvaluator:
    """
    Evaluator computing Proof of Teaching Insight (PoTI) from reverse-teaching transcripts and telemetry.
    """

    DEFAULT_JARGON_BLACKLIST: Set[str] = {
        "isomorphism", "eigenvalue", "homomorphism", "backpropagation",
        "diffeomorphism", "orthonormal", "hyperplane", "stochasticity",
        "gradient", "asymptotic", "tensor", "covariant", "contravariant",
    }

    def __init__(
        self,
        competence_threshold: float = 0.85,
        jargon_blacklist: Optional[Set[str]] = None,
    ):
        self.competence_threshold = competence_threshold
        self.jargon_blacklist = jargon_blacklist or self.DEFAULT_JARGON_BLACKLIST

    def calculate_simplicity(self, text: str) -> Tuple[float, List[str]]:
        """
        Evaluates explanation simplicity based on average sentence length and jargon density.
        """
        words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
        if not words:
            return 0.0, []

        detected_jargon = [w for w in words if w in self.jargon_blacklist]
        jargon_ratio = len(detected_jargon) / max(1, len(words))

        # Sentences
        sentences = [s for s in re.split(r'[.!?]+', text) if s.strip()]
        avg_sentence_len = len(words) / max(1, len(sentences))

        # Sentence length penalty (ideal 8-16 words per sentence)
        len_score = max(0.0, 1.0 - max(0.0, avg_sentence_len - 15.0) / 25.0)
        # Jargon penalty
        jargon_score = max(0.0, 1.0 - (jargon_ratio * 10.0))

        simplicity = 0.6 * jargon_score + 0.4 * len_score
        return max(0.0, min(1.0, float(simplicity))), detected_jargon

    def calculate_concept_fidelity(
        self,
        explanation_text: str,
        key_concept_keywords: List[str],
    ) -> float:
        """
        Measures semantic fidelity to core principles without requiring excessive jargon.
        """
        if not key_concept_keywords:
            return 0.80

        text_lower = explanation_text.lower()
        matched = [kw for kw in key_concept_keywords if kw.lower() in text_lower]
        fidelity = len(matched) / len(key_concept_keywords)
        return max(0.0, min(1.0, float(fidelity)))

    def calculate_misconception_resolution(
        self,
        explanation_text: str,
        novice_misconceptions: List[str],
    ) -> float:
        """
        Evaluates whether the learner's explanation explicitly clarifies and dissolves novice confusion.
        """
        if not novice_misconceptions:
            return 0.90

        text_lower = explanation_text.lower()
        # Look for contrastive markers (e.g. "unlike", "different from", "not the same", "instead of")
        has_contrast = any(marker in text_lower for marker in ["unlike", "instead of", "different", "not just", "rather than"])
        addressed_count = 0

        for mis in novice_misconceptions:
            keywords = [w for w in mis.lower().split() if len(w) > 3]
            if any(kw in text_lower for kw in keywords):
                addressed_count += 1

        base_res = addressed_count / max(1, len(novice_misconceptions))
        if has_contrast and base_res > 0:
            base_res = min(1.0, base_res + 0.20)

        return max(0.0, min(1.0, float(base_res)))

    def evaluate_session(
        self,
        session_id: str,
        learner_id: str,
        concept_id: str,
        explanation_text: str,
        duration_seconds: float,
        key_concept_keywords: Optional[List[str]] = None,
        novice_misconceptions: Optional[List[str]] = None,
    ) -> FeynmanEvaluationMetrics:
        """
        Evaluates a complete 60-Second Feynman reverse-teaching session and returns PoTI metrics.
        """
        simplicity, jargon_terms = self.calculate_simplicity(explanation_text)
        fidelity = self.calculate_concept_fidelity(explanation_text, key_concept_keywords or [])
        resolution = self.calculate_misconception_resolution(explanation_text, novice_misconceptions or [])

        # Composite PoTI formulation
        poti = (0.40 * fidelity) + (0.30 * simplicity) + (0.30 * resolution)
        poti_clamped = max(0.0, min(1.0, round(poti, 4)))
        is_competent = poti_clamped >= self.competence_threshold

        narrative = (
            f"🎯 Demonstrated Competence Validated! PoTI={poti_clamped:.2f} >= {self.competence_threshold:.2f}."
            if is_competent else
            f"💡 PoTI={poti_clamped:.2f} below threshold ({self.competence_threshold:.2f}). Try simplifying jargon or contrasting with baseline concepts."
        )

        return FeynmanEvaluationMetrics(
            session_id=session_id,
            learner_id=learner_id,
            concept_id=concept_id,
            explanation_text=explanation_text,
            duration_seconds=duration_seconds,
            simplicity_score=round(simplicity, 4),
            concept_fidelity_score=round(fidelity, 4),
            misconception_resolution_score=round(resolution, 4),
            poti_score=poti_clamped,
            demonstrated_competence=is_competent,
            detected_jargon_terms=jargon_terms,
            feedback_narrative=narrative,
        )
