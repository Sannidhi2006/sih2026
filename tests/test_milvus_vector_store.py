"""
tests/test_milvus_vector_store.py
=================================
TASK-003 Vector-Store Verification Suite.

Tests:
  1. Curriculum Concept Node Schema & Pydantic Model Validation.
  2. 3072-Dimensionality & Non-Finite Vector Validation.
  3. Factory Integration from Poincaré Ball Vectors (Log_0 + 32-bit scalar norm extraction).
  4. Milvus Collection Schema Specification (TRD.md Section 2.3 exact field invariants).
  5. HNSW Index Parameters & Query Search Invariants.
  6. Vector Search Query Building & Boolean Filter Expressions.
  7. Hyperbolic Distance Reconstruction via Exp_0 Inverse Mapping.
  8. Columnar Data Preparation & Insertion Pipeline.
  9. Error Handling & Unconnected Store Protection.
  10. Mocked / Unit Store Search & Hit Unmarshalling.
"""

from unittest.mock import MagicMock, patch
import numpy as np
import pytest
from pymilvus import DataType

from src.db.milvus_tangent_store import (
    CONCEPT_COLLECTION_NAME,
    DEFAULT_HNSW_INDEX_PARAMS,
    DEFAULT_SEARCH_PARAMS,
    INDEX_TYPE_HNSW,
    METRIC_TYPE_COSINE,
    VECTOR_DIMENSION,
    ConceptNodeVectorRecord,
    MilvusTangentVectorStore,
    VectorSearchQuery,
    VectorSearchResult,
)
from src.hyperbolic.poincare_tangent_adapter import PoincareTangentAdapter


# ==============================================================================
# 1. ConceptNodeVectorRecord & Schema Validation
# ==============================================================================

class TestConceptNodeVectorRecord:
    def test_valid_record_creation(self):
        """Valid 3072-dimensional record is created and fields match."""
        vec = [0.001] * VECTOR_DIMENSION
        record = ConceptNodeVectorRecord(
            concept_id="concept_calculus_limits_01",
            tangent_vector=vec,
            scalar_norm=0.55,
            curriculum_id="curr_math_adv",
            bloom_level=3,
        )
        assert record.concept_id == "concept_calculus_limits_01"
        assert len(record.tangent_vector) == VECTOR_DIMENSION
        assert record.scalar_norm == 0.55
        assert record.curriculum_id == "curr_math_adv"
        assert record.bloom_level == 3

    def test_invalid_vector_dimension_rejected(self):
        """Vectors not matching VECTOR_DIMENSION (3072) must be rejected."""
        wrong_dim_vec = [0.1] * 128
        with pytest.raises(ValueError, match="tangent_vector dimension mismatch"):
            ConceptNodeVectorRecord(
                concept_id="c1",
                tangent_vector=wrong_dim_vec,
                scalar_norm=0.1,
                curriculum_id="curr1",
                bloom_level=1,
            )

    def test_non_finite_vector_rejected(self):
        """Vectors with NaN or Inf must be rejected."""
        nan_vec = [0.0] * VECTOR_DIMENSION
        nan_vec[10] = float("nan")
        with pytest.raises(ValueError, match="non-finite"):
            ConceptNodeVectorRecord(
                concept_id="c1",
                tangent_vector=nan_vec,
                scalar_norm=0.1,
                curriculum_id="curr1",
                bloom_level=1,
            )

        inf_vec = [0.0] * VECTOR_DIMENSION
        inf_vec[100] = float("inf")
        with pytest.raises(ValueError, match="non-finite"):
            ConceptNodeVectorRecord(
                concept_id="c1",
                tangent_vector=inf_vec,
                scalar_norm=0.1,
                curriculum_id="curr1",
                bloom_level=1,
            )

    def test_invalid_scalar_norm_and_bloom_level(self):
        """Scalar norms must be in [0, 1) and bloom_level in [1, 6]."""
        vec = [0.0] * VECTOR_DIMENSION
        with pytest.raises(ValueError):
            ConceptNodeVectorRecord(
                concept_id="c1",
                tangent_vector=vec,
                scalar_norm=1.05,  # >= 1.0 rejected
                curriculum_id="curr1",
                bloom_level=2,
            )

        with pytest.raises(ValueError):
            ConceptNodeVectorRecord(
                concept_id="c1",
                tangent_vector=vec,
                scalar_norm=0.5,
                curriculum_id="curr1",
                bloom_level=0,  # < 1 rejected
            )

        with pytest.raises(ValueError):
            ConceptNodeVectorRecord(
                concept_id="c1",
                tangent_vector=vec,
                scalar_norm=0.5,
                curriculum_id="curr1",
                bloom_level=7,  # > 6 rejected
            )


