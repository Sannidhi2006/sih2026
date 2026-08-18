"""
src/api/routes/reflection.py
============================
FastAPI Route Handlers for Explicit Timed-Reflection / Timed-Feynman Mode.
Provides endpoints to start sessions, submit explanations, evaluate PoTI scores,
apply retention stability updates, and emit Redpanda telemetry events.
"""

from typing import Dict, List, Optional, Any
from fastapi import APIRouter, HTTPException, status
import uuid
import datetime

from src.schemas.feynman import (
    StartFeynmanRequest,
    StartFeynmanResponse,
    SubmitFeynmanRequest,
    SubmitFeynmanResponse,
    PoTIBreakdown,
    RetentionDelta,
    RubricCriterion,
    TimedFeynmanTelemetryEvent,
)
from src.engines.poti_evaluator import PoTIEvaluator
from src.engines.retention_decay import RetentionDecayEngine, ConceptDecayState
from src.telemetry.event_logger import telemetry_logger, TelemetryEventLogger

router = APIRouter(prefix="/api/v1/reflection/feynman", tags=["Timed Feynman Reflection"])

# In-memory store for active session states and learner decay records
_ACTIVE_SESSIONS: Dict[str, Dict[str, Any]] = {}
_LEARNER_CONCEPT_STATES: Dict[str, Dict[str, ConceptDecayState]] = {}


def get_or_create_decay_state(learner_id: str, concept_id: str) -> ConceptDecayState:
    """Retrieves existing concept decay state or initializes a default active state."""
    if learner_id not in _LEARNER_CONCEPT_STATES:
        _LEARNER_CONCEPT_STATES[learner_id] = {}

    if concept_id not in _LEARNER_CONCEPT_STATES[learner_id]:
        # Default state: verified 5 days ago with stability = 4.0 days
        now_ts = datetime.datetime.now(datetime.timezone.utc).timestamp()
        _LEARNER_CONCEPT_STATES[learner_id][concept_id] = ConceptDecayState(
            concept_id=concept_id,
            initial_mastery=1.0,
            stability_days=4.0,
            difficulty=1.0,
            last_verified_timestamp=now_ts - (5 * 86400.0),
            alpha=0.65
        )
    return _LEARNER_CONCEPT_STATES[learner_id][concept_id]


def set_learner_decay_state(learner_id: str, state: ConceptDecayState) -> None:
    """Directly sets a learner concept decay state (useful for tests and state sync)."""
    if learner_id not in _LEARNER_CONCEPT_STATES:
        _LEARNER_CONCEPT_STATES[learner_id] = {}
    _LEARNER_CONCEPT_STATES[learner_id][state.concept_id] = state


def clear_api_state() -> None:
    """Flushes active sessions and learner decay states (for test isolation)."""
    _ACTIVE_SESSIONS.clear()
    _LEARNER_CONCEPT_STATES.clear()


@router.post("/start", response_model=StartFeynmanResponse, status_code=status.HTTP_200_OK)
async def start_feynman_session(req: StartFeynmanRequest) -> StartFeynmanResponse:
    """
    Initializes an explicit timed Feynman reflection session.
    Returns session metadata, synthesized prompt, countdown duration limit, and evaluation rubric.
    """
    session_id = str(uuid.uuid4())
    concept_title = req.concept_id.replace("_", " ").title()

    prompt_templates = {
        'ELI10': f"Explain {concept_title} as if teaching a 10-year-old student. Avoid technical buzzwords and use plain intuitive concepts.",
        'ANALOGY_FOCUS': f"Explain {concept_title} using a vivid real-world analogy (e.g. factory assembly line, plumbing system, or traffic flow).",
        'MECHANISM_DERIVATION': f"Provide a step-by-step causal derivation of {concept_title}, highlighting its core governing mechanisms and interactions.",
        'DEEP_SYNTHESIS': f"Synthesize {concept_title}: What fundamental problem does it solve, why does it work, and what fails if it is omitted?"
    }
    prompt_text = prompt_templates.get(req.feynman_prompt_type, prompt_templates['ANALOGY_FOCUS'])

    rubric = [
        RubricCriterion(
            criterion_name="diagnostic_clarity",
            weight=0.30,
            description="Logical progression, structural coherence, and clear causal linkages"
        ),
        RubricCriterion(
            criterion_name="conceptual_simplicity",
            weight=0.25,
            description="Plain-language phrasing avoiding circular definitions or ungrounded buzzwords"
        ),
        RubricCriterion(
            criterion_name="analogy_accuracy",
            weight=0.25,
            description="Faithful mapping between the analogy's mechanics and the target concept"
        ),
        RubricCriterion(
            criterion_name="resolution",
            weight=0.20,
            description="Accurate coverage of underlying causal mechanisms and key operational details"
        )
    ]

    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()

    # Record active session
    _ACTIVE_SESSIONS[session_id] = {
        "session_id": session_id,
        "learner_id": req.learner_id,
        "concept_id": req.concept_id,
        "duration_limit_sec": req.duration_limit_sec,
        "feynman_prompt_type": req.feynman_prompt_type,
        "trigger_source": req.trigger_source,
        "started_at_utc": now_iso
    }

    return StartFeynmanResponse(
        session_id=session_id,
        concept_id=req.concept_id,
        concept_name=concept_title,
        prompt_text=prompt_text,
        time_limit_sec=req.duration_limit_sec,
        rubric_criteria=rubric,
        started_at_utc=now_iso
    )


