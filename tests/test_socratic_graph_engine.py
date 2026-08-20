"""
tests/test_socratic_graph_engine.py
===================================
Comprehensive Pytest Suite for Tri-Agent Socratic Dialogue StateGraph Pipeline (TASK-3.1 / D3.1).
"""

import pytest

from src.db.redis_langgraph_checkpointer import (
    RedisCheckpointerConfig,
    SocraticRedisCheckpointer,
)
from src.engines.langgraph_state_engine import (
    AIMessage,
    BaseMessage,
    HumanMessage,
    MessageRole,
    create_initial_socratic_state,
)
from src.engines.socratic_graph_engine import (
    PedagogicalAction,
    SocraticDialogueGraph,
    SocraticTurnResult,
    node_learner_input,
    node_red_team_critic,
    node_system1_tutor,
    node_system2_mcts,
)


# ==============================================================================
# 1. Individual Node Execution Unit Tests
# ==============================================================================

class TestSocraticGraphNodes:
    def test_node_learner_input_telemetry(self):
        state = create_initial_socratic_state("session_01", "learner_1")
        update = node_learner_input(
            state,
            learner_utterance="Why is LayerNorm invariant to mean shifts in input vectors?",
            response_latency_seconds=3.2,
        )

        assert update["turn_count"] == 1
        assert len(update["transcript_history"]) == 1
        assert update["transcript_history"][0].role == MessageRole.HUMAN
        assert update["evidence_vector_state"]["v1_questioning"]["density"] == 1.0  # Contains '?'
        assert update["evidence_vector_state"]["v1_questioning"]["depth"] > 0.3

    def test_node_system2_mcts_policy_selection(self):
        state = create_initial_socratic_state("session_02", "learner_2")
        
        # Low competence -> SCAFFOLD_HINT
        state["pykt_competence_vector"] = {"concept_core": 0.20}
        up_low = node_system2_mcts(state, "concept_core")
        assert up_low["metadata"]["selected_action"] == PedagogicalAction.SCAFFOLD_HINT.value

        # High competence -> FEYNMAN_REVERSE_TEACH
        state["pykt_competence_vector"] = {"concept_core": 0.88}
        up_high = node_system2_mcts(state, "concept_core")
        assert up_high["metadata"]["selected_action"] == PedagogicalAction.FEYNMAN_REVERSE_TEACH.value

    def test_node_system1_tutor_response_generation(self):
        state = create_initial_socratic_state("session_03", "learner_3")
        up_tutor = node_system1_tutor(
            state,
            action=PedagogicalAction.SOCRATIC_PROBE,
            target_concept_name="LayerNorm Scale Invariance",
        )
        assert len(up_tutor["transcript_history"]) == 1
        ai_msg = up_tutor["transcript_history"][0]
        assert ai_msg.role == MessageRole.AI
        assert "LayerNorm Scale Invariance" in ai_msg.content

    def test_node_red_team_critic_sycophancy_detection(self):
        state = create_initial_socratic_state("session_04", "learner_4")
        # System 1 with sycophantic praise
        state["transcript_history"] = [
            HumanMessage(content="I think gradient descent is useless."),
            AIMessage(content="You did a great job and are exactly right!"),
        ]
        up_critic = node_red_team_critic(state)
        assert up_critic["sycophantic_drift_score"] >= 0.40
        assert len(up_critic["double_buffered_critique_queue"]) == 1
        assert "sycophantic" in up_critic["double_buffered_critique_queue"][0]["critique"].lower()


# ==============================================================================
# 2. End-to-End Tri-Agent Graph Turn Execution Tests
# ==============================================================================

class TestSocraticDialogueGraphExecution:
    @pytest.fixture
    def checkpointer(self) -> SocraticRedisCheckpointer:
        cfg = RedisCheckpointerConfig(key_prefix="graph:test:chk:")
        return SocraticRedisCheckpointer(config=cfg, use_in_memory_fallback=True)

    def test_single_turn_execution_and_checkpointing(self, checkpointer: SocraticRedisCheckpointer):
        graph = SocraticDialogueGraph(
            checkpointer=checkpointer,
            target_concept_id="rmsnorm_invariance",
            target_concept_name="RMSNorm Scale Invariance",
        )

        initial_state = create_initial_socratic_state("dialogue_e2e_1", "learner_101")
        result = graph.execute_turn(
            current_state=initial_state,
            learner_utterance="RMSNorm removes the mean centering step to save VRAM memory bandwidth.",
            response_latency_seconds=1.8,
        )

        assert isinstance(result, SocraticTurnResult)
        assert result.next_state["turn_count"] == 1
        assert len(result.next_state["transcript_history"]) == 2  # Human + AI
        assert result.tutor_response.role == MessageRole.AI
        assert result.turn_latency_ms > 0.0
        assert result.checkpoint_id is not None

        # Confirm state was saved in checkpointer
        saved_state = checkpointer.get("dialogue_e2e_1")
        assert saved_state is not None
        assert saved_state["turn_count"] == 1
        assert saved_state["dialogue_id"] == "dialogue_e2e_1"

    def test_multi_turn_progression_to_feynman_mode(self, checkpointer: SocraticRedisCheckpointer):
        graph = SocraticDialogueGraph(
            checkpointer=checkpointer,
            target_concept_id="transformer_attention",
            target_concept_name="Scaled Dot-Product Attention",
        )

        state = create_initial_socratic_state("session_feynman_flow", "learner_202")

        # Execute 8 turns of constructive Socratic dialogue
        for turn_idx in range(1, 9):
            res = graph.execute_turn(
                current_state=state,
                learner_utterance=f"Turn {turn_idx}: Attention queries and keys compute affinity weights via dot products.",
                response_latency_seconds=2.0,
            )
            state = res.next_state

        assert state["turn_count"] == 8
        assert len(state["transcript_history"]) == 16  # 8 human + 8 AI
        # Competence should have increased significantly
        competence = state["pykt_competence_vector"]["transformer_attention"]
        assert competence >= 0.85
        # The latest action should trigger Feynman reverse-teaching
        assert "explain this concept in 60 seconds" in state["transcript_history"][-1].content.lower()
