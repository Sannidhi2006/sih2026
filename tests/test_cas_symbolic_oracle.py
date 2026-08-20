"""
tests/test_cas_symbolic_oracle.py
=================================
Unit Tests for SymPy-Backed CAS Symbolic Verification Oracle (TASK-4.3 / D4.3).
"""

import pytest

from src.verification.cas_symbolic_oracle import (
    CasSymbolicOracle,
    SymbolicStepVerificationResult,
)


class TestCasSymbolicOracle:
    @pytest.fixture
    def oracle(self) -> CasSymbolicOracle:
        return CasSymbolicOracle()

    def test_polynomial_and_algebraic_equivalence(self, oracle: CasSymbolicOracle):
        res1 = oracle.verify_algebraic_step("(x + 1)**2", "x**2 + 2*x + 1")
        assert isinstance(res1, SymbolicStepVerificationResult)
        assert res1.is_equivalent is True
        assert res1.verification_time_ms >= 0.0

        res2 = oracle.verify_algebraic_step("(a - b)*(a + b)", "a**2 - b**2")
        assert res2.is_equivalent is True

        res_neq = oracle.verify_algebraic_step("x**2 + 1", "x**2 - 1")
        assert res_neq.is_equivalent is False

    def test_calculus_derivative_verification(self, oracle: CasSymbolicOracle):
        # d/dx (x^3 + 2x) = 3x^2 + 2
        res = oracle.verify_derivative("x**3 + 2*x", "x", "3*x**2 + 2")
        assert res.is_equivalent is True

        # Incorrect derivative claim
        res_bad = oracle.verify_derivative("sin(x)", "x", "sin(x)")
        assert res_bad.is_equivalent is False

    def test_malformed_syntax_gracefully_handled(self, oracle: CasSymbolicOracle):
        res = oracle.verify_algebraic_step("((( invalid", "x")
        assert res.is_equivalent is False
        assert res.error_message is not None
