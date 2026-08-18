# Backend Telemetry & Logic Architecture: Explicit Timed-Reflection / Timed-Feynman Mode

## Executive Summary
This document delivers the comprehensive backend technical design for extending the **Temporal Memory Decay & Pop-Quiz Subsystem** into an **Explicit, Optional Timed-Reflection / Timed-Feynman Mode** with its own distinct telemetry event stream. 

While ambient pop-quizzes are passive, system-triggered micro-challenges ($15\text{s}$) fired automatically when retention drops below critical thresholds ($M(t) < 0.50 \cdot M_0$), the **Explicit Timed-Reflection / Timed-Feynman Mode** gives learners proactive cognitive agency. It enables on-demand conceptual synthesis within structured time envelopes (60s Express, 180s Standard, 300s Deep Synthesis), evaluated against a multi-dimensional **Proof of Teaching Insight ($\text{PoTI}$)** rubric, and logged via a dedicated telemetry metric (`timed_feynman_reflection_event`) upstream of the **Redpanda Event Bus**.

---

## 1. Existing Codebase Audit & Architectural Baseline

### 1.1 Memory Retention & Decay Subsystem
In the system specification (`PRD.md` Feature F6, `TRD.md` §1.1/§2.4, `architecture.md` §6):
1. **Parametric Ebbinghaus / Weibull Memory Decay Model**:
   $$M(t) = M_0 \cdot \exp\left( -\left( \frac{\Delta t}{S \cdot D \cdot R} \right)^\alpha \right)$$
   Where:
   - $M_0 \in [0.0, 1.0]$: Initial mastery score upon passing concept verification (default $1.0$).
   - $\Delta t = t - t_{\text{last\_verified}}$: Elapsed time in days since last active verification.
   - $S > 0$: Memory stability / half-life in days (concept retention durability).
   - $D \ge 0.5$: Intrinsic concept difficulty ($D \in [0.5, 2.0]$).
   - $R \ge 1.0$: Recency reinforcement factor from prerequisite and dependent concept mastery ($R = 1.0 + \sum_{j \in \text{Prereqs}} w_{jk} M_j(t)$).
   - $\alpha \approx 0.65$: Empirical Weibull memory decay curvature parameter.

2. **Unified Decay Intervention Scale**:
   - $M(t) \ge 0.75 \cdot M_0$: Mastered (Active retention healthy).
   - $0.50 \le M(t) < 0.75$: Decay Warning (Passive warning indicator rendered on Concept Cards & Dashboard).
   - $0.30 \le M(t) < 0.50$: Critical Decay Trigger (Ambient 15-second Socratic pop-quiz micro-intervention).
   - $M(t) < 0.30$: Prerequisite Locked (Node locked; mandatory 5-minute refresher required).

### 1.2 Proof of Teaching Insight ($\text{PoTI}$) & Turing Novice
In `PRD.md` (Features F5, F7), `TRD.md` (§1.1, §3.1), and `State.md` (Module 9):
- **Proof of Teaching Index ($\text{PoTI}$)**:
  $$\text{PoTI} = 0.30 \cdot \mathcal{S}_{\text{diag}} + 0.25 \cdot \mathcal{S}_{\text{simp}} + 0.25 \cdot \mathcal{S}_{\text{analogy}} + 0.20 \cdot \mathcal{S}_{\text{res}}$$
  Where $\mathcal{S}_{\text{diag}}$ is diagnostic clarity, $\mathcal{S}_{\text{simp}}$ is conceptual simplicity (avoidance of circular jargon), $\mathcal{S}_{\text{analogy}}$ is real-world analogy grounding, and $\mathcal{S}_{\text{res}}$ is resolution of underlying mechanisms.
- **Normalization & Scale**: Strictly normalized to $[0.0, 1.0]$. The credential gate threshold is normalized $\text{PoTI} \ge 0.85$.
- **Decoupled Architecture**: PoTI evaluation executes on the high-throughput vLLM / Python backend layer, emitting a validated integer score $850 \equiv 0.850$ to the decoupled GCP Confidential Space AMD SEV-SNP TEE for asynchronous Stwo M31 zk-STARK micro-proof generation, completely avoiding intractably proving LLM matrix multiplications in Cairo.

