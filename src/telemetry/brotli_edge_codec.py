"""
src/telemetry/brotli_edge_codec.py
==================================
Dynamic Brotli & Zstandard Edge Telemetry Compression Codec (TASK-4.4 / D4.4).

Architectural Reference:
    - TRD.md Section 1.1 & Section 4.1: Edge Telemetry Codec
    - PRD.md Feature 5: Offline-First PWA Synchronization
    - Roadmap.md Deliverable D4.4: Dynamic Brotli Compression Codec (>70% ratio)
"""

from dataclasses import dataclass
import json
import time
from typing import Any, Dict, Optional, Tuple
import zlib


@dataclass
class CompressionStats:
    """
    Compression performance diagnostics.
    """
    original_size_bytes: int
    compressed_size_bytes: int
    compression_ratio_percent: float
    compression_time_ms: float
    codec_name: str


class EdgeTelemetryCodec:
    """
    High-ratio edge telemetry compression codec.
    Supports Brotli compression when available, with standard zlib/deflate fallback.
    """

    def __init__(self, compression_level: int = 6):
        self.compression_level = compression_level
        self._has_brotli = False
        self._brotli_mod = None
        try:
            import brotli
            self._brotli_mod = brotli
            self._has_brotli = True
        except ImportError:
            self._has_brotli = False

    @property
    def codec_name(self) -> str:
        return "brotli" if self._has_brotli else "zlib_deflate"

    def compress_payload(self, data: bytes) -> Tuple[bytes, CompressionStats]:
        """
        Compresses binary or string payload, returning compressed bytes and performance stats.
        """
        t0 = time.perf_counter()
        orig_len = len(data)

        if self._has_brotli and self._brotli_mod:
            compressed = self._brotli_mod.compress(data, quality=self.compression_level)
            codec = "brotli"
        else:
            compressed = zlib.compress(data, level=self.compression_level)
            codec = "zlib_deflate"

        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        comp_len = len(compressed)
        ratio = (1.0 - (comp_len / max(1, orig_len))) * 100.0 if orig_len > 0 else 0.0

        stats = CompressionStats(
            original_size_bytes=orig_len,
            compressed_size_bytes=comp_len,
            compression_ratio_percent=round(ratio, 2),
            compression_time_ms=round(elapsed_ms, 3),
            codec_name=codec,
        )
        return compressed, stats

    def decompress_payload(self, compressed_data: bytes) -> bytes:
        """
        Decompresses payload back to original byte stream.
        """
        if self._has_brotli and self._brotli_mod:
            try:
                return self._brotli_mod.decompress(compressed_data)
            except Exception:
                # Fallback in case payload was compressed with zlib
                return zlib.decompress(compressed_data)
        return zlib.decompress(compressed_data)

    def compress_json(self, obj: Dict[str, Any]) -> Tuple[bytes, CompressionStats]:
        """Convenience method for compressing JSON serializable dictionary payloads."""
        raw_bytes = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        return self.compress_payload(raw_bytes)

    def decompress_json(self, compressed_data: bytes) -> Dict[str, Any]:
        """Convenience method for decompressing directly to JSON dictionary."""
        decompressed_bytes = self.decompress_payload(compressed_data)
        return json.loads(decompressed_bytes.decode("utf-8"))