# ==============================================================================
# 2. Factory Integration from Poincaré Ball Vectors
# ==============================================================================

class TestPoincareFactoryIntegration:
    def test_from_poincare_vector_success(self):
        """Poincaré vector is transformed to Log_0 tangent vector with 32-bit scalar norm."""
        rng = np.random.default_rng(42)
        raw = rng.standard_normal(VECTOR_DIMENSION)
        target_norm = 0.60
        poincare_u = (raw / np.linalg.norm(raw)) * target_norm

        record = ConceptNodeVectorRecord.from_poincare_vector(
            concept_id="concept_linear_algebra_basis",
            poincare_vector=poincare_u,
            curriculum_id="curr_cs_linalg",
            bloom_level=4,
        )

        assert record.concept_id == "concept_linear_algebra_basis"
        assert len(record.tangent_vector) == VECTOR_DIMENSION
        np.testing.assert_allclose(record.scalar_norm, target_norm, atol=1e-6)

        # Check tangent vector norm == artanh(0.60)
        tangent_norm = np.linalg.norm(record.tangent_vector)
        expected_tangent_norm = np.arctanh(target_norm)
        np.testing.assert_allclose(tangent_norm, expected_tangent_norm, rtol=1e-12)

    def test_from_poincare_out_of_ball_rejected(self):
        """Poincaré vectors with norm >= 1.0 are rejected."""
        out_vec = np.ones(VECTOR_DIMENSION) * 0.1  # norm = sqrt(3072 * 0.01) = 5.54 > 1.0
        with pytest.raises(ValueError, match="outside the open Poincaré ball"):
            ConceptNodeVectorRecord.from_poincare_vector(
                concept_id="c_invalid",
                poincare_vector=out_vec,
                curriculum_id="curr1",
                bloom_level=1,
            )


# ==============================================================================
# 3. Milvus Schema Specification & Invariants (TRD.md Section 2.3)
# ==============================================================================

class TestMilvusSchemaAndIndexSpec:
    def test_schema_fields_match_trd_specification(self):
        """Verify collection schema field names, types, dimensions, and primary key."""
        schema = MilvusTangentVectorStore.build_schema()
        assert schema.description == "Milvus Hyperbolic Tangent Space Concept Collection"

        field_names = [f.name for f in schema.fields]
        expected_fields = ["concept_id", "tangent_vector", "scalar_norm", "curriculum_id", "bloom_level"]
        assert field_names == expected_fields

        # Inspect concept_id field
        f_id = next(f for f in schema.fields if f.name == "concept_id")
        assert f_id.dtype == DataType.VARCHAR
        assert f_id.is_primary is True
        assert f_id.params["max_length"] == 64

        # Inspect tangent_vector field
        f_vec = next(f for f in schema.fields if f.name == "tangent_vector")
        assert f_vec.dtype == DataType.FLOAT_VECTOR
        assert f_vec.params["dim"] == VECTOR_DIMENSION

        # Inspect scalar_norm field
        f_norm = next(f for f in schema.fields if f.name == "scalar_norm")
        assert f_norm.dtype == DataType.FLOAT

        # Inspect curriculum_id field
        f_curr = next(f for f in schema.fields if f.name == "curriculum_id")
        assert f_curr.dtype == DataType.VARCHAR
        assert f_curr.params["max_length"] == 64

        # Inspect bloom_level field
        f_bloom = next(f for f in schema.fields if f.name == "bloom_level")
        assert f_bloom.dtype == DataType.INT32

    def test_hnsw_index_params_match_trd_specification(self):
        """Verify HNSW index hyperparameters match TRD § 2.3 exactly."""
        params = MilvusTangentVectorStore.get_index_params()
        assert params["metric_type"] == METRIC_TYPE_COSINE
        assert params["index_type"] == INDEX_TYPE_HNSW
        assert params["params"]["M"] == 16
        assert params["params"]["efConstruction"] == 200


# ==============================================================================
# 4. Vector Search Query & Filter Expressions
# ==============================================================================

class TestVectorSearchQuery:
    def test_query_dimension_and_filter_expression(self):
        """Query builds boolean filter expressions properly."""
        q_vec = [0.0] * VECTOR_DIMENSION
        query = VectorSearchQuery(
            query_vector=q_vec,
            top_k=5,
            curriculum_id="math_stem_101",
            min_bloom_level=2,
            max_bloom_level=5,
            ef=128,
        )
        assert query.top_k == 5
        assert query.ef == 128
        expr = query.build_expr()
        assert 'curriculum_id == "math_stem_101"' in expr
        assert "bloom_level >= 2" in expr
        assert "bloom_level <= 5" in expr

    def test_query_without_filters(self):
        """Query with no filters returns None expression."""
        query = VectorSearchQuery(
            query_vector=[0.1] * VECTOR_DIMENSION,
            top_k=10,
        )
        assert query.build_expr() is None