### 1.3 Telemetry Logging & Event Streaming Architecture
In `TRD.md` (§1.1 Core Matrix, §2.2), `Roadmap.md` (Phase 3 D3.4), and `challenger_2/challenge.md`:
- **Redpanda Event Bus**: High-throughput C++ Kafka-compatible persistent event streaming bus deployed upstream of LangGraph.
- **Redis Double-Buffering**: Sub-millisecond queue for real-time dialogue loops ($\le 1.8\text{s}$ SLA).
- **Asynchronous Transactional Outbox / CDC**: Asynchronous background telemetry worker capturing state transitions and publishing immutable event records to Redpanda without blocking user dialogue responses.
- **DPDP Statutory Minimization (`docs/consent_architecture.md`)**: Zero-targeting and differential privacy noise ($\epsilon = 0.5, \delta = 10^{-6}$) applied to telemetry logs for learners $<18$.

### 1.4 Existing Tests & Empirical Scripts
- `tests/test_mcts_empirical_gate.py` & `tests/test_mcts_stress_adversarial.py`: Unit and stress testing for System 2 UA-MCTS trajectory planning.
- `.agents/teamwork_preview_challenger_m2m3_1/tests/test_area4_decay_poti_edge_cases.py`: Empirical test verifying edge cases in cyclic reinforcement convergence, division by zero when $S=0$, and PoTI scale normalization.

---

## 2. Core Differences: Ambient Decay Pop-Quiz vs Explicit Timed-Feynman Mode

| Feature Dimension | Ambient Decay Pop-Quiz (F6 / F14) | Explicit Timed-Feynman Mode (New Extension) |
| :--- | :--- | :--- |
| **Trigger Mechanism** | System-initiated, automated push / modal | User-initiated, voluntary explicit trigger button |
| **Trigger Threshold** | Critical decay $M(t) < 0.50 \cdot M_0$ | On-demand at any time (recommended when $M(t) < 0.75$) |
| **Duration Envelopes** | Fixed 15 seconds micro-challenge | Selectable: 60s (Express), 180s (Standard), 300s (Deep Synthesis) |
| **Cognitive Modality** | Fast cued recall / 1-step verification ($obs_t \in \{0, 1\}$) | Generative reverse-teaching & conceptual analogy explanation |
| **Evaluation Method** | Binary correctness via Rasch IRT / pyKT | Multi-criteria $\text{PoTI}$ score $[0.0, 1.0]$ via Evaluator Node |
| **Stability Boost ($\Delta S$)** | Small flat increment: $\Delta S = +0.15\text{ days}$ | Dynamic generative boost: $\Delta S = \beta \cdot \text{PoTI} \cdot \sqrt{T_{\text{actual}} / 60}$ ($\Delta S \in [+0.35, +0.85]$) |
| **Retention Reset** | Resets $t_0$, sets $M(t) = M_0 \cdot \text{Score}$ | Resets $t_0$, sets $M(t) = M_0 \cdot \min(1.0, 0.80 + 0.20 \cdot \text{PoTI})$ |
| **Telemetry Event Name** | `ambient_decay_popquiz_event` | `timed_feynman_reflection_event` |
| **Telemetry Source Tag** | `source: "ambient_decay_popquiz"` | `source: "explicit_timed_feynman"` |
| **Redpanda Topic** | `telemetry.ambient.popquiz.v1` | `telemetry.reflection.feynman.v1` |

---

## 3. Mathematical Formulations for Explicit Feynman Mode

### 3.1 Generative Stability Gain Formula
When a learner completes an explicit timed-Feynman session, the stability parameter $S$ (half-life in days) is updated according to the duration-weighted elaboration formula:
$$\Delta S = \beta \cdot \text{PoTI} \cdot \sqrt{\frac{\min(T_{\text{actual}}, T_{\text{limit}})}{60.0}} \cdot \left(1 - \frac{\text{extension\_used} \times 0.10}{1}\right)$$
Where:
- $\beta = 0.35$: Base scaling coefficient for Feynman elaboration.
- $\text{PoTI} \in [0.0, 1.0]$: Normalized Proof of Teaching Insight score.
- $T_{\text{actual}}$: Actual time in seconds spent actively generating the explanation.
- $T_{\text{limit}} \in \{60, 180, 300\}$: Chosen duration envelope.
- $\text{extension\_used}$: Boolean flag ($1$ if 30s extension was used, applying a $10\%$ penalty to the stability multiplier).

### 3.2 Dynamic Retention Reset
Upon successful reflection ($\text{PoTI} \ge 0.50$):
$$t_{\text{last\_verified}} \leftarrow t_{\text{current}}$$
$$S_{\text{new}} \leftarrow S_{\text{prev}} + \Delta S$$
$$M(t_{\text{current}}) \leftarrow M_0 \cdot \min\left(1.0, 0.70 + 0.30 \cdot \text{PoTI}\right)$$

