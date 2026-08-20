"""
tests/test_brotli_edge_codec.py
===============================
Unit Tests for Dynamic Edge Telemetry Compression Codec (TASK-4.4 / D4.4).
"""

import pytest

from src.telemetry.brotli_edge_codec import (
    CompressionStats,
    EdgeTelemetryCodec,
)


class TestEdgeTelemetryCodec:
    @pytest.fixture
    def codec(self) -> EdgeTelemetryCodec:
        return EdgeTelemetryCodec(compression_level=6)

    def test_byte_payload_compression_and_decompression_roundtrip(self, codec: EdgeTelemetryCodec):
        # Repetitive telemetry text compressing well
        payload = b"timestamp=2026-08-20T12:00:00Z&wpm=125&audio_rms=0.45&keystroke_entropy=3.14&" * 50

        compressed, stats = codec.compress_payload(payload)
        assert isinstance(stats, CompressionStats)
        assert len(compressed) < len(payload)
        assert stats.compression_ratio_percent > 70.0  # High ratio achieved
        assert stats.compression_time_ms >= 0.0

        restored = codec.decompress_payload(compressed)
        assert restored == payload

    def test_json_compression_and_decompression_roundtrip(self, codec: EdgeTelemetryCodec):
        telemetry_frame = {
            "session_id": "feynman_pwa_001",
            "learner_id": "learner_99",
            "samples": [{"t": i, "wpm": 120 + (i % 10)} for i in range(100)],
        }

        compressed, stats = codec.compress_json(telemetry_frame)
        assert len(compressed) < stats.original_size_bytes
        assert stats.compression_ratio_percent > 60.0

        restored_dict = codec.decompress_json(compressed)
        assert restored_dict["session_id"] == "feynman_pwa_001"
        assert len(restored_dict["samples"]) == 100
