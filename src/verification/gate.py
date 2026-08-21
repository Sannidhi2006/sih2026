"""
src/verification/gate.py
========================
Hard Verification Gates & Symbolic CAS Mathematical Step Verification Oracle.
"""

from dataclasses import dataclass
import hashlib
from pathlib import Path
from typing import Optional, Union
import sympy as sp


@dataclass
class VerificationResult:
    passed: bool
    gate_id: str
    target_path: str
    computed_sha256: str
    file_size_bytes: int
    error_message: Optional[str] = None


class HardVerificationGate:
    """
    Two-Phase Hard Verification Gate enforcing existence, size thresholds, and SHA-256 integrity.
    """

    def __init__(
        self,
        gate_id: str,
        target_path: Union[str, Path],
        expected_sha256: str,
        min_byte_size: int = 16,
    ):
        self.gate_id = gate_id
        self.target_path = Path(target_path)
        self.expected_sha256 = expected_sha256.lower()
        self.min_byte_size = min_byte_size

    def verify(self) -> VerificationResult:
        if not self.target_path.exists():
            return VerificationResult(
                passed=False,
                gate_id=self.gate_id,
                target_path=str(self.target_path),
                computed_sha256="",
                file_size_bytes=0,
                error_message=f"File not found: {self.target_path}",
            )
        
        size = self.target_path.stat().st_size
        if size < self.min_byte_size:
            return VerificationResult(
                passed=False,
                gate_id=self.gate_id,
                target_path=str(self.target_path),
                computed_sha256="",
                file_size_bytes=size,
                error_message=f"File size {size} bytes below minimum threshold of {self.min_byte_size} bytes",
            )
        
        content = self.target_path.read_bytes()
        computed = hashlib.sha256(content).hexdigest().lower()
        if computed != self.expected_sha256:
            return VerificationResult(
                passed=False,
                gate_id=self.gate_id,
                target_path=str(self.target_path),
                computed_sha256=computed,
                file_size_bytes=size,
                error_message=f"Hash mismatch: computed {computed}, expected {self.expected_sha256}",
            )

        return VerificationResult(
            passed=True,
            gate_id=self.gate_id,
            target_path=str(self.target_path),
            computed_sha256=computed,
            file_size_bytes=size,
            error_message=None,
        )


@dataclass
class CASVerificationResult:
    is_equivalent: bool
    simplified_diff: str
    original_expression: str
    step_expression: str


class SymPyCASOracle:
    """
    Symbolic Computer Algebra System (CAS) verification oracle using SymPy.
    """

    def verify_algebraic_step(
        self,
        expression_a: str,
        expression_b: str,
    ) -> CASVerificationResult:
        try:
            expr_a = sp.sympify(expression_a)
            expr_b = sp.sympify(expression_b)
            diff = sp.simplify(expr_a - expr_b)
            is_eq = (diff == 0)
            return CASVerificationResult(
                is_equivalent=is_eq,
                simplified_diff=str(diff),
                original_expression=expression_a,
                step_expression=expression_b,
            )
        except Exception as e:
            return CASVerificationResult(
                is_equivalent=False,
                simplified_diff=f"Error: {e}",
                original_expression=expression_a,
                step_expression=expression_b,
            )