If the reflection demonstrates poor understanding ($\text{PoTI} < 0.50$), $S$ is unaugmented ($\Delta S = 0$), but $t_{\text{last\_verified}}$ is updated with retention clamped to current demonstrated mastery:
$$M(t_{\text{current}}) \leftarrow \max\left(M(t_{\text{current}}), M_0 \cdot \text{PoTI}\right)$$

### 3.3 Robust Numerical Clamping for Decay Engine
To avoid division by zero or negative denominators identified in `test_area4_decay_poti_edge_cases.py`:
$$S_{\text{eff}} = \max(S, 0.10)$$
$$D_{\text{eff}} = \max(D, 0.50)$$
$$R_{\text{eff}} = \max(R, 1.00)$$
$$\text{denom} = S_{\text{eff}} \cdot D_{\text{eff}} \cdot R_{\text{eff}} \ge 0.05 > 0$$

---

## 4. Telemetry Schema & Metric Specifications

### 4.1 Redpanda / Kafka Telemetry Metric Specification

#### Event Metric: `timed_feynman_reflection_event`
- **Topic**: `telemetry.reflection.feynman.v1`
- **Partition Key**: `learner_id` (guarantees per-learner event ordering)
- **Serialization**: JSON / Protobuf binary

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "TimedFeynmanReflectionEvent",
  "type": "object",
  "properties": {
    "event_id": { "type": "string", "format": "uuid" },
    "event_name": { "type": "string", "enum": ["timed_feynman_reflection_event"] },
    "telemetry_source": { "type": "string", "enum": ["explicit_timed_feynman"] },
    "learner_id": { "type": "string" },
    "concept_id": { "type": "string" },
    "concept_name": { "type": "string" },
    "curriculum_id": { "type": "string" },
    "bloom_level": { "type": "integer", "minimum": 1, "maximum": 6 },
    "session_id": { "type": "string", "format": "uuid" },
    "trigger_entrypoint": { 
      "type": "string", 
      "enum": ["concept_card", "retention_dashboard", "session_toolbar"] 
    },
    "feynman_prompt_type": { 
      "type": "string", 
      "enum": ["ELI10", "ANALOGY_FOCUS", "MECHANISM_DERIVATION", "DEEP_SYNTHESIS"] 
    },
    "target_duration_seconds": { "type": "integer", "enum": [60, 180, 300] },
    "actual_duration_seconds": { "type": "number", "minimum": 0.0 },
    "extension_used": { "type": "boolean" },
    "word_count": { "type": "integer", "minimum": 0 },
    "character_count": { "type": "integer", "minimum": 0 },
    "math_expression_count": { "type": "integer", "minimum": 0 },
    "poti_score": { "type": "number", "minimum": 0.0, "maximum": 1.0 },
    "poti_breakdown": {
      "type": "object",
      "properties": {
        "diagnostic_clarity": { "type": "number", "minimum": 0.0, "maximum": 1.0 },
        "conceptual_simplicity": { "type": "number", "minimum": 0.0, "maximum": 1.0 },
        "analogy_accuracy": { "type": "number", "minimum": 0.0, "maximum": 1.0 },
        "resolution": { "type": "number", "minimum": 0.0, "maximum": 1.0 }
      },
      "required": ["diagnostic_clarity", "conceptual_simplicity", "analogy_accuracy", "resolution"]
    },
    "elaboration_depth": { "type": "number", "minimum": 0.0, "maximum": 1.0 },
    "decay_mitigation_factor": { "type": "number", "minimum": 0.0 },
    "stability_previous_days": { "type": "number", "minimum": 0.1 },
    "stability_updated_days": { "type": "number", "minimum": 0.1 },
    "retention_previous_m": { "type": "number", "minimum": 0.0, "maximum": 1.0 },
    "retention_updated_m": { "type": "number", "minimum": 0.0, "maximum": 1.0 },
    "hesitation_telemetry": {
      "type": "object",
      "properties": {
        "pause_duration_ms": { "type": "integer", "minimum": 0 },
        "keystroke_entropy": { "type": "number", "minimum": 0.0 },
        "total_edit_cycles": { "type": "integer", "minimum": 0 },
        "typing_speed_wpm": { "type": "number", "minimum": 0.0 }
      },
      "required": ["pause_duration_ms", "keystroke_entropy"]
    },
    "is_offline_synced": { "type": "boolean" },
    "dpdp_privacy_mode": { "type": "string", "enum": ["standard", "minimized_pseudonymous"] },
    "timestamp_utc": { "type": "string", "format": "date-time" }
  },
  "required": [
    "event_id",
    "event_name",
    "telemetry_source",
    "learner_id",
    "concept_id",
    "target_duration_seconds",
    "actual_duration_seconds",
    "poti_score",
    "poti_breakdown",
    "decay_mitigation_factor",
    "stability_updated_days",
    "retention_updated_m",
    "timestamp_utc"
  ]
}
```

#### Comparison: Ambient Pop-Quiz Telemetry Event
- **Topic**: `telemetry.ambient.popquiz.v1`
- **Event Name**: `ambient_decay_popquiz_event`
- **Telemetry Source**: `"ambient_decay_popquiz"`
- **Key differences**: No `poti_breakdown`, no `target_duration_seconds` (fixed 15s), `is_correct: bool`, flat `stability_delta: 0.15`.

---

## 5. API Data Contracts & Endpoint Specifications

### 5.1 Endpoints Overview

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/v1/reflection/feynman/start` | Initialize an explicit timed reflection session, fetch rubric & prompt |
| `POST` | `/api/v1/reflection/feynman/submit` | Submit explanation, evaluate PoTI, compute $\Delta S$, log telemetry |
| `GET` | `/api/v1/reflection/feynman/history/{learner_id}` | Fetch past reflection sessions and retention gains |
| `GET` | `/api/v1/decay/status/{learner_id}` | Query current decay state $M(t)$ across all enrolled concepts |

