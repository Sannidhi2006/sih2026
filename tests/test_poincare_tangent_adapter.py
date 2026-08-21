"""
tests/test_poincare_tangent_adapter.py
======================================
Focused Pytest Suite for Continuous-to-Tangent Poincaré Ball Origin Logarithmic Mapping (TASK-003).

Covers:
  1. Normal 1D vectors (norm scaling, directional collinearity, artanh precision).
  2. Zero vectors (1D and 2D batched zero vectors, no division-by-zero, no NaNs).
  3. Batched 2D vectors (heterogeneous batches, batch-vs-single equality, shape preservation).
  4. Non-finite values (NaN, +Inf, -Inf, empty inputs).
  5. Boundary & out-of-ball vectors (||u|| == 1.0, ||u|| > 1.0, single & batched rejection).
  6. High and varying dimensions (1D, 2D, 3D, 768D, 1536D, 3072D).
  7. Extreme boundary numerical stability (||u|| -> 1.0 - 1e-15 in float64).
  8. Exp_0 inverse mapping and round-trip consistency (Exp_0(Log_0(u)) == u).
  9. Precision and dtype guarantees (strict float64 preservation).
"""

import math
import numpy as np
import pytest

from src.hyperbolic.poincare_tangent_adapter import (
    PoincareTangentAdapter,
    log0_project,
    exp0_project,
)


@pytest.fixture
def adapter():
    """Default PoincareTangentAdapter instance."""
    return PoincareTangentAdapter()


# ==============================================================================
# 1. Normal Vectors Tests
# ==============================================================================

class TestNormalVectors:
    def test_single_vector_log0_math(self, adapter):
        """Verify Log_0(u) = artanh(||u||) * u / ||u|| for 1D vector."""
        u = np.array([0.3, 0.4], dtype=np.float64)  # ||u|| = 0.5
        norm_u = np.linalg.norm(u)
        expected_scale = math.atanh(norm_u) / norm_u
        expected = u * expected_scale

        result = adapter.log0(u)

        assert result.shape == (2,)
        assert result.dtype == np.float64
        np.testing.assert_allclose(result, expected, rtol=1e-14, atol=1e-14)
        np.testing.assert_allclose(np.linalg.norm(result), math.atanh(0.5), rtol=1e-14)

    def test_collinearity_preserved(self, adapter):
        """Log_0(u) must point in the exact same direction as u."""
        u = np.array([0.123, -0.456, 0.789], dtype=np.float64)
        u = u / (np.linalg.norm(u) * 1.5)  # Scale strictly inside unit ball
        result = adapter.log0(u)

        u_dir = u / np.linalg.norm(u)
        res_dir = result / np.linalg.norm(result)
        np.testing.assert_allclose(u_dir, res_dir, rtol=1e-14, atol=1e-14)

    def test_python_list_input_and_dtype_promotion(self, adapter):
        """Accepts Python float/int lists and produces float64 outputs."""
        u_list = [0.1, 0.2, 0.3]
        result = adapter.log0(u_list)
        assert isinstance(result, np.ndarray)
        assert result.dtype == np.float64
        assert result.shape == (3,)

    def test_convenience_function(self):
        """Test module-level convenience function log0_project."""
        u = np.array([0.2, 0.3, 0.4])
        res1 = log0_project(u)
        adapter = PoincareTangentAdapter()
        res2 = adapter.log0(u)
        np.testing.assert_array_equal(res1, res2)


# ==============================================================================
# 2. Zero Vectors Tests
# ==============================================================================

class TestZeroVectors:
    def test_exact_zero_1d(self, adapter):
        """Log_0(0) must return exact zeros without NaN or division-by-zero warnings."""
        u = np.zeros(5, dtype=np.float64)
        result = adapter.log0(u)

        assert result.shape == (5,)
        assert result.dtype == np.float64
        assert not np.isnan(result).any()
        assert not np.isinf(result).any()
        np.testing.assert_array_equal(result, np.zeros(5, dtype=np.float64))

    def test_batched_zero_vectors(self, adapter):
        """Batch of zero vectors returns batch of zero vectors."""
        batch = np.zeros((10, 4), dtype=np.float64)
        result = adapter.log0(batch)

        assert result.shape == (10, 4)
        assert result.dtype == np.float64
        assert not np.isnan(result).any()
        np.testing.assert_array_equal(result, np.zeros((10, 4), dtype=np.float64))


# ==============================================================================
# 3. Batched Inputs (2D) Tests
# ==============================================================================

