"""
src/hyperbolic/poincare_tangent_adapter.py
==========================================
Continuous-to-Tangent Poincaré Ball Origin Logarithmic Mapping Adapter for TASK-003.

Mathematical Formulation:
    For a vector u in the open Poincaré ball B^n with ||u|| < 1:
        Log_0(u) = artanh(||u||) * (u / ||u||),  for ||u|| > 0
        Log_0(0) = 0,                             for ||u|| == 0

    Inverse Exponential Map:
        Exp_0(v) = tanh(||v||) * (v / ||v||),    for ||v|| > 0
        Exp_0(0) = 0,                             for ||v|| == 0

Key Invariants:
    - Float64 precision for all computations to prevent catastrophic cancellation.
    - Strict domain validation: ||u|| < 1.0 (open Poincaré ball).
    - Strict finiteness validation: non-finite inputs (NaN, +/-Inf) rejected with ValueError.
    - Zero-vector safety: exact zeros without division-by-zero or NaN warnings.
    - Shape preservation: 1D vectors (D,) return (D,), 2D batches (N, D) return (N, D).
"""

from typing import Union, Sequence
import numpy as np


class PoincareTangentAdapter:
    """
    Adapter for continuous-to-tangent Poincaré ball origin logarithmic mapping.
    """

    def __init__(self, eps: float = 1e-15):
        """
        Initialize the adapter.
        
        Args:
            eps: Small epsilon threshold for floating-point comparisons.
        """
        self.eps = float(eps)

    def _prepare_and_validate_input(self, u: Union[np.ndarray, Sequence[float]]) -> np.ndarray:
        """
        Validates input structure, finiteness, dimensionality, and Poincaré ball boundaries.
        
        Returns:
            np.ndarray: A float64 numpy array of shape (D,) or (N, D).
        """
        # Convert to numpy array with float64 precision
        arr = np.asarray(u, dtype=np.float64)

        # 1. Dimensionality check (must be at least 1D, and at most 2D for batched inputs)
        if arr.ndim == 0 or arr.size == 0:
            raise ValueError("Input vector cannot be empty or scalar (0-dimensional).")
        if arr.ndim > 2:
            raise ValueError(f"Input has {arr.ndim} dimensions; only 1D vectors (D,) and 2D batched vectors (N, D) are supported.")

        # 2. Finiteness check (NaN, +Inf, -Inf)
        if not np.all(np.isfinite(arr)):
            raise ValueError("Input vector contains non-finite values (NaN, +Inf, or -Inf).")

        # 3. Norm computation along last axis
        norms = np.linalg.norm(arr, axis=-1, keepdims=True)

        # 4. Open Poincaré ball check: ||u|| < 1.0
        if np.any(norms >= 1.0):
            max_norm = float(np.max(norms))
            raise ValueError(
                f"Input vector is outside the open Poincaré ball: ||u|| >= 1.0 (found max norm: {max_norm:.10e}). "
                "Vectors in the Poincaré ball model must satisfy ||u|| < 1."
            )

        return arr

    def log0(self, u: Union[np.ndarray, Sequence[float]]) -> np.ndarray:
        """
        Continuous-to-tangent Poincaré ball origin logarithmic mapping:
            Log_0(u) = artanh(||u||) * (u / ||u||), with Log_0(0) = 0.
        
        Args:
            u: 1D vector of shape (D,) or 2D batch of shape (N, D) in the open Poincaré ball (||u|| < 1).
            
        Returns:
            np.ndarray: Projected tangent vector(s) in Euclidean tangent space T_0 B^n with float64 precision,
                        preserving the input shape ((D,) or (N, D)).
        """
        arr = self._prepare_and_validate_input(u)
        original_shape = arr.shape

        # Compute Euclidean norm in float64 along vector dimension
        norms = np.linalg.norm(arr, axis=-1, keepdims=True)

        # Identify strictly non-zero vectors
        non_zero = (norms > 0.0)

        # Safe denominator for division to prevent division by zero or NaN
        safe_norms = np.where(non_zero, norms, 1.0)

        # Compute scaling factor: artanh(||u||) / ||u||
        # np.arctanh is computed in float64
        factors = np.where(non_zero, np.arctanh(norms) / safe_norms, 0.0)

        # Tangent projection: u * (artanh(||u||) / ||u||)
        result = arr * factors

        # Ensure exact shape and dtype preservation
        return np.ascontiguousarray(result.reshape(original_shape), dtype=np.float64)

    def exp0(self, v: Union[np.ndarray, Sequence[float]]) -> np.ndarray:
        """
        Inverse tangent-to-continuous exponential mapping at the origin:
            Exp_0(v) = tanh(||v||) * (v / ||v||), with Exp_0(0) = 0.
            
        Args:
            v: 1D vector (D,) or 2D batch (N, D) in tangent space T_0 B^n.
            
        Returns:
            np.ndarray: Reconstructed vector(s) inside the open Poincaré ball (||u|| < 1).
        """
        arr = np.asarray(v, dtype=np.float64)
        if arr.ndim == 0 or arr.size == 0:
            raise ValueError("Input vector cannot be empty or scalar.")
        if arr.ndim > 2:
            raise ValueError(f"Input has {arr.ndim} dimensions; only 1D and 2D arrays are supported.")
        if not np.all(np.isfinite(arr)):
            raise ValueError("Input vector contains non-finite values (NaN, +Inf, or -Inf).")

        original_shape = arr.shape
        norms = np.linalg.norm(arr, axis=-1, keepdims=True)
        non_zero = (norms > 0.0)
        safe_norms = np.where(non_zero, norms, 1.0)
        factors = np.where(non_zero, np.tanh(norms) / safe_norms, 0.0)

        result = arr * factors
        return np.ascontiguousarray(result.reshape(original_shape), dtype=np.float64)

    def exact_poincare_distance(
        self,
        u: Union[np.ndarray, Sequence[float]],
        w: Union[np.ndarray, Sequence[float]],
    ) -> Union[float, np.ndarray]:
        """
        Exact hyperbolic distance in the Poincaré ball model:
            d_B(u, w) = arcosh(1 + 2 * ||u - w||^2 / ((1 - ||u||^2) * (1 - ||w||^2)))
            
        Computed in float64 to prevent catastrophic cancellation near the boundary.
        """
        u_arr = self._prepare_and_validate_input(u)
        w_arr = self._prepare_and_validate_input(w)

        diff_sq = np.sum((u_arr - w_arr) ** 2, axis=-1)
        u_sq = np.sum(u_arr ** 2, axis=-1)
        w_sq = np.sum(w_arr ** 2, axis=-1)

        denominator = (1.0 - u_sq) * (1.0 - w_sq)
        denominator = np.maximum(denominator, 1e-15)

        arg = 1.0 + 2.0 * (diff_sq / denominator)
        # Numerical safeguard for arccosh domain [1.0, +inf)
        arg = np.maximum(arg, 1.0)

        dist = np.arccosh(arg)
        if dist.ndim == 0:
            return float(dist)
        return dist


# Module-level convenience functions
_default_adapter = PoincareTangentAdapter()


def log0_project(u: Union[np.ndarray, Sequence[float]]) -> np.ndarray:
    """
    Functional interface for Log_0 origin mapping.
    
    Log_0(u) = artanh(||u||) * (u / ||u||), with Log_0(0) = 0.
    """
    return _default_adapter.log0(u)


def exp0_project(v: Union[np.ndarray, Sequence[float]]) -> np.ndarray:
    """
    Functional interface for Exp_0 origin inverse mapping.
    
    Exp_0(v) = tanh(||v||) * (v / ||v||), with Exp_0(0) = 0.
    """
    return _default_adapter.exp0(v)
