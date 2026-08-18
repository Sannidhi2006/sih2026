"""
src/engines/poti_evaluator.py
=============================
Evaluator Node for Proof of Teaching Insight (PoTI) under the Feynman Protocol.
Computes multi-dimensional scores across Diagnostic Clarity (0.30), Conceptual Simplicity (0.25),
Analogy Grounding (0.25), and Causal Resolution (0.20).
"""

import re
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass, field


@dataclass
class PoTIEvaluationResult:
    """Detailed multi-criteria outcome from PoTI evaluation."""
    poti_score: float
    diagnostic_clarity: float
    conceptual_simplicity: float
    analogy_accuracy: float
    resolution: float
    strengths: List[str] = field(default_factory=list)
    conceptual_gaps: List[str] = field(default_factory=list)


class PoTIEvaluator:
    """Evaluates learner reverse-teaching explanations under the Feynman Protocol."""

    WEIGHT_CLARITY: float = 0.30
    WEIGHT_SIMPLICITY: float = 0.25
    WEIGHT_ANALOGY: float = 0.25
    WEIGHT_RESOLUTION: float = 0.20

    COMPETENCE_GATE_THRESHOLD: float = 0.85

    ANALOGY_MARKERS = [
        "like", "imagine", "analogous", "similar to", "as if", "think of",
        "metaphor", "resembles", "comparable to", "water flowing", "traffic",
        "post office", "factory", "highway", "recipe", "library"
    ]

    CAUSAL_CLARITY_MARKERS = [
        "because", "therefore", "causes", "results in", "consequently",
        "due to", "first", "then", "finally", "step", "since", "leads to"
    ]

    CIRCULAR_JARGON_MARKERS = [
        "obviously", "basically just", "simply does", "trivially",
        "magic", "stuff", "thingamajig", "quantum", "synergy"
    ]

    @classmethod
    def calculate_poti_score(
        cls,
        clarity: float,
        simplicity: float,
        analogy: float,
        resolution: float
    ) -> float:
        """
        Computes weighted normalized PoTI score in [0.0, 1.0]:
        PoTI = 0.30 * clarity + 0.25 * simplicity + 0.25 * analogy + 0.20 * resolution.
        """
        c = max(0.0, min(1.0, float(clarity)))
        s = max(0.0, min(1.0, float(simplicity)))
        a = max(0.0, min(1.0, float(analogy)))
        r = max(0.0, min(1.0, float(resolution)))

        score = (
            cls.WEIGHT_CLARITY * c +
            cls.WEIGHT_SIMPLICITY * s +
            cls.WEIGHT_ANALOGY * a +
            cls.WEIGHT_RESOLUTION * r
        )
        return float(round(score, 4))

    @classmethod
    def evaluate_explanation(
        cls,
        concept_id: str,
        concept_name: str,
        prompt_type: str,
        explanation_text: str,
        duration_sec: float
    ) -> PoTIEvaluationResult:
        """
        Evaluates student text using pedagogical rubric heuristics.
        (In production, this interfaces with vLLM / LLM Evaluator Node).
        """
        cleaned_text = explanation_text.strip()
        words = cleaned_text.split()
        word_count = len(words)
        lower_text = cleaned_text.lower()

        # 1. Diagnostic Clarity Evaluation (0.30 weight)
        causal_count = sum(1 for marker in cls.CAUSAL_CLARITY_MARKERS if marker in lower_text)
        base_clarity = min(1.0, max(0.20, word_count / 75.0))
        clarity_bonus = min(0.30, causal_count * 0.06)
        clarity = max(0.0, min(1.0, base_clarity * 0.70 + clarity_bonus))

        # 2. Conceptual Simplicity Evaluation (0.25 weight)
        jargon_penalty = sum(0.08 for marker in cls.CIRCULAR_JARGON_MARKERS if marker in lower_text)
        avg_word_length = (sum(len(w) for w in words) / max(1, word_count)) if word_count > 0 else 0
        length_penalty = 0.15 if avg_word_length > 8.5 else 0.0
        simplicity = max(0.15, min(1.0, 1.0 - jargon_penalty - length_penalty))

        # 3. Analogy Grounding Evaluation (0.25 weight)
        analogy_matches = sum(1 for marker in cls.ANALOGY_MARKERS if marker in lower_text)
        if prompt_type == "ANALOGY_FOCUS":
            analogy_score = 0.90 if analogy_matches >= 2 else (0.75 if analogy_matches == 1 else 0.35)
        elif prompt_type == "ELI10":
            analogy_score = 0.85 if analogy_matches >= 1 else 0.55
        else:
            analogy_score = 0.80 if analogy_matches >= 1 else 0.60
        analogy = max(0.0, min(1.0, analogy_score))

        # 4. Causal Resolution Evaluation (0.20 weight)
        sentences = [s for s in re.split(r'[.!?]+', cleaned_text) if s.strip()]
        sentence_count = len(sentences)
        resolution_base = min(1.0, max(0.25, (sentence_count / 4.0) * 0.5 + (word_count / 100.0) * 0.5))
        resolution = max(0.0, min(1.0, resolution_base))

        # Combined PoTI score
        poti = cls.calculate_poti_score(clarity, simplicity, analogy, resolution)

        # Generate strengths & gaps
        strengths: List[str] = []
        gaps: List[str] = []

        if analogy >= 0.70:
            strengths.append("Effective real-world grounding and intuitive analogy mapping.")
        if clarity >= 0.75:
            strengths.append("Clear step-by-step causal flow and structural coherence.")
        if simplicity >= 0.80:
            strengths.append("Clean articulation using plain language without circular jargon.")
        if resolution >= 0.75:
            strengths.append("Thorough coverage of underlying mechanism and core dependencies.")

        if word_count < 30:
            gaps.append("Explanation is brief; elaborate further on the underlying principles.")
        if analogy < 0.55:
            gaps.append("Ground the explanation with a concrete metaphor (e.g. factory, traffic, kitchen).")
        if clarity < 0.55:
            gaps.append("Use explicit causal connectors ('because', 'therefore') to clarify progression.")
        if simplicity < 0.50:
            gaps.append("Avoid opaque technical buzzwords; explain what each term actually does.")

        if not strengths:
            strengths.append("Active cognitive effort demonstrated in structured self-explanation.")

        return PoTIEvaluationResult(
            poti_score=poti,
            diagnostic_clarity=round(clarity, 4),
            conceptual_simplicity=round(simplicity, 4),
            analogy_accuracy=round(analogy, 4),
            resolution=round(resolution, 4),
            strengths=strengths,
            conceptual_gaps=gaps
        )