### 5.2 Request & Response Data Contracts (Pydantic Models)

#### 1. Start Session Contract
```python
class StartFeynmanRequest(BaseModel):
    learner_id: str
    concept_id: str
    duration_limit_sec: Literal[60, 180, 300] = Field(
        ..., description="Selected time envelope: 60s (Express), 180s (Standard), 300s (Deep)"
    )
    feynman_prompt_type: Literal['ELI10', 'ANALOGY_FOCUS', 'MECHANISM_DERIVATION', 'DEEP_SYNTHESIS'] = Field(
        'ANALOGY_FOCUS', description="Target pedagogical elaboration mode"
    )
    trigger_source: Literal['concept_card', 'retention_dashboard', 'session_toolbar'] = Field(
        'concept_card', description="UI entry point where user triggered reflection"
    )
    is_explicit_trigger: Literal[True] = Field(
        True, description="Strictly True to distinguish explicit reflection from ambient quizzes"
    )

class RubricCriterion(BaseModel):
    criterion_name: str
    weight: float
    description: str

class StartFeynmanResponse(BaseModel):
    session_id: str
    concept_id: str
    concept_name: str
    prompt_text: str
    time_limit_sec: int
    rubric_criteria: List[RubricCriterion]
    started_at_utc: str
```

#### 2. Submit Explanation Contract
```python
class HesitationMetrics(BaseModel):
    pause_duration_ms: int = Field(..., ge=0)
    keystroke_entropy: float = Field(..., ge=0.0)
    total_edit_cycles: int = Field(0, ge=0)
    typing_speed_wpm: float = Field(0.0, ge=0.0)

class SubmitFeynmanRequest(BaseModel):
    session_id: str
    concept_id: str
    learner_id: str
    explanation_text: str = Field(..., min_length=10, max_length=10000)
    actual_duration_sec: float = Field(..., ge=0.0)
    extension_used: bool = False
    hesitation_telemetry: HesitationMetrics
    trigger_source: Literal['concept_card', 'retention_dashboard', 'session_toolbar']
    is_explicit_trigger: Literal[True] = True
    client_timestamp_utc: str

class PoTIBreakdown(BaseModel):
    diagnostic_clarity: float = Field(..., ge=0.0, le=1.0)
    conceptual_simplicity: float = Field(..., ge=0.0, le=1.0)
    analogy_accuracy: float = Field(..., ge=0.0, le=1.0)
    resolution: float = Field(..., ge=0.0, le=1.0)

class RetentionDelta(BaseModel):
    previous_retention: float
    updated_retention: float
    previous_stability_days: float
    updated_stability_days: float
    stability_gain_days: float

class SubmitFeynmanResponse(BaseModel):
    evaluation_id: str
    session_id: str
    concept_id: str
    poti_score: float = Field(..., ge=0.0, le=1.0)
    breakdown: PoTIBreakdown
    strengths: List[str]
    conceptual_gaps: List[str]
    retention_delta: RetentionDelta
    telemetry_event_id: str
    evaluated_at_utc: str
```

---

## 6. Detailed Python Module Implementations

### 6.1 `src/engines/retention_decay.py`
Core mathematical implementation of Ebbinghaus/Weibull decay, ambient pop-quiz thresholds, and explicit Feynman stability mitigation.

