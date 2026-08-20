"""
tests/test_redpanda_streamer.py
===============================
Unit Tests for Redpanda High-Throughput Event Streaming Bus (TASK-3.5 / D3.5).
"""

import pytest

from src.telemetry.redpanda_streamer import (
    RedpandaEventStreamer,
    RedpandaStreamConfig,
)


class TestRedpandaEventStreamer:
    @pytest.fixture
    def streamer(self) -> RedpandaEventStreamer:
        return RedpandaEventStreamer(use_in_memory_fallback=True)

    def test_multi_topic_event_publishing(self, streamer: RedpandaEventStreamer):
        # 1. Telemetry topic
        streamer.publish_event(
            topic=streamer.config.topic_telemetry,
            event_payload={"learner_id": "lrn_1", "wpm": 130, "audio_rms": 0.45},
            key="lrn_1",
        )

        # 2. Dialogue turn topic
        streamer.publish_event(
            topic=streamer.config.topic_turns,
            event_payload={"dialogue_id": "diag_1", "turn": 1, "action": "socratic_probe"},
            key="diag_1",
        )

        # 3. Red Team critique topic
        streamer.publish_event(
            topic=streamer.config.topic_critiques,
            event_payload={"sds": 0.05, "status": "CLEAN"},
            key="diag_1",
        )

        telemetry_events = streamer.get_events(streamer.config.topic_telemetry)
        turn_events = streamer.get_events(streamer.config.topic_turns)
        critique_events = streamer.get_events(streamer.config.topic_critiques)

        assert len(telemetry_events) == 1
        assert telemetry_events[0]["learner_id"] == "lrn_1"
        assert len(turn_events) == 1
        assert len(critique_events) == 1

        health = streamer.health_check()
        assert health["status"] == "UP"
        assert health["total_buffered_events"] == 3
