"""
tests/test_langgraph_state_engine.py
====================================
Focused Pytest Suite for LangGraph Cyclic Dialogue State Engine & Channel Reducers (Prompt 4 / TASK-3.1).
"""

import pytest
from src.engines.langgraph_state_engine import (
    AIMessage,
    BaseMessage,
    HumanMessage,
    MessageRole,
    SocraticDialogueState,
    SystemMessage,
    add_messages,
    apply_state_update,
    create_initial_socratic_state,
    double_buffered_critique_reducer,
    merge_competence_vector,
    merge_evidence_state,
    telemetry_buffer_reducer,
    turn_counter_reducer,
)


# ==============================================================================
# 1. State Initialization Tests
# ==============================================================================

class TestStateInitialization:
    def test_clean_state_initialization(self):
        state = create_initial_socratic_state(
            dialogue_id="diag_001",
            learner_id="learner_abc",
            initial_concept_tangent_vector=[0.1] * 3072,
            client_sequence_id=10,
        )

        assert state["dialogue_id"] == "diag_001"
        assert state["learner_id"] == "learner_abc"
        assert state["turn_count"] == 0
        assert len(state["transcript_history"]) == 0
        assert state["pykt_competence_vector"] == {}
        assert len(state["evidence_vector_state"]) == 7
        assert state["evidence_vector_state"]["v1_questioning"]["depth"] == 0.0
        assert state["sycophantic_drift_score"] == 0.0
        assert len(state["double_buffered_critique_queue"]) == 0
        assert len(state["current_tangent_vector"]) == 3072
        assert state["client_sequence_id"] == 10
        assert state["is_offline_synced"] is False
        assert state["active_timed_feynman_session"] is None
        assert state["timed_feynman_telemetry_buffer"] == []

    def test_invalid_initialization_parameters(self):
        with pytest.raises(ValueError, match="dialogue_id and learner_id must be non-empty strings"):
            create_initial_socratic_state(dialogue_id="", learner_id="learner_abc")

        with pytest.raises(ValueError, match="dialogue_id and learner_id must be non-empty strings"):
            create_initial_socratic_state(dialogue_id="diag_1", learner_id="")


# ==============================================================================
# 2. Message Reducer Tests (add_messages)
# ==============================================================================

class TestMessageReducers:
    def test_append_new_messages(self):
        m1 = HumanMessage(content="Explain LayerNorm gradient dynamics.")
        m2 = AIMessage(content="LayerNorm normalizes across the feature dimension.")
        
        res1 = add_messages([], [m1])
        assert len(res1) == 1
        assert res1[0].content == "Explain LayerNorm gradient dynamics."
        assert res1[0].role == MessageRole.HUMAN

        res2 = add_messages(res1, [m2])
        assert len(res2) == 2
        assert res2[1].content == "LayerNorm normalizes across the feature dimension."
        assert res2[1].role == MessageRole.AI

    def test_in_place_message_update_by_id(self):
        msg_id = "msg_fixed_123"
        m1 = HumanMessage(content="Initial partial question", id=msg_id)
        m2 = AIMessage(content="Initial tutor reply")

        state_msgs = add_messages([], [m1, m2])
        assert len(state_msgs) == 2
        assert state_msgs[0].content == "Initial partial question"

        # Update message with matching ID
        updated_m1 = HumanMessage(content="Completed question with full context", id=msg_id)
        updated_res = add_messages(state_msgs, [updated_m1])

        assert len(updated_res) == 2  # Not appended, replaced in-place
        assert updated_res[0].id == msg_id
        assert updated_res[0].content == "Completed question with full context"
        assert updated_res[1].content == "Initial tutor reply"

    def test_dict_and_dataclass_interoperability(self):
        dict_msg = {
            "id": "dict_001",
            "role": "system",
            "content": "You are a Socratic tutor.",
            "additional_kwargs": {},
        }
        res = add_messages([], [dict_msg])
        assert len(res) == 1
        assert isinstance(res[0], BaseMessage)
        assert res[0].role == MessageRole.SYSTEM
        assert res[0].content == "You are a Socratic tutor."


# ==============================================================================
# 3. Evidence & Competence Reducers Tests
# ==============================================================================

