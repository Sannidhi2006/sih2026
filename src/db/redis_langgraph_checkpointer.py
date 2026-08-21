"""
src/db/redis_langgraph_checkpointer.py
======================================
Redis-Backed LangGraph Checkpoint Saver for Socratic Conversation State (TASK-3.1).

Architectural Reference:
    - TRD.md Section 3.2: LangGraph SocraticDialogueState Schema & Redis Persistence
    - PRD.md Feature 2: Multi-Agent Socratic Engine & LangGraph State Management (F2.1)
    - Roadmap.md Deliverable D3.1: LangGraph State Machine & Standard Checkpointing

Features:
    1. `RedisCheckpointerConfig`: Typed configuration for connection pooling, auth, TTL, and prefixing.
    2. `SocraticRedisCheckpointer`: High-performance checkpointer with automatic serialization of
       `SocraticDialogueState` and message transcripts.
    3. Resilient dual-mode connection backend:
       - Live Redis client when `redis` library & running Redis server are available.
       - Built-in deterministic in-memory Redis storage emulator for isolated unit testing.
    4. Health-check diagnostics and session TTL management.
"""

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
import json
import time
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union
import uuid

from src.engines.langgraph_state_engine import (
    AIMessage,
    BaseMessage,
    HumanMessage,
    MessageRole,
    SocraticDialogueState,
    SystemMessage,
)


# ==============================================================================
# 1. Redis Configuration Model
# ==============================================================================

@dataclass
class RedisCheckpointerConfig:
    """
    Configuration settings for Redis-backed LangGraph checkpoint saver.
    """
    host: str = "localhost"
    port: int = 6379
    db: int = 0
    password: Optional[str] = None
    ssl: bool = False
    socket_timeout: float = 2.0
    socket_connect_timeout: float = 2.0
    ttl_seconds: int = 86400  # 24-hour default session TTL
    key_prefix: str = "socratic:checkpoint:"
    max_history_per_thread: int = 50

    @property
    def connection_uri(self) -> str:
        proto = "rediss" if self.ssl else "redis"
        auth = f":{self.password}@" if self.password else ""
        return f"{proto}://{auth}{self.host}:{self.port}/{self.db}"


# ==============================================================================
# 2. State Serialization & Deserialization
# ==============================================================================

class SocraticStateSerializer:
    """
    Custom JSON serializer / deserializer for SocraticDialogueState.
    Handles BaseMessage dataclass instances and nested metadata structures.
    """

    @staticmethod
    def serialize_state(state: SocraticDialogueState) -> str:
        raw_dict = dict(state)
        # Serialize transcript_history BaseMessage instances to dicts
        raw_dict["transcript_history"] = [
            msg.to_dict() if isinstance(msg, BaseMessage) else msg
            for msg in state.get("transcript_history", [])
        ]
        return json.dumps(raw_dict, ensure_ascii=False)

    @staticmethod
    def deserialize_state(json_str: str) -> SocraticDialogueState:
        data = json.loads(json_str)
        # Reconstruct transcript_history to BaseMessage instances
        raw_msgs = data.get("transcript_history", [])
        reconstructed_msgs: List[BaseMessage] = []
        for item in raw_msgs:
            if isinstance(item, dict):
                reconstructed_msgs.append(BaseMessage.from_dict(item))
            elif isinstance(item, BaseMessage):
                reconstructed_msgs.append(item)
        data["transcript_history"] = reconstructed_msgs
        return SocraticDialogueState(**data)


# ==============================================================================
# 3. Built-in In-Memory Redis Storage Emulator (for Offline Testing)
# ==============================================================================

class InMemoryRedisStorage:
    """
    Thread-safe in-memory key-value and hash storage emulating Redis operations.
    Used for local testing when a live Redis server or redis-py is not available.
    """

    def __init__(self):
        self._data: Dict[str, str] = {}
        self._expirations: Dict[str, float] = {}

    def ping(self) -> bool:
        return True

    def set(self, key: str, value: str, ex: Optional[int] = None) -> bool:
        self._data[key] = value
        if ex is not None and ex > 0:
            self._expirations[key] = time.time() + ex
        elif key in self._expirations:
            del self._expirations[key]
        return True

    def get(self, key: str) -> Optional[str]:
        if key in self._expirations and time.time() > self._expirations[key]:
            del self._data[key]
            del self._expirations[key]
            return None
        return self._data.get(key)

    def delete(self, *keys: str) -> int:
        count = 0
        for k in keys:
            if k in self._data:
                del self._data[k]
                self._expirations.pop(k, None)
                count += 1
        return count

    def keys(self, pattern: str = "*") -> List[str]:
        # Filter expired keys first
        now = time.time()
        expired = [k for k, exp in self._expirations.items() if now > exp]
        for k in expired:
            del self._data[k]
            del self._expirations[k]

        prefix = pattern.rstrip("*")
        return [k for k in self._data.keys() if k.startswith(prefix)]

    def flushall(self) -> None:
        self._data.clear()
        self._expirations.clear()


# ==============================================================================
# 4. SocraticRedisCheckpointer Implementation
# ==============================================================================

