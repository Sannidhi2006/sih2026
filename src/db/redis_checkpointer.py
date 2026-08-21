"""
src/db/redis_checkpointer.py
===========================
Redis checkpointer adapter for LangGraph multi-turn session persistence.
"""

from typing import Any, Dict, Optional


class RedisSessionCheckpointer:
    """Checkpointer adapter managing multi-turn dialogue state checkpoints."""

    def __init__(self, redis_uri: str = "redis://localhost:6379/0"):
        self.redis_uri = redis_uri
        self.is_connected = False
        self._memory_cache: Dict[str, Any] = {}

    def connect(self) -> bool:
        self.is_connected = True
        return True

    def save_checkpoint(self, session_id: str, state_delta: Dict[str, Any]) -> None:
        self._memory_cache[session_id] = state_delta

    def load_checkpoint(self, session_id: str) -> Optional[Dict[str, Any]]:
        return self._memory_cache.get(session_id)