@router.post("/submit", response_model=SubmitFeynmanResponse, status_code=status.HTTP_200_OK)
async def submit_feynman_explanation(req: SubmitFeynmanRequest) -> SubmitFeynmanResponse:
    """
    Evaluates submitted Feynman explanation, computes PoTI rubric scores,
    applies duration-weighted stability boost to retention, and emits Redpanda telemetry.
    """
    session_data = _ACTIVE_SESSIONS.get(req.session_id)
    prompt_type = session_data.get("feynman_prompt_type", "ANALOGY_FOCUS") if session_data else "ANALOGY_FOCUS"
    target_duration = session_data.get("duration_limit_sec", 180) if session_data else 180

    # 1. Multi-criteria PoTI Evaluation
    eval_result = PoTIEvaluator.evaluate_explanation(
        concept_id=req.concept_id,
        concept_name=req.concept_id.replace("_", " ").title(),
        prompt_type=prompt_type,
        explanation_text=req.explanation_text,
        duration_sec=req.actual_duration_sec
    )

    # 2. Retrieve / update Concept Decay State
    decay_state = get_or_create_decay_state(req.learner_id, req.concept_id)
    now_ts = datetime.datetime.now(datetime.timezone.utc).timestamp()

    prev_m, new_m, prev_s, new_s = RetentionDecayEngine.apply_feynman_retention_update(
        current_state=decay_state,
        poti_score=eval_result.poti_score,
        actual_duration_sec=req.actual_duration_sec,
        target_duration_sec=target_duration,
        current_timestamp=now_ts,
        extension_used=req.extension_used
    )

    # Update stored state
    decay_state.stability_days = new_s
    decay_state.last_verified_timestamp = now_ts
    set_learner_decay_state(req.learner_id, decay_state)

    words = req.explanation_text.strip().split()
    word_count = len(words)
    elaboration_depth = min(1.0, max(0.1, word_count / 120.0))

    # 3. Construct and emit dedicated TimedFeynmanTelemetryEvent
    hesitation_dict = req.hesitation_telemetry.model_dump() if hasattr(req.hesitation_telemetry, "model_dump") else req.hesitation_telemetry.dict()

    telemetry_event = TimedFeynmanTelemetryEvent(
        learner_id=req.learner_id,
        concept_id=req.concept_id,
        session_id=req.session_id,
        trigger_entrypoint=req.trigger_source,
        feynman_prompt_type=prompt_type,
        target_duration_seconds=target_duration,
        actual_duration_seconds=req.actual_duration_sec,
        extension_used=req.extension_used,
        word_count=word_count,
        poti_score=eval_result.poti_score,
        poti_breakdown={
            "diagnostic_clarity": eval_result.diagnostic_clarity,
            "conceptual_simplicity": eval_result.conceptual_simplicity,
            "analogy_accuracy": eval_result.analogy_accuracy,
            "resolution": eval_result.resolution
        },
        elaboration_depth=elaboration_depth,
        decay_mitigation_factor=round(new_s - prev_s, 6),
        stability_previous_days=prev_s,
        stability_updated_days=new_s,
        retention_previous_m=prev_m,
        retention_updated_m=new_m,
        hesitation_telemetry=hesitation_dict,
        is_offline_synced=False,
        dpdp_privacy_mode="standard"
    )

    telemetry_logger.log_timed_feynman_event(telemetry_event)

    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()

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
            stability_gain_days=round(new_s - prev_s, 6)
        ),
        telemetry_event_id=telemetry_event.event_id,
        evaluated_at_utc=now_iso
    )


@router.get("/history/{learner_id}", response_model=List[Dict[str, Any]], status_code=status.HTTP_200_OK)
async def get_learner_reflection_history(learner_id: str) -> List[Dict[str, Any]]:
    """Retrieves all completed Feynman reflections for given learner from telemetry logs."""
    all_events = telemetry_logger.get_events(TelemetryEventLogger.TOPIC_FEYNMAN)
    learner_events = [
        e["payload"] for e in all_events
        if e.get("partition_key") == learner_id or (e.get("payload", {}).get("learner_id") == learner_id)
    ]
    return learner_events