class TestBatchedVectors:
    def test_batched_2d_shape_and_values(self, adapter):
        """Verify 2D batched input shape (N, D) preservation and independent row computation."""
        rng = np.random.default_rng(42)
        raw = rng.standard_normal((20, 16))
        # Normalize each row to have norm between 0.05 and 0.95
        norms = rng.uniform(0.05, 0.95, size=(20, 1))
        batch = (raw / np.linalg.norm(raw, axis=-1, keepdims=True)) * norms

        batched_result = adapter.log0(batch)

        assert batched_result.shape == (20, 16)
        assert batched_result.dtype == np.float64

        # Compare each row with single 1D evaluation
        for i in range(20):
            single_result = adapter.log0(batch[i])
            np.testing.assert_allclose(batched_result[i], single_result, rtol=1e-14, atol=1e-14)

    def test_mixed_batch_including_zeros(self, adapter):
        """Batch containing both zero vectors and non-zero vectors."""
        batch = np.array([
            [0.0, 0.0, 0.0],
            [0.2, 0.2, 0.2],
            [0.0, 0.0, 0.0],
            [0.5, -0.4, 0.1],
        ], dtype=np.float64)

        result = adapter.log0(batch)
        assert result.shape == (4, 3)

        # Row 0 and 2 should be exact zeros
        np.testing.assert_array_equal(result[0], np.zeros(3))
        np.testing.assert_array_equal(result[2], np.zeros(3))

        # Row 1 and 3 should match single calls
        np.testing.assert_allclose(result[1], adapter.log0(batch[1]), rtol=1e-14)
        np.testing.assert_allclose(result[3], adapter.log0(batch[3]), rtol=1e-14)


# ==============================================================================
# 4. Non-Finite and Invalid Inputs Tests
# ==============================================================================

class TestInvalidAndNonFiniteInputs:
    def test_nan_in_1d_vector(self, adapter):
        """Vector containing NaN must raise ValueError."""
        u = np.array([0.2, np.nan, 0.3])
        with pytest.raises(ValueError, match="non-finite"):
            adapter.log0(u)

    def test_inf_in_1d_vector(self, adapter):
        """Vector containing +Inf or -Inf must raise ValueError."""
        u_pos = np.array([0.2, np.inf, 0.3])
        with pytest.raises(ValueError, match="non-finite"):
            adapter.log0(u_pos)

        u_neg = np.array([-np.inf, 0.1, 0.3])
        with pytest.raises(ValueError, match="non-finite"):
            adapter.log0(u_neg)

    def test_nan_in_batched_input(self, adapter):
        """Batch containing a single NaN in any row must raise ValueError."""
        batch = np.array([
            [0.1, 0.2],
            [0.3, np.nan],
            [0.4, 0.5]
        ])
        with pytest.raises(ValueError, match="non-finite"):
            adapter.log0(batch)

    def test_empty_or_scalar_input(self, adapter):
        """Empty or 0D scalar inputs must raise ValueError."""
        with pytest.raises(ValueError, match="cannot be empty or scalar"):
            adapter.log0([])

        with pytest.raises(ValueError, match="cannot be empty or scalar"):
            adapter.log0(np.array([]))

        with pytest.raises(ValueError, match="cannot be empty or scalar"):
            adapter.log0(np.float64(0.5))

    def test_higher_dimensional_input(self, adapter):
        """3D or higher arrays must raise ValueError."""
        arr_3d = np.zeros((2, 3, 4))
        with pytest.raises(ValueError, match="only 1D vectors .* and 2D batched vectors .* are supported"):
            adapter.log0(arr_3d)


# ==============================================================================
# 5. Boundary and Out-of-Ball Rejection Tests
# ==============================================================================

class TestBoundaryAndOutOfBall:
    def test_unit_sphere_boundary_rejected(self, adapter):
        """||u|| == 1.0 is on the boundary and must be strictly rejected."""
        u_boundary_1 = np.array([1.0, 0.0, 0.0], dtype=np.float64)
        with pytest.raises(ValueError, match="outside the open Poincaré ball"):
            adapter.log0(u_boundary_1)

        u_boundary_diag = np.array([1.0 / math.sqrt(3), 1.0 / math.sqrt(3), 1.0 / math.sqrt(3)], dtype=np.float64)
        with pytest.raises(ValueError, match="outside the open Poincaré ball"):
            adapter.log0(u_boundary_diag)

    def test_outside_ball_rejected(self, adapter):
        """||u|| > 1.0 must be rejected."""
        u_out = np.array([0.8, 0.8], dtype=np.float64)  # norm ~ 1.131
        with pytest.raises(ValueError, match="outside the open Poincaré ball"):
            adapter.log0(u_out)

        u_huge = np.array([100.0, -50.0])
        with pytest.raises(ValueError, match="outside the open Poincaré ball"):
            adapter.log0(u_huge)

    def test_batched_out_of_ball_rejected(self, adapter):
        """If any vector in a batch violates ||u|| < 1, reject the batch."""
        batch = np.array([
            [0.2, 0.3],
            [0.7, 0.8],  # norm ~ 1.063 -> violates ||u|| < 1
            [0.1, 0.1]
        ])
        with pytest.raises(ValueError, match="outside the open Poincaré ball"):
            adapter.log0(batch)