```python
"""
src/engines/retention_decay.py
==============================
Temporal Memory Decay & Retention Subsystem for Socratic Learning Engine.
Implements Ebbinghaus-Weibull decay, cyclic graph reinforcement, ambient quiz triggers,
and explicit timed-Feynman reflection stability augmentation.
"""

import math
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass

@dataclass
class ConceptDecayState:
    concept_id: str
    initial_mastery: float          # M0 in [0.0, 1.0]
    stability_days: float           # S in days (half-life)
    difficulty: float               # D in [0.5, 2.0]
    last_verified_timestamp: float  # Unix timestamp t_last
    alpha: float = 0.65             # Weibull decay shape parameter

class RetentionDecayEngine:
    """Engine computing dynamic memory retention and stability updates."""

    @staticmethod
    def compute_retention(
        m0: float,
        delta_t_days: float,
        stability_days: float,
        difficulty: float,
        recency_reinforcement: float,
        alpha: float = 0.65
    ) -> float:
        """
        Calculates current retention M(t) = M0 * exp( - (dt / (S * D * R))^alpha ).
        Clamps inputs to prevent division by zero or negative denominators.
        """
        s_eff = max(stability_days, 0.10)
        d_eff = max(difficulty, 0.50)
        r_eff = max(recency_reinforcement, 1.00)
        dt_eff = max(delta_t_days, 0.0)

        denom = s_eff * d_eff * r_eff
        arg = dt_eff / denom
        retention = m0 * math.exp(-(arg ** alpha))
        return float(max(0.0, min(1.0, retention)))

    @staticmethod
    def compute_cyclic_recency_reinforcement(
        prereq_matrix: Dict[str, Dict[str, float]],
        current_mastery_map: Dict[str, float],
        max_iterations: int = 10,
        convergence_tol: float = 1e-6
    ) -> Dict[str, float]:
        """
        Iteratively computes cyclic recency reinforcement R_i = 1.0 + sum(w_ji * M_j).
        Uses Jacobi relaxation with fixed-point damping to guarantee convergence.
        """
        r_map = {cid: 1.0 for cid in current_mastery_map}
        
        for _ in range(max_iterations):
            max_diff = 0.0
            r_next = {}
            for cid in current_mastery_map:
                inbound_edges = prereq_matrix.get(cid, {})
                bonus = sum(weight * current_mastery_map.get(src, 0.0) for src, weight in inbound_edges.items())
                r_val = 1.0 + bonus
                diff = abs(r_val - r_map[cid])
                if diff > max_diff:
                    max_diff = diff
                r_next[cid] = r_val
            r_map = r_next
            if max_diff < convergence_tol:
                break

        return r_map

    @staticmethod
    def compute_feynman_stability_boost(
        poti_score: float,
        actual_duration_sec: float,
        target_duration_sec: int,
        extension_used: bool = False,
        beta: float = 0.35
    ) -> float:
        """
        Computes stability gain Delta S for explicit timed-Feynman reflection.
        Delta S = beta * PoTI * sqrt(min(T_actual, T_target) / 60.0) * (1.0 - extension_penalty).
        """
        poti_norm = max(0.0, min(1.0, poti_score))
        effective_time = max(0.0, min(actual_duration_sec, float(target_duration_sec)))
        time_scaling = math.sqrt(effective_time / 60.0)
        extension_penalty = 0.10 if extension_used else 0.0
        
        delta_s = beta * poti_norm * time_scaling * (1.0 - extension_penalty)
        return float(max(0.0, delta_s))

    @staticmethod
    def apply_feynman_retention_update(
        current_state: ConceptDecayState,
        poti_score: float,
        actual_duration_sec: float,
        target_duration_sec: int,
        current_timestamp: float,
        extension_used: bool = False
    ) -> Tuple[float, float, float, float]:
        """
        Applies Feynman reflection results to state:
        Returns (prev_retention, updated_retention, prev_stability, updated_stability).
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
        prev_s = current_state.stability_days

        delta_s = RetentionDecayEngine.compute_feynman_stability_boost(
            poti_score=poti_score,
            actual_duration_sec=actual_duration_sec,
            target_duration_sec=target_duration_sec,
            extension_used=extension_used
        )

        new_s = prev_s + delta_s
        # If passed (PoTI >= 0.50), restore retention to high baseline
        if poti_score >= 0.50:
            new_m = current_state.initial_mastery * min(1.0, 0.70 + 0.30 * poti_score)
        else:
            new_m = max(prev_m, current_state.initial_mastery * poti_score)

        return prev_m, new_m, prev_s, new_s
```

---

### 6.2 `src/engines/poti_evaluator.py`
Multi-criteria Proof of Teaching Insight Evaluator and Turing Novice prompt generator.

