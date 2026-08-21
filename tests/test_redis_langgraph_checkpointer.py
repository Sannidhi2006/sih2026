"""
tests/test_redis_langgraph_checkpointer.py
==========================================
Comprehensive Test Suite for Redis-Backed LangGraph Checkpointer (TASK-3.1 / Prompt 5).
"""

import time
import pytest

from src.db.redis_langgraph_checkpointer import (
    InMemoryRedisStorage,
    RedisCheckpointerConfig,
    SocraticRedisCheckpointer,
    SocraticStateSerializer,
)
from src.engines.langgraph_state_engine import (
    AIMessage,
    BaseMessage,
    HumanMessage,
    MessageRole,
    SystemMessage,
    apply_state_update,
    create_initial_socratic_state,
)


# ==============================================================================
# 1. Configuration & URI Generation Tests
# ==============================================================================

class TestRedisCheckpointerConfig:
    def test_default_configuration(self):
        cfg = RedisCheckpointerConfig()
        assert cfg.host == "localhost"
        assert cfg.port == 6379
        assert cfg.db == 0
        assert cfg.ttl_seconds == 86400
        assert cfg.key_prefix == "socratic:checkpoint:"
        assert cfg.connection_uri == "redis://localhost:6379/0"

    def test_custom_ssl_and_authenticated_uri(self):
        cfg = RedisCheckpointerConfig(
            host="redis.internal.net",
            port=6380,
            db=2,
            password="auth_secret_password",
            ssl=True,
        )
        assert cfg.connection_uri == "rediss://:auth_secret_password@redis.internal.net:6380/2"


# ==============================================================================
# 2. State Serialization Tests
# ==============================================================================

class TestSocraticStateSerialization:
    def test_serialization_and_deserialization_roundtrip(self):
        state = create_initial_socratic_state("diag_100", "learner_001")
        h_msg = HumanMessage(content="Explain backpropagation in attention heads.", id="msg_h1")
        ai_msg = AIMessage(content="Attention computes softmax((Q K^T) / sqrt(d_k)) V.", id="msg_ai1")
        state["transcript_history"] = [h_msg, ai_msg]
        state["turn_count"] = 1
        state["pykt_competence_vector"] = {"multihead_attention": 0.82}
        state["evidence_vector_state"]["v1_questioning"]["depth"] = 0.75

        serialized_json = SocraticStateSerializer.serialize_state(state)
        assert isinstance(serialized_json, str)
        assert "multihead_attention" in serialized_json

        restored_state = SocraticStateSerializer.deserialize_state(serialized_json)
        assert restored_state["dialogue_id"] == "diag_100"
        assert restored_state["learner_id"] == "learner_001"
        assert restored_state["turn_count"] == 1
        assert len(restored_state["transcript_history"]) == 2
        assert isinstance(restored_state["transcript_history"][0], BaseMessage)
        assert restored_state["transcript_history"][0].id == "msg_h1"
        assert restored_state["transcript_history"][0].role == MessageRole.HUMAN
        assert restored_state["transcript_history"][1].id == "msg_ai1"
        assert restored_state["transcript_history"][1].role == MessageRole.AI
        assert restored_state["pykt_competence_vector"]["multihead_attention"] == 0.82
        assert restored_state["evidence_vector_state"]["v1_questioning"]["depth"] == 0.75


# ==============================================================================
# 3. In-Memory Storage Emulator Unit Tests
# ==============================================================================

class TestInMemoryRedisStorage:
    def test_basic_key_value_ops(self):
        storage = InMemoryRedisStorage()
        assert storage.ping() is True

        storage.set("k1", "val1")
        assert storage.get("k1") == "val1"
        assert storage.get("non_existent") is None

        storage.set("k2", "val2")
        assert len(storage.keys("k*")) == 2

        deleted = storage.delete("k1", "k2")
        assert deleted == 2
        assert storage.get("k1") is None

    def test_ttl_expiration_emulation(self):
        storage = InMemoryRedisStorage()
        storage.set("temp_k", "temp_v", ex=1)  # 1 second TTL
        assert storage.get("temp_k") == "temp_v"
        
        # Test expiration
        storage._expirations["temp_k"] = time.time() - 1.0  # Force expired
        assert storage.get("temp_k") is None


# ==============================================================================
# 4. SocraticRedisCheckpointer Unit Operations
# ==============================================================================

