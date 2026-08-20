"""
tests/test_vllm_speculative_tutor.py
====================================
Unit Tests for System 1 Socratic Prompt Formatter & Speculative Inference Tracker (TASK-3.2 / D3.2).
"""

import pytest

from src.engines.langgraph_state_engine import (
    AIMessage,
    HumanMessage,
    create_initial_socratic_state,
)
from src.engines.socratic_graph_engine import PedagogicalAction
from src.engines.vllm_speculative_tutor import (
    SocraticInferenceMetrics,
    SocraticPromptFormatter,
    SpeculativeInferenceTracker,
)


class TestSocraticPromptFormatter:
    def test_prompt_formatting_with_redteam_critique(self):
        state = create_initial_socratic_state("session_prompt_1", "learner_p1")
        state["transcript_history"] = [
            HumanMessage(content="What is an attention mask?"),
            AIMessage(content="Why do we need to prevent positions from attending to future tokens?"),
        ]
        state["double_buffered_critique_queue"] = [
            {"critique": "Warning: Avoid confirming speculative statements."}
        ]

        messages = SocraticPromptFormatter.format_prompt(
            state=state,
            action=PedagogicalAction.SOCRATIC_PROBE,
            target_concept_name="Causal Masking",
        )

        assert len(messages) >= 4
        assert any("RED TEAM ADVERSARY DIRECTIVE" in m["content"] for m in messages)
        assert any("Target Concept: Causal Masking" in m["content"] for m in messages)
        assert messages[-2]["role"] == "user"
        assert messages[-1]["role"] == "assistant"


class TestSpeculativeInferenceTracker:
    def test_sla_compliance_recording(self):
        tracker = SpeculativeInferenceTracker(max_ttft_ms=1000.0, max_turn_latency_ms=1800.0)
        
        # Compliant run
        m_good = tracker.record_inference(ttft_ms=240.0, total_time_ms=850.0, tokens_generated=64, speculative_acceptance_rate=0.85)
        assert isinstance(m_good, SocraticInferenceMetrics)
        assert m_good.sla_compliant is True
        assert m_good.time_to_first_token_ms == 240.0

        # Breached TTFT
        m_slow = tracker.record_inference(ttft_ms=1200.0, total_time_ms=1600.0, tokens_generated=64)
        assert m_slow.sla_compliant is False