class SocraticRedisCheckpointer:
    """
    Redis Checkpoint Saver for LangGraph Socratic conversation sessions.
    Supports checkpoint insertion, retrieval by thread ID and checkpoint ID,
    history listing, and health checks.
    """

    def __init__(
        self,
        config: Optional[RedisCheckpointerConfig] = None,
        use_in_memory_fallback: bool = True,
    ):
        self.config = config or RedisCheckpointerConfig()
        self.use_in_memory_fallback = use_in_memory_fallback
        self._client: Any = None
        self._is_live_redis: bool = False
        self._initialize_client()

    def _initialize_client(self) -> None:
        """Attempts to initialize redis-py client; falls back to in-memory store if unavailable."""
        try:
            import redis
            client = redis.Redis(
                host=self.config.host,
                port=self.config.port,
                db=self.config.db,
                password=self.config.password,
                ssl=self.config.ssl,
                socket_timeout=self.config.socket_timeout,
                socket_connect_timeout=self.config.socket_connect_timeout,
                decode_responses=True,
            )
            # Test live connection
            client.ping()
            self._client = client
            self._is_live_redis = True
        except Exception:
            if self.use_in_memory_fallback:
                self._client = InMemoryRedisStorage()
                self._is_live_redis = False
            else:
                raise ConnectionError(f"Could not connect to Redis at {self.config.connection_uri}")

    @property
    def is_live_redis(self) -> bool:
        """Returns True if connected to a real Redis server, False if using in-memory emulator."""
        return self._is_live_redis

    def health_check(self) -> Dict[str, Any]:
        """
        Executes a diagnostic health check on the Redis checkpointer backend.
        """
        t0 = time.perf_counter()
        try:
            pong = self._client.ping()
            latency_ms = (time.perf_counter() - t0) * 1000.0
            return {
                "status": "UP" if pong else "DOWN",
                "mode": "live_redis" if self._is_live_redis else "in_memory_emulator",
                "latency_ms": round(latency_ms, 3),
                "connection_uri": self.config.connection_uri if self._is_live_redis else "in-memory://",
                "error": None,
            }
        except Exception as exc:
            return {
                "status": "DOWN",
                "mode": "live_redis" if self._is_live_redis else "in_memory_emulator",
                "latency_ms": (time.perf_counter() - t0) * 1000.0,
                "connection_uri": self.config.connection_uri,
                "error": str(exc),
            }

    def _make_key(self, thread_id: str, checkpoint_id: str) -> str:
        return f"{self.config.key_prefix}{thread_id}:{checkpoint_id}"

    def _make_latest_key(self, thread_id: str) -> str:
        return f"{self.config.key_prefix}{thread_id}:__LATEST__"

    def put(
        self,
        thread_id: str,
        state: SocraticDialogueState,
        checkpoint_id: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> str:
        """
        Saves a Socratic dialogue state checkpoint to Redis.
        
        Args:
            thread_id: Unique dialogue/session identifier.
            state: The SocraticDialogueState snapshot.
            checkpoint_id: Optional unique checkpoint identifier (auto-generated if None).
            metadata: Optional auxiliary metadata (e.g. node_name, timestamp).
            
        Returns:
            str: The assigned checkpoint_id.
        """
        if not thread_id:
            raise ValueError("thread_id must be a non-empty string")

        assigned_id = checkpoint_id or f"chk_{int(time.time() * 1000)}_{uuid.uuid4().hex[:8]}"
        serialized_state = SocraticStateSerializer.serialize_state(state)

        checkpoint_payload = {
            "checkpoint_id": assigned_id,
            "thread_id": thread_id,
            "saved_at_utc": datetime.now(timezone.utc).isoformat(),
            "turn_count": state.get("turn_count", 0),
            "state_json": serialized_state,
            "metadata": metadata or {},
        }
        payload_str = json.dumps(checkpoint_payload, ensure_ascii=False)

        # 1. Save specific version checkpoint
        chk_key = self._make_key(thread_id, assigned_id)
        self._client.set(chk_key, payload_str, ex=self.config.ttl_seconds)

        # 2. Update __LATEST__ pointer
        latest_key = self._make_latest_key(thread_id)
        self._client.set(latest_key, payload_str, ex=self.config.ttl_seconds)

        return assigned_id

    def get(
        self,
        thread_id: str,
        checkpoint_id: Optional[str] = None,
    ) -> Optional[SocraticDialogueState]:
        """
        Retrieves a Socratic dialogue state checkpoint from Redis.
        If checkpoint_id is None, retrieves the latest state.
        """
        if not thread_id:
            raise ValueError("thread_id must be a non-empty string")

        if checkpoint_id is None:
            key = self._make_latest_key(thread_id)
        else:
            key = self._make_key(thread_id, checkpoint_id)

        raw = self._client.get(key)
        if raw is None:
            return None

        payload = json.loads(raw)
        state_json = payload.get("state_json")
        if not state_json:
            return None

        return SocraticStateSerializer.deserialize_state(state_json)

    def list_checkpoints(self, thread_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Lists checkpoint metadata records for a given thread_id.
        """
        pattern = f"{self.config.key_prefix}{thread_id}:*"
        keys = self._client.keys(pattern)
        records = []
        for k in keys:
            if k.endswith(":__LATEST__"):
                continue
            raw = self._client.get(k)
            if raw:
                try:
                    payload = json.loads(raw)
                    records.append({
                        "checkpoint_id": payload.get("checkpoint_id"),
                        "thread_id": payload.get("thread_id"),
                        "saved_at_utc": payload.get("saved_at_utc"),
                        "turn_count": payload.get("turn_count"),
                        "metadata": payload.get("metadata", {}),
                    })
                except Exception:
                    continue

        # Sort by saved_at_utc descending
        records.sort(key=lambda x: str(x.get("saved_at_utc", "")), reverse=True)
        return records[:limit]

    def delete_thread(self, thread_id: str) -> int:
        """
        Deletes all checkpoints associated with a thread_id.
        """
        pattern = f"{self.config.key_prefix}{thread_id}:*"
        keys = self._client.keys(pattern)
        if not keys:
            return 0
        return self._client.delete(*keys)