class TestSocraticRedisCheckpointerUnit:
    @pytest.fixture
    def checkpointer(self) -> SocraticRedisCheckpointer:
        cfg = RedisCheckpointerConfig(key_prefix="test:chk:")
        return SocraticRedisCheckpointer(config=cfg, use_in_memory_fallback=True)

    def test_put_and_get_latest_checkpoint(self, checkpointer: SocraticRedisCheckpointer):
        state = create_initial_socratic_state("session_alpha", "learner_42")
        state["turn_count"] = 3
        state["transcript_history"] = [
            HumanMessage(content="Query 1"),
            AIMessage(content="Response 1"),
        ]

        chk_id = checkpointer.put("session_alpha", state, metadata={"step": "tutor_node"})
        assert chk_id is not None

        # Retrieve latest
        retrieved_state = checkpointer.get("session_alpha")
        assert retrieved_state is not None
        assert retrieved_state["dialogue_id"] == "session_alpha"
        assert retrieved_state["turn_count"] == 3
        assert len(retrieved_state["transcript_history"]) == 2

    def test_put_and_get_specific_checkpoint_version(self, checkpointer: SocraticRedisCheckpointer):
        state_v1 = create_initial_socratic_state("session_beta", "learner_99")
        state_v1["turn_count"] = 1
        chk_id_v1 = checkpointer.put("session_beta", state_v1, checkpoint_id="chk_v1")

        state_v2 = apply_state_update(state_v1, {"turn_count": 1, "pykt_competence_vector": {"topic_a": 0.9}})
        chk_id_v2 = checkpointer.put("session_beta", state_v2, checkpoint_id="chk_v2")

        # Specific version retrieval
        v1 = checkpointer.get("session_beta", checkpoint_id="chk_v1")
        assert v1 is not None
        assert v1["turn_count"] == 1

        v2 = checkpointer.get("session_beta", checkpoint_id="chk_v2")
        assert v2 is not None
        assert v2["turn_count"] == 2
        assert v2["pykt_competence_vector"]["topic_a"] == 0.9

        # Latest should match v2
        latest = checkpointer.get("session_beta")
        assert latest["turn_count"] == 2

    def test_list_checkpoints_and_delete_thread(self, checkpointer: SocraticRedisCheckpointer):
        state = create_initial_socratic_state("session_gamma", "learner_7")
        checkpointer.put("session_gamma", state, checkpoint_id="chk_01")
        checkpointer.put("session_gamma", state, checkpoint_id="chk_02")
        checkpointer.put("session_gamma", state, checkpoint_id="chk_03")

        chk_list = checkpointer.list_checkpoints("session_gamma", limit=10)
        assert len(chk_list) == 3
        assert {c["checkpoint_id"] for c in chk_list} == {"chk_01", "chk_02", "chk_03"}

        deleted_count = checkpointer.delete_thread("session_gamma")
        assert deleted_count >= 3
        assert checkpointer.get("session_gamma") is None
        assert len(checkpointer.list_checkpoints("session_gamma")) == 0

    def test_health_check_status(self, checkpointer: SocraticRedisCheckpointer):
        health = checkpointer.health_check()
        assert health["status"] == "UP"
        assert health["latency_ms"] >= 0.0
        assert health["error"] is None
        assert health["mode"] in ("live_redis", "in_memory_emulator")

    def test_invalid_parameters_raise_error(self, checkpointer: SocraticRedisCheckpointer):
        state = create_initial_socratic_state("diag_err", "learner_err")
        with pytest.raises(ValueError, match="thread_id must be a non-empty string"):
            checkpointer.put("", state)

        with pytest.raises(ValueError, match="thread_id must be a non-empty string"):
            checkpointer.get("")


# ==============================================================================
# 5. Live Redis Integration Test (Skipped if Live Server is Unavailable)
# ==============================================================================

def is_live_redis_server_available() -> bool:
    try:
        import redis
        client = redis.Redis(host="localhost", port=6379, db=0, socket_timeout=0.5)
        return client.ping()
    except Exception:
        return False


class TestLiveRedisIntegration:
    @pytest.mark.skipif(
        not is_live_redis_server_available(),
        reason="Live Redis server not available on localhost:6379",
    )
    def test_live_redis_checkpoint_roundtrip(self):
        cfg = RedisCheckpointerConfig(host="localhost", port=6379, db=15, key_prefix="ci:test:chk:")
        checkpointer = SocraticRedisCheckpointer(config=cfg, use_in_memory_fallback=False)
        assert checkpointer.is_live_redis is True

        state = create_initial_socratic_state("live_session_01", "live_learner")
        state["transcript_history"] = [HumanMessage(content="Live Redis Test Question")]
        chk_id = checkpointer.put("live_session_01", state)

        restored = checkpointer.get("live_session_01")
        assert restored is not None
        assert restored["dialogue_id"] == "live_session_01"
        assert restored["transcript_history"][0].content == "Live Redis Test Question"

        # Cleanup
        checkpointer.delete_thread("live_session_01")
