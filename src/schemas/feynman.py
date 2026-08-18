"""
src/schemas/feynman.py
======================
Pydantic data contracts for Timed-Reflection / Timed-Feynman Mode,
including start/submit API requests/responses, Proof of Teaching Insight (PoTI)
rubric schemas, and Kafka/Redpanda telemetry event specifications.
"""

from typing import Dict, List, Any, Optional, Literal
from pydantic import BaseModel, Field, field_validator, model_validator
import uuid
import datetime


class RubricCriterion(BaseModel):
    """Pedagogical evaluation criterion for Feynman reverse-teaching."""
    criterion_name: str = Field(..., description="Name of the rubric dimension")
    weight: float = Field(..., ge=0.0, le=1.0, description="Relative weighting in final PoTI score")
    description: str = Field(..., description="Guidance criteria for evaluation")


class StartFeynmanRequest(BaseModel):
    """Request payload to initiate an explicit timed-Feynman session."""
    learner_id: str = Field(..., min_length=1, description="Unique identifier for learner")
    concept_id: str = Field(..., min_length=1, description="Unique identifier for concept")
    duration_limit_sec: Literal[60, 180, 300] = Field(
        ..., description="Selected time envelope: 60s (Express), 180s (Standard), 300s (Deep Synthesis)"
    )
    feynman_prompt_type: Literal['ELI10', 'ANALOGY_FOCUS', 'MECHANISM_DERIVATION', 'DEEP_SYNTHESIS'] = Field(
        'ANALOGY_FOCUS', description="Target pedagogical elaboration mode"
    )
    trigger_source: Literal['concept_card', 'retention_dashboard', 'session_toolbar'] = Field(
        'concept_card', description="UI entry point where user triggered reflection"
    )
    is_explicit_trigger: Literal[True] = Field(
        True, description="Strictly True to distinguish explicit voluntary reflection from ambient quizzes"
    )


class StartFeynmanResponse(BaseModel):
    """Response payload returned upon starting an explicit timed reflection session."""
    session_id: str = Field(..., description="UUID for reflection session")
    concept_id: str = Field(..., description="Concept identifier")
    concept_name: str = Field(..., description="Human-readable concept name")
    prompt_text: str = Field(..., description="Synthesized prompt presented to learner")
    time_limit_sec: int = Field(..., description="Enforced countdown limit in seconds")
    rubric_criteria: List[RubricCriterion] = Field(..., description="Rubric criteria active for this session")
    started_at_utc: str = Field(..., description="ISO 8601 UTC timestamp of session start")


class HesitationMetrics(BaseModel):
    """Fine-grained behavioral typing & hesitation telemetry captured by frontend client."""
    pause_duration_ms: int = Field(0, ge=0, description="Total duration of mid-explanation pauses > 1500ms")
    keystroke_entropy: float = Field(0.0, ge=0.0, description="Shannon entropy of inter-keystroke intervals")
    total_edit_cycles: int = Field(0, ge=0, description="Count of cursor backtracks or delete operations")
    typing_speed_wpm: float = Field(0.0, ge=0.0, description="Calculated words per minute typing velocity")


class SubmitFeynmanRequest(BaseModel):
    """Submission payload containing the learner's reverse-teaching explanation."""
    session_id: str = Field(..., description="Active session UUID")
    concept_id: str = Field(..., description="Concept identifier")
    learner_id: str = Field(..., description="Unique learner identifier")
    explanation_text: str = Field(..., min_length=10, max_length=10000, description="Learner's written explanation")
    actual_duration_sec: float = Field(..., ge=0.0, description="Actual active duration in seconds")
    extension_used: bool = Field(False, description="Whether 30-second extension grace period was activated")
    hesitation_telemetry: HesitationMetrics = Field(
        default_factory=HesitationMetrics, description="Behavioral hesitation telemetry"
    )
    trigger_source: Literal['concept_card', 'retention_dashboard', 'session_toolbar'] = Field(
        'concept_card', description="Entry point source"
    )
    is_explicit_trigger: Literal[True] = Field(
        True, description="Enforces explicit user-initiated trigger flag"
    )
    client_timestamp_utc: str = Field(
        default_factory=lambda: datetime.datetime.now(datetime.timezone.utc).isoformat(),
        description="Client-side ISO 8601 submission timestamp"
    )


class PoTIBreakdown(BaseModel):
    """Normalized Proof-of-Teaching-Insight multi-criteria scores."""
    diagnostic_clarity: float = Field(..., ge=0.0, le=1.0, description="Logical progression and clarity")
    conceptual_simplicity: float = Field(..., ge=0.0, le=1.0, description="Plain-language avoidance of jargon")
    analogy_accuracy: float = Field(..., ge=0.0, le=1.0, description="Grounded real-world analogy mapping")
    resolution: float = Field(..., ge=0.0, le=1.0, description="Depth of underlying causal mechanism coverage")


class RetentionDelta(BaseModel):
    """State transition delta representing retention and stability updates."""
    previous_retention: float = Field(..., ge=0.0, le=1.0, description="Retention M(t) prior to reflection")
    updated_retention: float = Field(..., ge=0.0, le=1.0, description="Updated retention M(t) post-reflection")
    previous_stability_days: float = Field(..., ge=0.0, description="Stability S (half-life) prior to session")
    updated_stability_days: float = Field(..., ge=0.0, description="Updated stability S (half-life) post-session")
    stability_gain_days: float = Field(..., description="Net stability gain Delta S achieved")


