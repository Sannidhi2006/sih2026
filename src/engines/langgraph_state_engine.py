"""
src/engines/langgraph_state_engine.py
======================================
LangGraph Cyclic Dialogue State Engine & Channel Reducers (TASK-3.1).

Architectural Reference:
    - TRD.md Section 3.2: LangGraph SocraticDialogueState Schema (Python)
    - PRD.md Feature 2: Multi-Agent Socratic Engine & LangGraph State Management (F2.1, F2.4)
    - Roadmap.md Deliverable D3.1: LangGraph State Machine & Standard Checkpointing

This module implements:
    1. Standard BaseMessage, HumanMessage, AIMessage, and SystemMessage representations.
    2. LangGraph-compatible channel reducers:
       - `add_messages`: Message reducer with ID-based replacement and append semantics.
       - `merge_evidence_state`: Reducer for 7 evidence vectors (v1..v7).
       - `merge_competence_vector`: Reducer for pyKT knowledge tracing probabilities P(L_k).
       - `double_buffered_critique_reducer`: Sliding-window double-buffered queue for out-of-band Red Team.
       - `telemetry_buffer_reducer`: Telemetry buffer reducer for Timed-Feynman sessions.
       - `turn_counter_reducer`: Incremental turn counter.
    3. `SocraticDialogueState`: TypedDict state schema with Annotated channel reducer metadata.
    4. `create_initial_socratic_state`: Factory for clean state initialization.
    5. `apply_state_update`: Deterministic LangGraph state transition step execution.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
import hashlib
from typing import (
    Annotated,
    Any,
    Callable,
    Dict,
    List,
    Optional,
    Sequence,
    Tuple,
    TypedDict,
    Union,
)
import uuid


# ==============================================================================
# 1. Message Data Models & Types
# ==============================================================================

class MessageRole(str, Enum):
    HUMAN = "human"
    AI = "ai"
    SYSTEM = "system"
    TOOL = "tool"


@dataclass
class BaseMessage:
    """
    Standard message representation compatible with LangChain / LangGraph BaseMessage.
    """
    content: str
    role: MessageRole
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    additional_kwargs: Dict[str, Any] = field(default_factory=dict)
    timestamp_utc: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "role": self.role.value,
            "content": self.content,
            "additional_kwargs": self.additional_kwargs,
            "timestamp_utc": self.timestamp_utc,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "BaseMessage":
        role_str = data.get("role", "human")
        role = MessageRole(role_str) if isinstance(role_str, str) else MessageRole.HUMAN
        return cls(
            content=str(data.get("content", "")),
            role=role,
            id=str(data.get("id", uuid.uuid4())),
            additional_kwargs=dict(data.get("additional_kwargs", {})),
            timestamp_utc=str(data.get("timestamp_utc", datetime.now(timezone.utc).isoformat())),
        )


@dataclass
class HumanMessage(BaseMessage):
    role: MessageRole = MessageRole.HUMAN

    def __init__(self, content: str, id: Optional[str] = None, additional_kwargs: Optional[Dict[str, Any]] = None):
        super().__init__(
            content=content,
            role=MessageRole.HUMAN,
            id=id or str(uuid.uuid4()),
            additional_kwargs=additional_kwargs or {},
        )


@dataclass
class AIMessage(BaseMessage):
    role: MessageRole = MessageRole.AI

    def __init__(self, content: str, id: Optional[str] = None, additional_kwargs: Optional[Dict[str, Any]] = None):
        super().__init__(
            content=content,
            role=MessageRole.AI,
            id=id or str(uuid.uuid4()),
            additional_kwargs=additional_kwargs or {},
        )


@dataclass
class SystemMessage(BaseMessage):
    role: MessageRole = MessageRole.SYSTEM

    def __init__(self, content: str, id: Optional[str] = None, additional_kwargs: Optional[Dict[str, Any]] = None):
        super().__init__(
            content=content,
            role=MessageRole.SYSTEM,
            id=id or str(uuid.uuid4()),
            additional_kwargs=additional_kwargs or {},
        )


# ==============================================================================
# 2. Standard LangGraph Channel Reducers
# ==============================================================================

def add_messages(
    existing: Sequence[Union[BaseMessage, Dict[str, Any]]],
    new_messages: Sequence[Union[BaseMessage, Dict[str, Any]]],
) -> List[BaseMessage]:
    """
    Standard LangGraph message reducer:
      - Appends new messages to existing transcript.
      - If a new message has an ID matching an existing message, it updates/replaces the existing message in-place.
      - Maintains strict chronological ordering.
    """
    normalized_existing: List[BaseMessage] = []
    for msg in existing:
        if isinstance(msg, BaseMessage):
            normalized_existing.append(msg)
        elif isinstance(msg, dict):
            normalized_existing.append(BaseMessage.from_dict(msg))

    if not new_messages:
        return list(normalized_existing)

    # Index existing by ID for in-place replacement
    id_to_idx: Dict[str, int] = {msg.id: i for i, msg in enumerate(normalized_existing)}
    result = list(normalized_existing)

    for new_msg in new_messages:
        norm_msg = new_msg if isinstance(new_msg, BaseMessage) else BaseMessage.from_dict(new_msg)
        if norm_msg.id in id_to_idx:
            idx = id_to_idx[norm_msg.id]
            result[idx] = norm_msg
        else:
            id_to_idx[norm_msg.id] = len(result)
            result.append(norm_msg)

    return result


def merge_evidence_state(
    existing: Dict[str, Dict[str, float]],
    updates: Dict[str, Dict[str, float]],
) -> Dict[str, Dict[str, float]]:
    """
    Reducer for 7 Evidence Vectors (v1..v7) state.
    Deep-merges vector observations and clamps scores to [0.0, 1.0].
    """
    merged: Dict[str, Dict[str, float]] = {k: dict(v) for k, v in existing.items()}
    for vector_name, vector_metrics in updates.items():
        if vector_name not in merged:
            merged[vector_name] = {}
        for metric_k, metric_v in vector_metrics.items():
            clamped_v = max(0.0, min(1.0, float(metric_v)))
            merged[vector_name][metric_k] = clamped_v
    return merged


def merge_competence_vector(
    existing: Dict[str, float],
    updates: Dict[str, float],
) -> Dict[str, float]:
    """
    Reducer for pyKT capability probabilities P(L_k) per skill node.
    Clamps probability values to [0.0, 1.0].
    """
    merged = dict(existing)
    for skill_id, prob in updates.items():
        merged[skill_id] = max(0.0, min(1.0, float(prob)))
    return merged


def double_buffered_critique_reducer(
    existing: List[Dict[str, Any]],
    new_items: List[Dict[str, Any]],
    max_buffer_size: int = 10,
) -> List[Dict[str, Any]]:
    """
    Sliding-window double-buffered queue reducer for out-of-band Red Team critiques.
    Maintains latest `max_buffer_size` critique objects.
    """
    combined = list(existing) + list(new_items)
    if len(combined) > max_buffer_size:
        return combined[-max_buffer_size:]
    return combined


def telemetry_buffer_reducer(
    existing: List[Dict[str, Any]],
    new_frames: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """
    Appends new telemetry frames to the buffer. If new_frames contains a '__CLEAR__' sentinel,
    the buffer is flushed.
    """
    if any(frame.get("__CLEAR__") is True for frame in new_frames):
        return []
    return list(existing) + list(new_frames)


def turn_counter_reducer(existing: int, increment: int) -> int:
    """
    Monotonically advances dialogue turn counter.
    """
    return max(existing, existing + increment)


# ==============================================================================
# 3. SocraticDialogueState TypedDict Schema (TRD.md Section 3.2)
# ==============================================================================

class SocraticDialogueState(TypedDict):
    """
    LangGraph Cyclic Dialogue State Schema for Decoupled System 1 & System 2 Architecture.
    Conforms strictly to TRD.md Section 3.2.
    """
    dialogue_id: str
    learner_id: str
    turn_count: Annotated[int, turn_counter_reducer]
    transcript_history: Annotated[Sequence[BaseMessage], add_messages]
    # Primary capability vector computed via pyKT engine (BKT/DKT/AKT)
    pykt_competence_vector: Annotated[Dict[str, float], merge_competence_vector]
    # Multi-vector evidence state across the 7 Evidence Vectors (v1..v7)
    evidence_vector_state: Annotated[Dict[str, Dict[str, float]], merge_evidence_state]
    # Sycophantic Drift Score (SDS) calculated via scoped NTKT perplexity head
    sycophantic_drift_score: float
    # Double-buffered queue for out-of-band Red Team critique
    double_buffered_critique_queue: Annotated[List[Dict[str, Any]], double_buffered_critique_reducer]
    # Tangent vector for current concept (Log0 projection)
    current_tangent_vector: Optional[List[float]]
    # PWA client synchronization metadata
    client_sequence_id: int
    is_offline_synced: bool
    # Explicit Timed-Feynman Reflection Session State
    active_timed_feynman_session: Optional[Dict[str, Any]]
    timed_feynman_telemetry_buffer: Annotated[List[Dict[str, Any]], telemetry_buffer_reducer]


# ==============================================================================
# 4. State Factory & Transition Engine
# ==============================================================================

def create_initial_socratic_state(
    dialogue_id: str,
    learner_id: str,
    initial_concept_tangent_vector: Optional[List[float]] = None,
    client_sequence_id: int = 1,
) -> SocraticDialogueState:
    """
    Initializes a fresh SocraticDialogueState with standard default channels.
    """
    if not dialogue_id or not learner_id:
        raise ValueError("dialogue_id and learner_id must be non-empty strings")

    return SocraticDialogueState(
        dialogue_id=dialogue_id,
        learner_id=learner_id,
        turn_count=0,
        transcript_history=[],
        pykt_competence_vector={},
        evidence_vector_state={
            "v1_questioning": {"depth": 0.0, "density": 0.0},
            "v2_application": {"accuracy": 0.0, "step_validity": 0.0},
            "v3_transfer": {"near_transfer": 0.0, "far_transfer": 0.0},
            "v4_explanation": {"concept_precision": 0.0, "jargon_avoidance": 0.0},
            "v5_failure": {"cognitive_friction": 0.0, "misconception_count": 0.0},
            "v6_recovery": {"hint_efficiency": 0.0, "rebound_rate": 0.0},
            "v7_time": {"retention_half_life": 0.0, "spaced_decay": 0.0},
        },
        sycophantic_drift_score=0.0,
        double_buffered_critique_queue=[],
        current_tangent_vector=initial_concept_tangent_vector,
        client_sequence_id=client_sequence_id,
        is_offline_synced=False,
        active_timed_feynman_session=None,
        timed_feynman_telemetry_buffer=[],
    )


def apply_state_update(
    current_state: SocraticDialogueState,
    update: Dict[str, Any],
) -> SocraticDialogueState:
    """
    Executes a single LangGraph state transition step by applying registered channel reducers
    to differential state updates (Delta S_t).
    
    This preserves O(N) linear state write complexity over multi-turn sessions.
    """
    next_state = dict(current_state)

    # 1. Reducer for transcript_history
    if "transcript_history" in update:
        new_msgs = update["transcript_history"]
        next_state["transcript_history"] = add_messages(current_state["transcript_history"], new_msgs)

    # 2. Reducer for turn_count
    if "turn_count" in update:
        delta_turn = update["turn_count"]
        if isinstance(delta_turn, int):
            next_state["turn_count"] = max(current_state["turn_count"] + delta_turn, delta_turn)

    # 3. Reducer for pykt_competence_vector
    if "pykt_competence_vector" in update:
        next_state["pykt_competence_vector"] = merge_competence_vector(
            current_state["pykt_competence_vector"],
            update["pykt_competence_vector"],
        )

    # 4. Reducer for evidence_vector_state
    if "evidence_vector_state" in update:
        next_state["evidence_vector_state"] = merge_evidence_state(
            current_state["evidence_vector_state"],
            update["evidence_vector_state"],
        )

    # 5. Reducer for double_buffered_critique_queue
    if "double_buffered_critique_queue" in update:
        next_state["double_buffered_critique_queue"] = double_buffered_critique_reducer(
            current_state["double_buffered_critique_queue"],
            update["double_buffered_critique_queue"],
        )

    # 6. Reducer for timed_feynman_telemetry_buffer
    if "timed_feynman_telemetry_buffer" in update:
        next_state["timed_feynman_telemetry_buffer"] = telemetry_buffer_reducer(
            current_state["timed_feynman_telemetry_buffer"],
            update["timed_feynman_telemetry_buffer"],
        )

    # 7. Direct overwrites for non-reduced scalar/object channels
    direct_channels = [
        "sycophantic_drift_score",
        "current_tangent_vector",
        "client_sequence_id",
        "is_offline_synced",
        "active_timed_feynman_session",
    ]
    for ch in direct_channels:
        if ch in update:
            next_state[ch] = update[ch]

    return SocraticDialogueState(**next_state)
