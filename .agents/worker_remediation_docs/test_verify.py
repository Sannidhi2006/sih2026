import re
import json
from sympy import Eq, simplify, solveset, Symbol
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)

# Custom transformation pipeline supporting implicit multiplication (e.g. 3x + 7) and exponentiation (^)
TRANSFORMATIONS = standard_transformations + (
    implicit_multiplication_application,
    convert_xor,
)

def _sanitize_latex_fallback(s: str) -> str:
    """
    Fallback sanitizer for LaTeX math expressions when antlr4 / parse_latex is unavailable.
    Converts common LaTeX macros into SymPy-compatible string syntax.
    """
    s = s.strip()
    # Convert \frac{num}{den} -> ((num)/(den))
    while r"\frac" in s:
        s = re.sub(r"\\frac\s*\{([^}]+)\}\s*\{([^}]+)\}", r"((\1)/(\2))", s)
    # Convert \sqrt{arg} -> sqrt(arg)
    s = re.sub(r"\\sqrt\s*\{([^}]+)\}", r"sqrt(\1)", s)
    # Convert \cdot and \times -> *
    s = re.sub(r"\\(cdot|times)\b", "*", s)
    # Strip remaining unknown control sequences
    s = re.sub(r"\\([a-zA-Z]+)", r"\1", s)
    return s


def parse_single_expression(expr_str: str):
    """
    Parses a single mathematical expression string into a SymPy AST.
    Handles LaTeX input (via sympy.parsing.latex.parse_latex when '\' is present)
    and implicit multiplication (e.g. '3x + 7').
    """
    expr_str = expr_str.strip()
    
    # Strip common LaTeX/math delimiters if present
    if expr_str.startswith("$$") and expr_str.endswith("$$"):
        expr_str = expr_str[2:-2].strip()
    elif expr_str.startswith("$") and expr_str.endswith("$"):
        expr_str = expr_str[1:-1].strip()
    elif expr_str.startswith(r"\(") and expr_str.endswith(r"\)"):
        expr_str = expr_str[2:-2].strip()
    elif expr_str.startswith(r"\[") and expr_str.endswith(r"\]"):
        expr_str = expr_str[2:-2].strip()

    # 1. LaTeX Parsing when backslash '\' is present
    if "\\" in expr_str:
        try:
            from sympy.parsing.latex import parse_latex
            return parse_latex(expr_str)
        except Exception:
            # If parse_latex is unavailable or fails, sanitize LaTeX and fallback to parse_expr
            expr_str = _sanitize_latex_fallback(expr_str)

    # 2. Implicit multiplication and standard AST conversion
    return parse_expr(expr_str, transformations=TRANSFORMATIONS)


def parse_math_step(step_str: str):
    """
    Parses a mathematical step string, returning either a SymPy Eq object
    (for equations with '=') or a standard SymPy expression.
    """
    step_str = step_str.strip()
    if "=" in step_str:
        parts = step_str.split("=", 1)
        lhs = parse_single_expression(parts[0])
        rhs = parse_single_expression(parts[1])
        return Eq(lhs, rhs)
    return parse_single_expression(step_str)


def verify_step_transition(step_prev_str: str, step_next_str: str) -> dict:
    """
    Verifies if step_next mathematically follows from step_prev using SymPy CAS.
    Handles:
      1. Implicit multiplication (e.g., '3x + 7' via implicit_multiplication_application).
      2. Raw LaTeX input (via sympy.parsing.latex.parse_latex when '\' is present).
      3. SymPy Eq solution set comparison (solveset(e1, sym) == solveset(e2, sym)).
      4. Standard expression simplification (simplify(e1 - e2) == 0).
      5. Detailed status return dictionary ('status': 'VALID' | 'DISCREPANCY_DETECTED' | 'PARSE_ERROR').
    """
    try:
        e1 = parse_math_step(step_prev_str)
        e2 = parse_math_step(step_next_str)

        # Case A: Equation objects (e.g., '3x + 7 = 22' -> '3x = 15')
        if isinstance(e1, Eq) and isinstance(e2, Eq):
            symbols = sorted(list(e1.free_symbols.union(e2.free_symbols)), key=lambda s: s.name)
            if symbols:
                # Compare solution sets over the principal free variable
                sym = symbols[0]
                sol1 = solveset(e1, sym)
                sol2 = solveset(e2, sym)
                if sol1 == sol2:
                    return {
                        "status": "VALID",
                        "discrepancy": None,
                        "comparison_type": "EQUATION_SOLVESET",
                        "variable": str(sym),
                        "solution_set": str(sol1)
                    }
                else:
                    return {
                        "status": "DISCREPANCY_DETECTED",
                        "comparison_type": "EQUATION_SOLVESET",
                        "variable": str(sym),
                        "prev_equation": str(e1),
                        "next_equation": str(e2),
                        "prev_solution_set": str(sol1),
                        "next_solution_set": str(sol2)
                    }
            else:
                # Constant equations (e.g. 2 + 3 = 5)
                diff = simplify((e1.lhs - e1.rhs) - (e2.lhs - e2.rhs))
                if diff == 0:
                    return {"status": "VALID", "discrepancy": None, "comparison_type": "EQUATION_CONSTANT"}
                else:
                    return {
                        "status": "DISCREPANCY_DETECTED",
                        "comparison_type": "EQUATION_CONSTANT",
                        "residual_difference": str(diff)
                    }

        # Case B: Mismatched constructs (Equation vs Expression)
        elif isinstance(e1, Eq) or isinstance(e2, Eq):
            return {
                "status": "DISCREPANCY_DETECTED",
                "error_msg": "Construct mismatch: step transition contains an equation and a raw expression."
            }

        # Case C: Standard mathematical expressions (e.g., '(x + 1)^2' -> 'x^2 + 2x + 1')
        else:
            diff = simplify(e1 - e2)
            if diff == 0:
                return {
                    "status": "VALID",
                    "discrepancy": None,
                    "comparison_type": "EXPRESSION_EQUIVALENCE",
                    "prev_ast": str(e1),
                    "next_ast": str(e2)
                }
            else:
                return {
                    "status": "DISCREPANCY_DETECTED",
                    "comparison_type": "EXPRESSION_EQUIVALENCE",
                    "expected_simplification": str(simplify(e1)),
                    "actual_provided": str(e2),
                    "residual_difference": str(diff)
                }

    except Exception as e:
        return {"status": "PARSE_ERROR", "error_msg": str(e)}


if __name__ == "__main__":
    test_cases = [
        ("3x + 7", "3*x + 7", "VALID"),
        (r"\frac{3x + 7}{2} = 11", "3x + 7 = 22", "VALID"),
        ("3x + 7 = 22", "3x = 15", "VALID"),
        ("3x = 15", "x = 5", "VALID"),
        ("3x = 15", "x = 4", "DISCREPANCY_DETECTED"),
        ("(x + 1)^2", "x^2 + 2x + 1", "VALID"),
        ("2x + 5", "2x + 6", "DISCREPANCY_DETECTED"),
        ("invalid ((( math", "x + 1", "PARSE_ERROR")
    ]

    all_passed = True
    for prev, nxt, expected_status in test_cases:
        res = verify_step_transition(prev, nxt)
        status = res.get("status")
        passed = (status == expected_status)
        if not passed:
            all_passed = False
        print(f"[{'PASS' if passed else 'FAIL'}] '{prev}' -> '{nxt}' | Got: {status} | Details: {res}")
    
    if all_passed:
        print("\nALL TEST CASES PASSED SUCCESSFULLY!")