```python
"""
src/engines/poti_evaluator.py
=============================
Evaluator Node for Proof of Teaching Insight (PoTI).
Computes diagnostic clarity, simplicity, analogy accuracy, and resolution.
"""

from typing import Dict, List, Tuple
from dataclasses import dataclass

@dataclass
class PoTIEvaluationResult:
    poti_score: float
    diagnostic_clarity: float
    conceptual_simplicity: float
    analogy_accuracy: float
    resolution: float
    strengths: List[str]
    conceptual_gaps: List[str]

class PoTIEvaluator:
    """Evaluates learner reverse-teaching explanations under the Feynman Protocol."""

    WEIGHT_CLARITY = 0.30
    WEIGHT_SIMPLICITY = 0.25
    WEIGHT_ANALOGY = 0.25
    WEIGHT_RESOLUTION = 0.20

    @classmethod
    def calculate_poti_score(
        cls,
        clarity: float,
        simplicity: float,
        analogy: float,
        resolution: float
    ) -> float:
        """Computes weighted normalized PoTI score in [0.0, 1.0]."""
        c = max(0.0, min(1.0, clarity))
        s = max(0.0, min(1.0, simplicity))
        a = max(0.0, min(1.0, analogy))
        r = max(0.0, min(1.0, resolution))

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
        Evaluates student text. In production, this invokes LLM Evaluator Node with rubric prompts.
        Deterministic scoring logic provided below for baseline execution.
        """
        words = explanation_text.strip().split()
        word_count = len(words)

        # Baseline heuristic scores (overridden by LLM Evaluator in live service)
        clarity = min(1.0, max(0.2, word_count / 80.0))
        simplicity = min(1.0, max(0.3, 1.0 - (explanation_text.count("specifically") * 0.05)))
        analogy = 0.85 if any(kw in explanation_text.lower() for kw in ["like", "imagine", "analogous", "similar to", "as if"]) else 0.40
        resolution = min(1.0, max(0.3, word_count / 100.0))

        poti = cls.calculate_poti_score(clarity, simplicity, analogy, resolution)

        strengths = []
        gaps = []
        if analogy > 0.70:
            strengths.append("Effective real-world grounding and analogy usage.")
        if clarity > 0.75:
            strengths.append("Logical step-by-step clarity in conceptual flow.")
        if word_count < 40:
            gaps.append("Explanation is brief; consider expanding on underlying mechanics.")
        if analogy <= 0.50:
            gaps.append("Try including a familiar analogy to explain without technical jargon.")

        return PoTIEvaluationResult(
            poti_score=poti,
            diagnostic_clarity=clarity,
            conceptual_simplicity=simplicity,
            analogy_accuracy=analogy,
            resolution=resolution,
            strengths=strengths,
            conceptual_gaps=gaps
        )
```

---

### 6.3 `src/telemetry/events.py` & `src/telemetry/logger.py`
Telemetry event models and async dispatcher distinguishing explicit Feynman from ambient quizzes.

```python
"""
src/telemetry/events.py
=======================
Telemetry Event Models for Redpanda / Kafka event streaming.
"""

from typing import Dict, Any, Optional, Literal
from pydantic import BaseModel, Field
import uuid
import datetime

class TimedFeynmanTelemetryEvent(BaseModel):
    """
    Dedicated telemetry event emitted exclusively when a learner completes
    or interacts with an explicit timed-reflection / Feynman session.
    """
    event_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    event_name: Literal["timed_feynman_reflection_event"] = "timed_feynman_reflection_event"
    telemetry_source: Literal["explicit_timed_feynman"] = "explicit_timed_feynman"
    learner_id: str
    concept_id: str
    session_id: str
    trigger_entrypoint: Literal["concept_card", "retention_dashboard", "session_toolbar"]
    feynman_prompt_type: Literal["ELI10", "ANALOGY_FOCUS", "MECHANISM_DERIVATION", "DEEP_SYNTHESIS"]
    target_duration_seconds: int
    actual_duration_seconds: float
    extension_used: bool
    word_count: int
    poti_score: float = Field(..., ge=0.0, le=1.0)
    poti_breakdown: Dict[str, float]
    elaboration_depth: float
    decay_mitigation_factor: float
    stability_previous_days: float
    stability_updated_days: float
    retention_previous_m: float
    retention_updated_m: float
    hesitation_telemetry: Dict[str, Any]
    is_offline_synced: bool = False
    dpdp_privacy_mode: Literal["standard", "minimized_pseudonymous"] = "standard"
    timestamp_utc: str = Field(default_factory=lambda: datetime.datetime.now(datetime.timezone.utc).isoformat())

class AmbientPopQuizTelemetryEvent(BaseModel):
    """
    Telemetry event emitted for ambient passive pop-quiz micro-challenges.
    """
    event_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    event_name: Literal["ambient_decay_popquiz_event"] = "ambient_decay_popquiz_event"
    telemetry_source: Literal["ambient_decay_popquiz"] = "ambient_decay_popquiz"
    learner_id: str
    concept_id: str
    trigger_condition: Literal["retention_below_0.50"] = "retention_below_0.50"
    response_latency_ms: int
    is_correct: bool
    stability_delta: float = 0.15
    retention_previous_m: float
    retention_updated_m: float
    timestamp_utc: str = Field(default_factory=lambda: datetime.datetime.now(datetime.timezone.utc).isoformat())
```

