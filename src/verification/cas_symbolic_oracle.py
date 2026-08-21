"""
src/verification/cas_symbolic_oracle.py
=======================================
Computer Algebra System (CAS) Symbolic Verification Oracle (TASK-4.3 / D4.3).

Architectural Reference:
    - TRD.md Section 2.1 & Section 4.1: Symbolic Equivalence Oracle
    - PRD.md Feature 1: Exact Mathematical Truth Verification
    - Roadmap.md Deliverable D4.3: SymPy-backed Step-by-Step CAS Proof Checker
"""

from dataclasses import dataclass
import time
from typing import Any, Dict, List, Optional
import sympy as sp
from sympy.parsing.sympy_parser import (
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)


@dataclass
class SymbolicStepVerificationResult:
    """
    Diagnostic result from symbolic algebraic equivalence check.
    """
    is_equivalent: bool
    simplified_difference: str
    verification_time_ms: float
    error_message: Optional[str] = None


class CasSymbolicOracle:
    """
    SymPy-backed symbolic oracle verifying step-by-step algebraic and calculus equivalence.
    """

    def __init__(self, timeout_seconds: float = 2.0):
        self.timeout_seconds = timeout_seconds
        self._transformations = standard_transformations + (implicit_multiplication_application,)

    def verify_algebraic_step(
        self,
        expression_a_str: str,
        expression_b_str: str,
    ) -> SymbolicStepVerificationResult:
        """
        Verifies if expression_a is mathematically identical to expression_b:
            simplify(expr_a - expr_b) == 0
        """
        t0 = time.perf_counter()
        try:
            expr_a = parse_expr(expression_a_str, transformations=self._transformations)
            expr_b = parse_expr(expression_b_str, transformations=self._transformations)

            diff = sp.simplify(expr_a - expr_b)
            is_zero = (diff == 0) or (diff == sp.S.Zero)

            elapsed_ms = (time.perf_counter() - t0) * 1000.0
            return SymbolicStepVerificationResult(
                is_equivalent=bool(is_zero),
                simplified_difference=str(diff),
                verification_time_ms=round(elapsed_ms, 3),
                error_message=None,
            )
        except Exception as exc:
            elapsed_ms = (time.perf_counter() - t0) * 1000.0
            return SymbolicStepVerificationResult(
                is_equivalent=False,
                simplified_difference="ERROR",
                verification_time_ms=round(elapsed_ms, 3),
                error_message=str(exc),
            )

    def verify_derivative(
        self,
        original_expr_str: str,
        variable_str: str,
        claimed_derivative_str: str,
    ) -> SymbolicStepVerificationResult:
        """
        Verifies if claimed_derivative matches d/dx(original_expr).
        """
        t0 = time.perf_counter()
        try:
            var = sp.Symbol(variable_str)
            expr = parse_expr(original_expr_str, transformations=self._transformations)
            claimed = parse_expr(claimed_derivative_str, transformations=self._transformations)

            true_diff = sp.diff(expr, var)
            diff = sp.simplify(true_diff - claimed)
            is_zero = (diff == 0) or (diff == sp.S.Zero)

            elapsed_ms = (time.perf_counter() - t0) * 1000.0
            return SymbolicStepVerificationResult(
                is_equivalent=bool(is_zero),
                simplified_difference=str(diff),
                verification_time_ms=round(elapsed_ms, 3),
                error_message=None,
            )
        except Exception as exc:
            elapsed_ms = (time.perf_counter() - t0) * 1000.0
            return SymbolicStepVerificationResult(
                is_equivalent=False,
                simplified_difference="ERROR",
                verification_time_ms=round(elapsed_ms, 3),
                error_message=str(exc),
            )
