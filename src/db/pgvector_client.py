"""
src/db/pgvector_client.py
========================
PostgreSQL pgvector client adapter for relational capability nodes and prerequisite checks.
"""

from typing import List


class PgVectorClientAdapter:
    """Adapter for relational joins and prerequisite validation."""

    def __init__(self, postgres_uri: str = "postgresql://localhost:5432/socratic"):
        self.postgres_uri = postgres_uri
        self.is_connected = False

    def connect(self) -> bool:
        self.is_connected = True
        return True

    def get_prerequisite_nodes(self, skill_node_id: str) -> List[str]:
        return []
