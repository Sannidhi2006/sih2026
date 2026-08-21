"""
src/engines/vllm_speculative_tutor.py
====================================
System 1 vLLM Speculative Inference Engine & Socratic Prompt Formatter (TASK-3.2 / D3.2).

Architectural Reference:
    - PRD.md Feature 2: System 1 Socratic Tutor & Speculative Inference (F2.1 - F2.3)
    - TRD.md Section 1.1 & Section 1.2: Qwen2.5-32B INT4 Speculative Decoding & Latency SLAs
    - Roadmap.md Deliverable D3.2: vLLM Speculative Decoding & Prompt Formatter

SLA Targets:
    - Time-to-First-Token (TTFT): <= 1000ms
    - Overall Turn Latency: <= 1800ms (Target <= 1200ms)
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
import time
from typing import Any, Dict, List, Optional, Sequence, Tuple

from src.engines.langgraph_state_engine import (
    AIMessage,
    BaseMessage,
    HumanMessage,
    MessageRole,
    SocraticDialogueState,
    SystemMessage,
)
from src.engines.socratic_graph_engine import PedagogicalAction


@dataclass
class SocraticInferenceMetrics:
    """
    Latency, throughput, and speculative decoding metrics for a single inference generation.
    """
    time_to_first_token_ms: float
    total_generation_time_ms: float
    tokens_generated: int
    speculative_acceptance_rate: float
    sla_compliant: bool


class SocraticPromptFormatter:
    """
    Formats multi-agent context into Qwen2.5-32B ChatML prompt templates.
    Enforces the Zero-Leak Socratic Policy (never providing direct answers).
    """

    DEFAULT_SYSTEM_PROMPT = """You are the Socratic Tutor in the Self-Sovereign Socratic Engine.
Core Principles:
1. NEVER provide direct answers or solve equations for the learner.
2. Guide through targeted questions, Socratic probing, and counterfactual challenges.
3. If the learner is confused, provide graduated scaffolding hints without giving away the solution.
4. Maintain empathetic, encouraging, but intellectually rigorous dialogue.
"""

    @classmethod
    def format_prompt(
        cls,
        state: SocraticDialogueState,
        action: PedagogicalAction,
        target_concept_name: str,
    ) -> List[Dict[str, str]]:
        """
        Formats SocraticDialogueState into a ChatML-compatible message sequence.
        """
        messages: List[Dict[str, str]] = [
            {"role": "system", "content": cls.DEFAULT_SYSTEM_PROMPT},
            {"role": "system", "content": f"Target Concept: {target_concept_name}\nPedagogical Action Directive: {action.value}"},
        ]

        # Append Red Team constraints if present
        critiques = state.get("double_buffered_critique_queue", [])
        if critiques:
            latest_critique = critiques[-1].get("critique", "")
            messages.append({
                "role": "system",
                "content": f"RED TEAM ADVERSARY DIRECTIVE: {latest_critique} (Adjust phrasing to avoid sycophancy).",
            })

        # Append transcript history
        for msg in state.get("transcript_history", []):
            role_str = "user" if msg.role == MessageRole.HUMAN else ("assistant" if msg.role == MessageRole.AI else "system")
            messages.append({"role": role_str, "content": msg.content})

        return messages


class SpeculativeInferenceTracker:
    """
    Tracks and validates speculative decoding throughput and SLA adherence.
    """

    def __init__(
        self,
        max_ttft_ms: float = 1000.0,
        max_turn_latency_ms: float = 1800.0,
    ):
        self.max_ttft_ms = max_ttft_ms
        self.max_turn_latency_ms = max_turn_latency_ms

    def record_inference(
        self,
        ttft_ms: float,
        total_time_ms: float,
        tokens_generated: int,
        speculative_acceptance_rate: float = 0.82,
    ) -> SocraticInferenceMetrics:
        """
        Records an inference run and evaluates SLA compliance.
        """
        compliant = (ttft_ms <= self.max_ttft_ms) and (total_time_ms <= self.max_turn_latency_ms)
        return SocraticInferenceMetrics(
            time_to_first_token_ms=round(ttft_ms, 2),
            total_generation_time_ms=round(total_time_ms, 2),
            tokens_generated=tokens_generated,
            speculative_acceptance_rate=round(speculative_acceptance_rate, 3),
            sla_compliant=compliant,
        )
