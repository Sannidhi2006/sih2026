"""
src/db/milvus_tangent_store.py
==============================
Enterprise Milvus Vector Database Store & Hyperbolic Tangent Space Integration (TASK-003).

Architectural Reference:
    - TRD.md Section 2.3: Milvus Vector Index Configuration & Hyperbolic Projection Math
    - PRD.md Feature 3: Milvus Vector Database & Hyperbolic Tangent Space Projection Layer
    - Roadmap.md Deliverable D1.2: Milvus Vector Store & Hyperbolic Projection Preprocessing

Schema Specification:
    Collection: concept_embeddings
    Fields:
      - concept_id: VARCHAR(64), Primary Key
      - tangent_vector: FLOAT_VECTOR(dim=3072)
      - scalar_norm: FLOAT (32-bit float Euclidean norm ||u||)
      - curriculum_id: VARCHAR(64)
      - bloom_level: INT32
    Index:
      - Index Type: HNSW
      - Metric Type: COSINE
      - Hyperparameters: {"M": 16, "efConstruction": 200}
      - Query Search Params: {"metric_type": "COSINE", "params": {"ef": 64}}
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Union
import numpy as np

from pymilvus import (
    Collection,
    CollectionSchema,
    DataType,
    FieldSchema,
    connections,
    utility,
)

from src.hyperbolic.poincare_tangent_adapter import (
    PoincareTangentAdapter,
    log0_project,
)

# Constants conforming strictly to TRD.md Section 2.3
CONCEPT_COLLECTION_NAME: str = "concept_embeddings"
VECTOR_DIMENSION: int = 3072
MAX_ID_LENGTH: int = 64
METRIC_TYPE_COSINE: str = "COSINE"
INDEX_TYPE_HNSW: str = "HNSW"

DEFAULT_HNSW_INDEX_PARAMS: Dict[str, Any] = {
    "metric_type": METRIC_TYPE_COSINE,
    "index_type": INDEX_TYPE_HNSW,
    "params": {"M": 16, "efConstruction": 200},
}

DEFAULT_SEARCH_PARAMS: Dict[str, Any] = {
    "metric_type": METRIC_TYPE_COSINE,
    "params": {"ef": 64},
}


@dataclass
class ConceptNodeVectorRecord:
    """
    Curriculum Concept Node Schema for Milvus Hyperbolic Vector Indexing.
    """
    concept_id: str
    tangent_vector: List[float]
    scalar_norm: float
    curriculum_id: str
    bloom_level: int

    def __post_init__(self) -> None:
        # Validate concept_id
        if not self.concept_id or len(self.concept_id) > MAX_ID_LENGTH:
            raise ValueError(f"concept_id must be non-empty and <= {MAX_ID_LENGTH} characters, got '{self.concept_id}'")

        # Validate curriculum_id
        if not self.curriculum_id or len(self.curriculum_id) > MAX_ID_LENGTH:
            raise ValueError(f"curriculum_id must be non-empty and <= {MAX_ID_LENGTH} characters, got '{self.curriculum_id}'")

        # Validate bloom_level
        if not (1 <= self.bloom_level <= 6):
            raise ValueError(f"bloom_level must be between 1 and 6 inclusive, got {self.bloom_level}")

        # Validate scalar_norm
        if not (0.0 <= self.scalar_norm < 1.0):
            raise ValueError(f"scalar_norm must be in [0.0, 1.0) for open Poincaré ball, got {self.scalar_norm}")

        # Validate tangent_vector dimension and finiteness
        if len(self.tangent_vector) != VECTOR_DIMENSION:
            raise ValueError(f"tangent_vector dimension mismatch: expected {VECTOR_DIMENSION}, got {len(self.tangent_vector)}")

        arr = np.asarray(self.tangent_vector, dtype=np.float64)
        if not np.all(np.isfinite(arr)):
            raise ValueError("tangent_vector contains non-finite values (NaN, +Inf, or -Inf)")

    @classmethod
    def from_poincare_vector(
        cls,
        concept_id: str,
        poincare_vector: Union[np.ndarray, Sequence[float]],
        curriculum_id: str,
        bloom_level: int,
        adapter: Optional[PoincareTangentAdapter] = None,
    ) -> "ConceptNodeVectorRecord":
        """
        Factory creating a ConceptNodeVectorRecord directly from a Poincaré ball vector u (||u|| < 1).
        Applies Log_0 tangent projection and extracts the 32-bit scalar norm.
        """
        arr = np.asarray(poincare_vector, dtype=np.float64)
        if arr.ndim != 1 or arr.shape[0] != VECTOR_DIMENSION:
            raise ValueError(f"poincare_vector must be a 1D vector of dimension {VECTOR_DIMENSION}, got shape {arr.shape}")

        if not np.all(np.isfinite(arr)):
            raise ValueError("poincare_vector contains non-finite values (NaN or Inf)")

        norm_u = float(np.linalg.norm(arr))
        if norm_u >= 1.0:
            raise ValueError(f"poincare_vector norm ||u|| = {norm_u:.10f} >= 1.0 is outside the open Poincaré ball")

        # Project using Log0 tangent adapter
        local_adapter = adapter or PoincareTangentAdapter()
        tangent_arr = local_adapter.log0(arr)

        return cls(
            concept_id=concept_id,
            tangent_vector=tangent_arr.tolist(),
            scalar_norm=float(np.float32(norm_u)),  # 32-bit scalar norm per TRD § 2.3
            curriculum_id=curriculum_id,
            bloom_level=bloom_level,
        )


@dataclass
class VectorSearchQuery:
    """
    Query parameters for semantic tangent vector retrieval.
    """
    query_vector: List[float]
    top_k: int = 10
    curriculum_id: Optional[str] = None
    min_bloom_level: Optional[int] = None
    max_bloom_level: Optional[int] = None
    ef: int = 64

    def __post_init__(self) -> None:
        if len(self.query_vector) != VECTOR_DIMENSION:
            raise ValueError(f"query_vector dimension mismatch: expected {VECTOR_DIMENSION}, got {len(self.query_vector)}")
        arr = np.asarray(self.query_vector, dtype=np.float64)
        if not np.all(np.isfinite(arr)):
            raise ValueError("query_vector contains non-finite values")
        if self.top_k < 1 or self.top_k > 1000:
            raise ValueError(f"top_k must be between 1 and 1000, got {self.top_k}")
        if self.ef < 1:
            raise ValueError(f"ef must be >= 1, got {self.ef}")
        if self.min_bloom_level is not None and not (1 <= self.min_bloom_level <= 6):
            raise ValueError(f"min_bloom_level must be in [1, 6], got {self.min_bloom_level}")
        if self.max_bloom_level is not None and not (1 <= self.max_bloom_level <= 6):
            raise ValueError(f"max_bloom_level must be in [1, 6], got {self.max_bloom_level}")

    def build_expr(self) -> Optional[str]:
        """Builds a Milvus boolean filter expression from query constraints."""
        clauses = []
        if self.curriculum_id:
            clauses.append(f'curriculum_id == "{self.curriculum_id}"')
        if self.min_bloom_level is not None:
            clauses.append(f"bloom_level >= {self.min_bloom_level}")
        if self.max_bloom_level is not None:
            clauses.append(f"bloom_level <= {self.max_bloom_level}")
        return " and ".join(clauses) if clauses else None


@dataclass
class VectorSearchResult:
    """
    Result item returned from Milvus tangent vector search.
    """
    concept_id: str
    score: float
    scalar_norm: float
    curriculum_id: str
    bloom_level: int
    exact_hyperbolic_distance: Optional[float] = None


class MilvusTangentVectorStore:
    """
    Milvus Client Integration Layer managing concept embeddings and tangent space HNSW indices.
    """

    def __init__(
        self,
        collection_name: str = CONCEPT_COLLECTION_NAME,
        alias: str = "default",
        adapter: Optional[PoincareTangentAdapter] = None,
        use_in_memory_fallback: bool = False,
    ):
        self.collection_name = collection_name
        self.alias = alias
        self.adapter = adapter or PoincareTangentAdapter()
        self.use_in_memory_fallback = use_in_memory_fallback
        self._collection: Optional[Collection] = None
        self._is_connected: bool = use_in_memory_fallback
        self._memory_records: Dict[str, ConceptNodeVectorRecord] = {}

    @staticmethod
    def build_schema() -> CollectionSchema:
        """
        Constructs the authoritative Milvus CollectionSchema per TRD.md Section 2.3.
        """
        fields = [
            FieldSchema(
                name="concept_id",
                dtype=DataType.VARCHAR,
                max_length=MAX_ID_LENGTH,
                is_primary=True,
                description="Unique concept node primary key",
            ),
            FieldSchema(
                name="tangent_vector",
                dtype=DataType.FLOAT_VECTOR,
                dim=VECTOR_DIMENSION,
                description="3072-dimensional Log_0 tangent projection vector",
            ),
            FieldSchema(
                name="scalar_norm",
                dtype=DataType.FLOAT,
                description="32-bit scalar norm ||u|| in open Poincaré ball",
            ),
            FieldSchema(
                name="curriculum_id",
                dtype=DataType.VARCHAR,
                max_length=MAX_ID_LENGTH,
                description="Curriculum domain identifier",
            ),
            FieldSchema(
                name="bloom_level",
                dtype=DataType.INT32,
                description="Bloom cognitive hierarchy level",
            ),
        ]
        return CollectionSchema(
            fields=fields,
            description="Milvus Hyperbolic Tangent Space Concept Collection",
            enable_dynamic_field=False,
        )

    @staticmethod
    def get_index_params() -> Dict[str, Any]:
        """
        Returns HNSW index parameters conforming to TRD.md Section 2.3.
        """
        return DEFAULT_HNSW_INDEX_PARAMS.copy()

    def connect(
        self,
        host: str = "localhost",
        port: str = "19530",
        uri: Optional[str] = None,
        **kwargs: Any,
    ) -> bool:
        """
        Establishes connection to the Milvus cluster.
        """
        try:
            if uri:
                connections.connect(alias=self.alias, uri=uri, **kwargs)
            else:
                connections.connect(alias=self.alias, host=host, port=port, **kwargs)
            self._is_connected = True
            return True
        except Exception as e:
            self._is_connected = False
            raise ConnectionError(f"Failed to connect to Milvus cluster at {uri or f'{host}:{port}'}: {e}") from e

    def disconnect(self) -> None:
        """Closes the Milvus connection."""
        if self._is_connected:
            try:
                connections.disconnect(self.alias)
            finally:
                self._is_connected = False
                self._collection = None

    def is_connected(self) -> bool:
        return self._is_connected

    def init_collection(self, recreate: bool = False) -> Optional[Collection]:
        """
        Initializes or loads the concept_embeddings Collection and creates the HNSW index.
        """
        if self.use_in_memory_fallback:
            self._is_connected = True
            return None

        if not self._is_connected:
            raise ConnectionError("Milvus cluster connection not established. Call connect() first.")

        if recreate and utility.has_collection(self.collection_name, using=self.alias):
            utility.drop_collection(self.collection_name, using=self.alias)

        if not utility.has_collection(self.collection_name, using=self.alias):
            schema = self.build_schema()
            collection = Collection(
                name=self.collection_name,
                schema=schema,
                using=self.alias,
            )
            # Create HNSW index over tangent_vector
            collection.create_index(
                field_name="tangent_vector",
                index_params=self.get_index_params(),
            )
        else:
            collection = Collection(name=self.collection_name, using=self.alias)

        collection.load()
        self._collection = collection
        return collection

    def insert_records(self, records: Sequence[ConceptNodeVectorRecord]) -> Dict[str, Any]:
        """
        Inserts concept records into the Milvus collection in columnar format.
        """
        if not records:
            return {"insert_count": 0, "primary_keys": []}

        if self.use_in_memory_fallback:
            for r in records:
                self._memory_records[r.concept_id] = r
            return {
                "insert_count": len(records),
                "primary_keys": [r.concept_id for r in records],
            }

        if self._collection is None:
            raise RuntimeError("Collection not initialized. Call init_collection() first.")

        # Prepare columnar data
        concept_ids = [r.concept_id for r in records]
        tangent_vectors = [r.tangent_vector for r in records]
        scalar_norms = [r.scalar_norm for r in records]
        curriculum_ids = [r.curriculum_id for r in records]
        bloom_levels = [r.bloom_level for r in records]

        columnar_data = [
            concept_ids,
            tangent_vectors,
            scalar_norms,
            curriculum_ids,
            bloom_levels,
        ]

        mutation_result = self._collection.insert(columnar_data)
        self._collection.flush()
        return {
            "insert_count": mutation_result.insert_count,
            "primary_keys": mutation_result.primary_keys,
        }

    def search_tangent_vectors(self, query: VectorSearchQuery) -> List[VectorSearchResult]:
        """
        Executes HNSW similarity search over tangent vectors with optional metadata filtering.
        """
        if self.use_in_memory_fallback:
            matched_records: List[VectorSearchResult] = []
            q_vec = np.asarray(query.query_vector, dtype=np.float64)
            q_norm = float(np.linalg.norm(q_vec))
            for r in self._memory_records.values():
                if query.curriculum_id and r.curriculum_id != query.curriculum_id:
                    continue
                if query.min_bloom_level is not None and r.bloom_level < query.min_bloom_level:
                    continue
                if query.max_bloom_level is not None and r.bloom_level > query.max_bloom_level:
                    continue
                
                t_vec = np.asarray(r.tangent_vector, dtype=np.float64)
                t_norm = float(np.linalg.norm(t_vec))
                if q_norm > 0 and t_norm > 0:
                    cosine_sim = float(np.dot(q_vec, t_vec) / (q_norm * t_norm))
                else:
                    cosine_sim = 1.0 if (q_norm == 0 and t_norm == 0) else 0.0

                hyp_dist = self.compute_hyperbolic_distance(q_vec, t_vec)
                matched_records.append(
                    VectorSearchResult(
                        concept_id=r.concept_id,
                        score=cosine_sim,
                        scalar_norm=r.scalar_norm,
                        curriculum_id=r.curriculum_id,
                        bloom_level=r.bloom_level,
                        exact_hyperbolic_distance=hyp_dist,
                    )
                )
            matched_records.sort(key=lambda x: x.score, reverse=True)
            return matched_records[:query.top_k]

        if self._collection is None:
            raise RuntimeError("Collection not initialized. Call init_collection() first.")

        search_params = {
            "metric_type": METRIC_TYPE_COSINE,
            "params": {"ef": query.ef},
        }

        results = self._collection.search(
            data=[query.query_vector],
            anns_field="tangent_vector",
            param=search_params,
            limit=query.top_k,
            expr=query.build_expr(),
            output_fields=["concept_id", "scalar_norm", "curriculum_id", "bloom_level"],
        )

        search_results: List[VectorSearchResult] = []
        if results and len(results) > 0:
            for hit in results[0]:
                search_results.append(
                    VectorSearchResult(
                        concept_id=hit.entity.get("concept_id"),
                        score=float(hit.score),
                        scalar_norm=float(hit.entity.get("scalar_norm")),
                        curriculum_id=hit.entity.get("curriculum_id"),
                        bloom_level=int(hit.entity.get("bloom_level")),
                    )
                )

        return search_results

    def compute_hyperbolic_distance(
        self,
        u_tangent: Union[np.ndarray, Sequence[float]],
        w_tangent: Union[np.ndarray, Sequence[float]],
    ) -> float:
        """
        Reconstructs exact hyperbolic distance d_B(u, w) from tangent vectors using Exp_0 inverse map.
        """
        u_arr = np.asarray(u_tangent, dtype=np.float64)
        w_arr = np.asarray(w_tangent, dtype=np.float64)

        u_poincare = self.adapter.exp0(u_arr)
        w_poincare = self.adapter.exp0(w_arr)

        return float(self.adapter.exact_poincare_distance(u_poincare, w_poincare))
