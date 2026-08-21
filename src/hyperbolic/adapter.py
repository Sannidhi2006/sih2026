"""
src/hyperbolic/adapter.py
========================
Conformal Poincaré ball tangent space adapter.
Implements Log0 tangent projection and Poincaré metric distance reconstruction.
"""

from typing import Union
import numpy as np


class Log0TangentAdapter:
    """
    Adapter for Poincaré ball hyperbolic geometry and tangent space mapping at origin.
    """

    def __init__(self, eps: float = 1e-7):
        self.eps = eps

    def clip_norm(self, x: np.ndarray) -> np.ndarray:
        """
        Clip Euclidean norm strictly inside unit ball B^d: ||x|| <= 1 - eps.
        """
        norm = np.linalg.norm(x, axis=-1, keepdims=True)
        max_norm = 1.0 - self.eps
        scale = np.where(norm >= max_norm, max_norm / np.maximum(norm, self.eps), 1.0)
        return x * scale

    def log0_project(self, u: np.ndarray) -> np.ndarray:
        """
        Logarithmic map at origin Log_0: B^d -> T_0 B^d.
        Log_0(u) = artanh(||u||) * (u / ||u||)
        """
        u_clipped = self.clip_norm(u)
        norm = np.linalg.norm(u_clipped, axis=-1, keepdims=True)
        norm_safe = np.maximum(norm, self.eps)
        # artanh(||u||) / ||u|| factor
        factor = np.arctanh(np.clip(norm, 0.0, 1.0 - self.eps)) / norm_safe
        # Zero vector maps to zero vector
        result = np.where(norm < self.eps, np.zeros_like(u_clipped), u_clipped * factor)
        return result

    def exp0_project(self, v: np.ndarray) -> np.ndarray:
        """
        Exponential map at origin Exp_0: T_0 B^d -> B^d.
        Exp_0(v) = tanh(||v||) * (v / ||v||)
        """
        norm = np.linalg.norm(v, axis=-1, keepdims=True)
        norm_safe = np.maximum(norm, self.eps)
        factor = np.tanh(norm) / norm_safe
        result = np.where(norm < self.eps, np.zeros_like(v), v * factor)
        return self.clip_norm(result)

    def poincare_distance(self, u: np.ndarray, v: np.ndarray) -> Union[float, np.ndarray]:
        """
        Exact hyperbolic distance in Poincaré ball model:
        d_B(u, v) = arcosh(1 + 2 * ||u - v||^2 / ((1 - ||u||^2) * (1 - ||v||^2)))
        """
        u_c = self.clip_norm(u)
        v_c = self.clip_norm(v)

        diff_sq = np.sum((u_c - v_c) ** 2, axis=-1)
        u_sq = np.sum(u_c ** 2, axis=-1)
        v_sq = np.sum(v_c ** 2, axis=-1)

        denominator = np.maximum((1.0 - u_sq) * (1.0 - v_sq), self.eps)
        arg = 1.0 + 2.0 * (diff_sq / denominator)
        arg = np.maximum(arg, 1.0)
        return np.arccosh(arg)


_default_adapter = Log0TangentAdapter()


def tangent_project(u: np.ndarray) -> np.ndarray:
    """Convenience projection to tangent space."""
    return _default_adapter.log0_project(u)


def poincare_distance_reconstruct(u: np.ndarray, v: np.ndarray) -> Union[float, np.ndarray]:
    """Convenience distance computation in Poincaré space."""
    return _default_adapter.poincare_distance(u, v)