# ==============================================================================
# 6. High Dimension and Standard Embedding Size Tests
# ==============================================================================

class TestDimensions:
    @pytest.mark.parametrize("dim", [1, 2, 3, 64, 768, 1536, 3072])
    def test_varying_dimensions(self, adapter, dim):
        """Test arbitrary dimensions including standard LLM/Milvus 3072-dim embeddings."""
        rng = np.random.default_rng(dim)
        raw = rng.standard_normal(dim)
        u = (raw / np.linalg.norm(raw)) * 0.75  # norm = 0.75

        result = adapter.log0(u)
        assert result.shape == (dim,)
        assert result.dtype == np.float64
        assert np.isfinite(result).all()

        expected_norm = math.atanh(0.75)
        np.testing.assert_allclose(np.linalg.norm(result), expected_norm, rtol=1e-13)


# ==============================================================================
# 7. Numerical Stability Near the Boundary Tests
# ==============================================================================

class TestBoundaryNumericalStability:
    @pytest.mark.parametrize("distance_to_boundary", [1e-3, 1e-6, 1e-10, 1e-14, 1e-15])
    def test_near_boundary_vectors(self, adapter, distance_to_boundary):
        """Verify numerical stability in float64 as ||u|| approaches 1.0 - epsilon."""
        target_norm = 1.0 - distance_to_boundary
        u = np.array([target_norm, 0.0, 0.0], dtype=np.float64)

        result = adapter.log0(u)
        assert np.isfinite(result).all()
        assert not np.isnan(result).any()

        expected_val = math.atanh(target_norm)
        np.testing.assert_allclose(result[0], expected_val, rtol=1e-12)
        assert result[1] == 0.0
        assert result[2] == 0.0


# ==============================================================================
# 8. Inverse Mapping (Exp_0) and Round-Trip Consistency
# ==============================================================================

class TestRoundTripMapping:
    def test_log0_exp0_roundtrip(self, adapter):
        """Exp_0(Log_0(u)) == u for valid vectors."""
        rng = np.random.default_rng(999)
        raw = rng.standard_normal((15, 8))
        target_norms = rng.uniform(0.01, 0.99, size=(15, 1))
        u_batch = (raw / np.linalg.norm(raw, axis=-1, keepdims=True)) * target_norms

        tangent_v = adapter.log0(u_batch)
        reconstructed_u = adapter.exp0(tangent_v)

        assert reconstructed_u.shape == u_batch.shape
        assert reconstructed_u.dtype == np.float64
        np.testing.assert_allclose(reconstructed_u, u_batch, rtol=1e-14, atol=1e-14)

    def test_exp0_convenience_function(self):
        """Test exp0_project module-level function."""
        v = np.array([1.5, -2.0, 0.5])
        u = exp0_project(v)
        assert np.linalg.norm(u) < 1.0
        assert u.shape == (3,)


# ==============================================================================
# 9. Exact Poincaré Distance Calculations
# ==============================================================================

class TestPoincareDistance:
    def test_distance_from_origin(self, adapter):
        """d_B(0, u) = 2 * artanh(||u||) = 2 * ||Log_0(u)||."""
        u = np.array([0.3, 0.4], dtype=np.float64)  # ||u|| = 0.5
        zero = np.zeros(2, dtype=np.float64)

        dist = adapter.exact_poincare_distance(zero, u)
        expected_dist = 2.0 * math.atanh(0.5)

        np.testing.assert_allclose(dist, expected_dist, rtol=1e-14)

    def test_distance_symmetry_and_identity(self, adapter):
        """d_B(u, u) == 0 and d_B(u, w) == d_B(w, u)."""
        u = np.array([0.2, -0.3, 0.4])
        w = np.array([-0.1, 0.5, 0.2])

        dist_self = adapter.exact_poincare_distance(u, u)
        np.testing.assert_allclose(dist_self, 0.0, atol=1e-14)

        dist_uw = adapter.exact_poincare_distance(u, w)
        dist_wu = adapter.exact_poincare_distance(w, u)
        np.testing.assert_allclose(dist_uw, dist_wu, rtol=1e-14)