# ==============================================================================
# 5. Hyperbolic Distance Computation Compatibility
# ==============================================================================

class TestHyperbolicDistanceComputation:
    def test_reconstruct_exact_hyperbolic_distance(self):
        """Reconstruct hyperbolic distance between two tangent vectors."""
        store = MilvusTangentVectorStore()
        adapter = PoincareTangentAdapter()

        # Origin vector in tangent space is zero
        z_tangent = np.zeros(VECTOR_DIMENSION)
        # Vector with norm 0.5 in Poincaré space -> artanh(0.5) in tangent space
        u_tangent = np.zeros(VECTOR_DIMENSION)
        u_tangent[0] = np.arctanh(0.5)

        dist = store.compute_hyperbolic_distance(z_tangent, u_tangent)
        expected_dist = 2.0 * np.arctanh(0.5)
        np.testing.assert_allclose(dist, expected_dist, rtol=1e-12)


# ==============================================================================
# 6. Store Operations & Columnar Serialization Unit Tests
# ==============================================================================

class TestStoreUnitOperations:
    def test_unconnected_store_raises_error(self):
        """Attempting operations on unconnected store raises ConnectionError / RuntimeError."""
        store = MilvusTangentVectorStore()
        with pytest.raises(ConnectionError, match="Milvus cluster connection not established"):
            store.init_collection()

        with pytest.raises(RuntimeError, match="Collection not initialized"):
            store.insert_records([
                ConceptNodeVectorRecord(
                    concept_id="c1",
                    tangent_vector=[0.0] * VECTOR_DIMENSION,
                    scalar_norm=0.1,
                    curriculum_id="curr1",
                    bloom_level=1,
                )
            ])

    def test_insert_columnar_preparation(self):
        """Verify data is formatted into 5 distinct columns matching schema."""
        store = MilvusTangentVectorStore()
        mock_collection = MagicMock()
        mock_mutation = MagicMock()
        mock_mutation.insert_count = 2
        mock_mutation.primary_keys = ["c1", "c2"]
        mock_collection.insert.return_value = mock_mutation

        store._collection = mock_collection
        store._is_connected = True

        r1 = ConceptNodeVectorRecord(
            concept_id="c1",
            tangent_vector=[0.1] * VECTOR_DIMENSION,
            scalar_norm=0.2,
            curriculum_id="curr1",
            bloom_level=2,
        )
        r2 = ConceptNodeVectorRecord(
            concept_id="c2",
            tangent_vector=[0.2] * VECTOR_DIMENSION,
            scalar_norm=0.4,
            curriculum_id="curr2",
            bloom_level=4,
        )

        res = store.insert_records([r1, r2])
        assert res["insert_count"] == 2
        assert res["primary_keys"] == ["c1", "c2"]

        # Check call args to collection.insert
        mock_collection.insert.assert_called_once()
        columnar_data = mock_collection.insert.call_args[0][0]
        assert len(columnar_data) == 5
        assert columnar_data[0] == ["c1", "c2"]  # concept_ids
        assert len(columnar_data[1]) == 2         # tangent_vectors
        assert columnar_data[2] == [0.2, 0.4]    # scalar_norms
        assert columnar_data[3] == ["curr1", "curr2"] # curriculum_ids
        assert columnar_data[4] == [2, 4]        # bloom_levels

    def test_search_results_unmarshalling(self):
        """Verify search query calls ANN search and maps hits to VectorSearchResult objects."""
        store = MilvusTangentVectorStore()
        mock_collection = MagicMock()

        # Mock hit entities
        mock_hit = MagicMock()
        mock_hit.score = 0.95
        mock_hit.entity.get.side_effect = lambda k: {
            "concept_id": "c1",
            "scalar_norm": 0.35,
            "curriculum_id": "math1",
            "bloom_level": 3,
        }.get(k)

        mock_collection.search.return_value = [[mock_hit]]
        store._collection = mock_collection
        store._is_connected = True

        query = VectorSearchQuery(
            query_vector=[0.0] * VECTOR_DIMENSION,
            top_k=1,
            curriculum_id="math1",
        )

        results = store.search_tangent_vectors(query)
        assert len(results) == 1
        assert results[0].concept_id == "c1"
        assert results[0].score == 0.95
        assert results[0].scalar_norm == 0.35
        assert results[0].curriculum_id == "math1"
        assert results[0].bloom_level == 3