class SubmitFeynmanResponse(BaseModel):
    """Response returned upon grading and applying retention updates."""
    evaluation_id: str = Field(..., description="Unique evaluation result UUID")
    session_id: str = Field(..., description="Session identifier")
    concept_id: str = Field(..., description="Concept identifier")
    poti_score: float = Field(..., ge=0.0, le=1.0, description="Normalized PoTI score in [0.0, 1.0]")
    breakdown: PoTIBreakdown = Field(..., description="4-dimensional rubric breakdown")
    strengths: List[str] = Field(default_factory=list, description="Specific identified pedagogical strengths")
    conceptual_gaps: List[str] = Field(default_factory=list, description="Identified misconceptions or missing components")
    retention_delta: RetentionDelta = Field(..., description="Calculated retention & stability updates")
    telemetry_event_id: str = Field(..., description="ID of emitted Redpanda telemetry event")
    evaluated_at_utc: str = Field(..., description="Timestamp of evaluation")


class TimedFeynmanTelemetryEvent(BaseModel):
    """
    Dedicated Redpanda/Kafka telemetry event model for Explicit Timed-Reflection / Timed-Feynman Mode.
    Emitted exclusively to topic: telemetry.reflection.feynman.v1.
    """
    event_id: str = Field(default_factory=lambda: str(uuid.uuid4()), description="Unique event identifier")
    event_name: Literal["timed_feynman_reflection_event"] = "timed_feynman_reflection_event"
    telemetry_source: Literal["explicit_timed_feynman"] = "explicit_timed_feynman"
    learner_id: str = Field(..., description="Unique learner ID")
    concept_id: str = Field(..., description="Concept identifier")
    session_id: str = Field(..., description="Session UUID")
    trigger_entrypoint: Literal["concept_card", "retention_dashboard", "session_toolbar"] = Field(
        ..., description="UI entrypoint"
    )
    feynman_prompt_type: Literal["ELI10", "ANALOGY_FOCUS", "MECHANISM_DERIVATION", "DEEP_SYNTHESIS"] = Field(
        ..., description="Prompt variant"
    )
    target_duration_seconds: int = Field(..., description="Chosen envelope (60, 180, 300)")
    actual_duration_seconds: float = Field(..., ge=0.0, description="Elapsed seconds")
    extension_used: bool = Field(False, description="Extension activated")
    word_count: int = Field(..., ge=0, description="Word count of explanation")
    poti_score: float = Field(..., ge=0.0, le=1.0, description="Normalized PoTI score")
    poti_breakdown: Dict[str, float] = Field(..., description="Detailed rubric scores")
    elaboration_depth: float = Field(..., ge=0.0, le=1.0, description="Normalized elaboration density")
    decay_mitigation_factor: float = Field(..., description="Stability gain Delta S")
    stability_previous_days: float = Field(..., ge=0.1, description="Previous S")
    stability_updated_days: float = Field(..., ge=0.1, description="Updated S")
    retention_previous_m: float = Field(..., ge=0.0, le=1.0, description="Previous M(t)")
    retention_updated_m: float = Field(..., ge=0.0, le=1.0, description="Updated M(t)")
    hesitation_telemetry: Dict[str, Any] = Field(default_factory=dict, description="Hesitation data")
    is_offline_synced: bool = Field(False, description="True if captured offline and synced")
    dpdp_privacy_mode: Literal["standard", "minimized_pseudonymous"] = Field(
        "standard", description="Privacy mode under DPDP statutory rules"
    )
    timestamp_utc: str = Field(
        default_factory=lambda: datetime.datetime.now(datetime.timezone.utc).isoformat(),
        description="Event creation UTC timestamp"
    )


class AmbientPopQuizTelemetryEvent(BaseModel):
    """
    Telemetry event model for passive ambient pop-quizzes.
    Emitted exclusively to topic: telemetry.ambient.popquiz.v1.
    """
    event_id: str = Field(default_factory=lambda: str(uuid.uuid4()), description="Unique event identifier")
    event_name: Literal["ambient_decay_popquiz_event"] = "ambient_decay_popquiz_event"
    telemetry_source: Literal["ambient_decay_popquiz"] = "ambient_decay_popquiz"
    learner_id: str = Field(..., description="Unique learner ID")
    concept_id: str = Field(..., description="Concept identifier")
    trigger_condition: Literal["retention_below_0.50"] = "retention_below_0.50"
    response_latency_ms: int = Field(..., ge=0, description="Time taken to answer in ms")
    is_correct: bool = Field(..., description="Binary correctness")
    stability_delta: float = Field(0.15, description="Flat stability increment")
    retention_previous_m: float = Field(..., ge=0.0, le=1.0, description="Previous retention")
    retention_updated_m: float = Field(..., ge=0.0, le=1.0, description="Updated retention")
    timestamp_utc: str = Field(
        default_factory=lambda: datetime.datetime.now(datetime.timezone.utc).isoformat(),
        description="Event timestamp"
    )