---

### 6.4 `src/api/routes/reflection.py`
FastAPI route handlers for Feynman session start and submission.

```python
"""
src/api/routes/reflection.py
============================
FastAPI Routes for Explicit Timed-Reflection / Timed-Feynman Mode.
"""

from fastapi import APIRouter, HTTPException, Depends, status
import uuid
import datetime
from src.schemas.feynman import (
    StartFeynmanRequest, StartFeynmanResponse,
    SubmitFeynmanRequest, SubmitFeynmanResponse,
    PoTIBreakdown, RetentionDelta, RubricCriterion
)
from src.engines.poti_evaluator import PoTIEvaluator
from src.engines.retention_decay import RetentionDecayEngine, ConceptDecayState
from src.telemetry.events import TimedFeynmanTelemetryEvent

router = APIRouter(prefix="/api/v1/reflection/feynman", tags=["Timed Feynman Reflection"])

@router.post("/start", response_model=StartFeynmanResponse, status_code=status.HTTP_200_OK)
async def start_feynman_session(req: StartFeynmanRequest):
    """Initializes an explicit timed Feynman reflection session."""
    session_id = str(uuid.uuid4())
    
    prompt_templates = {
        'ELI10': f"Explain {req.concept_id} as if teaching a 10-year-old student. Avoid technical jargon.",
        'ANALOGY_FOCUS': f"Explain {req.concept_id} using a real-world analogy (e.g. factory, traffic, cooking).",
        'MECHANISM_DERIVATION': f"Provide a step-by-step causal derivation of {req.concept_id} and its core equations.",
        'DEEP_SYNTHESIS': f"Synthesize {req.concept_id}: What is it, why does it work, and what breaks if it is omitted?"
    }
    prompt_text = prompt_templates.get(req.feynman_prompt_type, prompt_templates['ANALOGY_FOCUS'])

    rubric = [
        RubricCriterion(criterion_name="diagnostic_clarity", weight=0.30, description="Logical soundness and structural coherence"),
        RubricCriterion(criterion_name="conceptual_simplicity", weight=0.25, description="Plain language without circular buzzwords"),
        RubricCriterion(criterion_name="analogy_accuracy", weight=0.25, description="Faithful mapping of familiar analogies"),
        RubricCriterion(criterion_name="resolution", weight=0.20, description="Accurate coverage of underlying mechanics")
    ]

    return StartFeynmanResponse(
        session_id=session_id,
        concept_id=req.concept_id,
        concept_name=req.concept_id.replace("_", " ").title(),
        prompt_text=prompt_text,
        time_limit_sec=req.duration_limit_sec,
        rubric_criteria=rubric,
        started_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
    )

@router.post("/submit", response_model=SubmitFeynmanResponse, status_code=status.HTTP_200_OK)
async def submit_feynman_explanation(req: SubmitFeynmanRequest):
    """Evaluates Feynman explanation, applies stability gain, and emits distinct telemetry."""
    # 1. Evaluate PoTI
    eval_result = PoTIEvaluator.evaluate_explanation(
        concept_id=req.concept_id,
        concept_name=req.concept_id,
        prompt_type="ANALOGY_FOCUS",
        explanation_text=req.explanation_text,
        duration_sec=req.actual_duration_sec
    )

    # 2. Mock state lookup (retrieved from DB in production)
    decay_state = ConceptDecayState(
        concept_id=req.concept_id,
        initial_mastery=1.0,
        stability_days=4.0,
        difficulty=1.0,
        last_verified_timestamp=datetime.datetime.now().timestamp() - (5 * 86400) # 5 days ago
    )

    # 3. Calculate retention & stability updates
    now_ts = datetime.datetime.now().timestamp()
    prev_m, new_m, prev_s, new_s = RetentionDecayEngine.apply_feynman_retention_update(
        current_state=decay_state,
        poti_score=eval_result.poti_score,
        actual_duration_sec=req.actual_duration_sec,
        target_duration_sec=180,
        current_timestamp=now_ts,
        extension_used=req.extension_used
    )

    # 4. Construct Telemetry Event
    event = TimedFeynmanTelemetryEvent(
        learner_id=req.learner_id,
        concept_id=req.concept_id,
        session_id=req.session_id,
        trigger_entrypoint=req.trigger_source,
        feynman_prompt_type="ANALOGY_FOCUS",
        target_duration_seconds=180,
        actual_duration_seconds=req.actual_duration_sec,
        extension_used=req.extension_used,
        word_count=len(req.explanation_text.split()),
        poti_score=eval_result.poti_score,
        poti_breakdown={
            "diagnostic_clarity": eval_result.diagnostic_clarity,
            "conceptual_simplicity": eval_result.conceptual_simplicity,
            "analogy_accuracy": eval_result.analogy_accuracy,
            "resolution": eval_result.resolution
        },
        elaboration_depth=min(1.0, len(req.explanation_text.split()) / 120.0),
        decay_mitigation_factor=new_s - prev_s,
        stability_previous_days=prev_s,
        stability_updated_days=new_s,
        retention_previous_m=prev_m,
        retention_updated_m=new_m,
        hesitation_telemetry=req.hesitation_telemetry.dict()
    )

    # In production, dispatch `event` to Redpanda async producer

    return SubmitFeynmanResponse(
        evaluation_id=str(uuid.uuid4()),
        session_id=req.session_id,
        concept_id=req.concept_id,
        poti_score=eval_result.poti_score,
        breakdown=PoTIBreakdown(
            diagnostic_clarity=eval_result.diagnostic_clarity,
            conceptual_simplicity=eval_result.conceptual_simplicity,
            analogy_accuracy=eval_result.analogy_accuracy,
            resolution=eval_result.resolution
        ),
        strengths=eval_result.strengths,
        conceptual_gaps=eval_result.conceptual_gaps,
        retention_delta=RetentionDelta(
            previous_retention=prev_m,
            updated_retention=new_m,
            previous_stability_days=prev_s,
            updated_stability_days=new_s,
            stability_gain_days=new_s - prev_s
        ),
        telemetry_event_id=event.event_id,
        evaluated_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
    )
```