class TestEvidenceAndCompetenceReducers:
    def test_merge_evidence_vectors_and_clamping(self):
        initial = {
            "v1_questioning": {"depth": 0.3, "density": 0.4},
            "v2_application": {"accuracy": 0.5},
        }
        updates = {
            "v1_questioning": {"depth": 0.8},  # Update depth, keep density
            "v3_transfer": {"near_transfer": 1.25},  # New vector, score clamped to 1.0
            "v4_explanation": {"concept_precision": -0.5},  # Score clamped to 0.0
        }

        merged = merge_evidence_state(initial, updates)

        assert merged["v1_questioning"]["depth"] == 0.8
        assert merged["v1_questioning"]["density"] == 0.4
        assert merged["v2_application"]["accuracy"] == 0.5
        assert merged["v3_transfer"]["near_transfer"] == 1.0  # Clamped
        assert merged["v4_explanation"]["concept_precision"] == 0.0  # Clamped

    def test_merge_competence_vector(self):
        initial = {"layernorm": 0.65, "rmsnorm": 0.40}
        updates = {"layernorm": 0.88, "batchnorm": 0.72}

        res = merge_competence_vector(initial, updates)
        assert res["layernorm"] == 0.88
        assert res["rmsnorm"] == 0.40
        assert res["batchnorm"] == 0.72


# ==============================================================================
# 4. Critique Queue & Telemetry Reducer Tests
# ==============================================================================

class TestCritiqueAndTelemetryReducers:
    def test_sliding_window_critique_queue(self):
        critiques = [{"critique_id": f"c_{i}", "severity": 0.1 * i} for i in range(15)]
        
        # Max buffer size = 5
        q = double_buffered_critique_reducer([], critiques, max_buffer_size=5)
        assert len(q) == 5
        assert q[0]["critique_id"] == "c_10"
        assert q[-1]["critique_id"] == "c_14"

    def test_telemetry_buffer_and_clear_sentinel(self):
        frames_1 = [{"t": 1, "wpm": 120}, {"t": 2, "wpm": 135}]
        buf1 = telemetry_buffer_reducer([], frames_1)
        assert len(buf1) == 2

        frames_2 = [{"t": 3, "wpm": 140}]
        buf2 = telemetry_buffer_reducer(buf1, frames_2)
        assert len(buf2) == 3

        # Flush buffer with clear sentinel
        flush_frame = [{"__CLEAR__": True}]
        buf_flushed = telemetry_buffer_reducer(buf2, flush_frame)
        assert buf_flushed == []


# ==============================================================================
# 5. Multi-Turn State Transitions & Differential State Updates
# ==============================================================================

class TestMultiTurnStateTransitions:
    def test_50_turn_linear_differential_execution(self):
        """
        Simulates 50 dialogue turns applying differential updates Delta S_t.
        Verifies that state advances monotonically and channel reducers operate correctly.
        """
        state = create_initial_socratic_state("session_50_turns", "learner_007")

        for turn in range(1, 51):
            delta_update = {
                "turn_count": 1,  # Delta turn increment
                "transcript_history": [
                    HumanMessage(content=f"Turn {turn} learner question"),
                    AIMessage(content=f"Turn {turn} tutor Socratic response"),
                ],
                "pykt_competence_vector": {
                    "quantum_superposition": min(1.0, round(0.20 + (turn * 0.015), 4)),
                },
                "evidence_vector_state": {
                    "v1_questioning": {"depth": min(1.0, round(0.10 + (turn * 0.018), 4))},
                    "v6_recovery": {"rebound_rate": min(1.0, round(0.05 + (turn * 0.019), 4))},
                },
                "sycophantic_drift_score": round(0.02 * (turn % 3), 4),
                "double_buffered_critique_queue": [
                    {"turn": turn, "critique": f"Critique at turn {turn}"}
                ],
            }

            state = apply_state_update(state, delta_update)

        assert state["turn_count"] == 50
        assert len(state["transcript_history"]) == 100  # 50 human + 50 AI
        assert state["pykt_competence_vector"]["quantum_superposition"] == 0.95
        assert state["evidence_vector_state"]["v1_questioning"]["depth"] == 1.0  # Clamped at 1.0
        assert len(state["double_buffered_critique_queue"]) <= 10  # Sliding window maintained