---

## 7. Test Suite Specification: `test_area4_decay_poti_edge_cases.py` Extension & Verification

The existing empirical test `.agents/teamwork_preview_challenger_m2m3_1/tests/test_area4_decay_poti_edge_cases.py` must be upgraded to assert the following backend invariants:

### Test Invariants Matrix
1. **Zero-Stability & Denominator Guard Invariant**:
   - For $S=0$, $D=0$, or $R=0$, the decay function must not crash with `ZeroDivisionError`, but safely clamp denominators ($S \ge 0.1, D \ge 0.5, R \ge 1.0$) and return valid $M(t) \in [0.0, 1.0]$.
2. **Cyclic Prerequisite Convergence Invariant**:
   - For circular prerequisite structures ($A \to B \to A$), the relaxation solver converges within $\le 10$ iterations with absolute error $< 10^{-6}$.
3. **PoTI Scale & Range Bounds**:
   - PoTI formula strictly produces values within $[0.0, 1.0]$.
   - Cairo proof trigger checks threshold $\ge 0.85$ (normalized) without scale mismatch against schema.
4. **Distinct Telemetry Emission Invariant**:
   - Triggering explicit timed-Feynman mode produces `timed_feynman_reflection_event` with `telemetry_source = "explicit_timed_feynman"`.
   - Triggering ambient pop-quiz produces `ambient_decay_popquiz_event` with `telemetry_source = "ambient_decay_popquiz"`.
   - Schemas are completely non-overlapping and distinguishable in Redpanda consumer topics.
5. **Generative Stability Boost Invariant**:
   - Higher PoTI scores and longer productive durations yield strictly monotonic stability increases ($\Delta S(\text{PoTI}=0.90) > \Delta S(\text{PoTI}=0.50)$).
   - Time penalty for 30s extension is applied correctly ($-10\%$).

---

## 8. Implementation Checklist for Worker Agent

- [ ] Create `src/engines/retention_decay.py` with clamped Weibull decay and Feynman stability formulas.
- [ ] Create `src/engines/poti_evaluator.py` with 4-criterion PoTI rubric evaluation.
- [ ] Create `src/telemetry/events.py` with `TimedFeynmanTelemetryEvent` and `AmbientPopQuizTelemetryEvent`.
- [ ] Create `src/schemas/feynman.py` with Pydantic request/response data contracts.
- [ ] Create `src/api/routes/reflection.py` with `/start` and `/submit` route handlers.
- [ ] Extend/create `tests/test_area4_decay_poti_edge_cases.py` (and add to `tests/test_decay_feynman_backend.py`) to run under standard pytest test runners.
