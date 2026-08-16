# Symbolic / Tool-Verified Math Checking Specification v2.0

## 1. Architectural Overview & Design Philosophy

LLMs inherently generate mathematical text probabilistically, making them susceptible to arithmetic errors, hallucinated algebraic steps, and logical fallacies. 

This specification defines a **Symbolic / Tool-Verified Math Verification Architecture** where mathematical correctness is deterministically adjudicated by external Computer Algebra Systems (CAS) such as **SymPy**, **Lean 4**, and **Wolfram Engine**.

In the context of the **Living Evidence Graph of Human Capability**, the CAS verification engine acts as the deterministic oracle for **Evidence Vector $v_2$ (Application)** and provides fine-grained ground truth for **Evidence Vector $v_5$ (Failure)** and **Evidence Vector $v_6$ (Recovery)**. Rather than relying on subjective LLM evaluations, step-by-step mathematical reasoning is formally verified, generating un-gameable behavioral evidence records that feed directly into the learner's **Capability Evidence Chain** inside the TEE enclave.

```
┌─────────────────┐       Step Extraction       ┌──────────────────────┐
│  LLM Socratic   │ ──────────────────────────> │ Intermediate LaTeX / │
│   Tutor Node    │                             │ SymPy Expression AST │
└─────────────────┘                             └──────────┬───────────┘
         ▲                                                 │
         │ Step Verification Result                        │ Ingest Step
         │ (VALID / INVALID / MISMATCH)                    ▼
┌────────┴────────┐                              ┌─────────────────────┐
│ Re-Evaluation & │ <─────────────────────────── │ Symbolic Oracle     │
│ Socratic Guide  │   Equivalence & Formal Proof │ Engine (SymPy /     │
└─────────────────┘                              │ Lean 4 / Wolfram)   │
                                                 └─────────────────────┘
```

---

## 2. Symbolic Verification Oracle Engine

### 2.1 Supported Verification Oracles

| Oracle Engine | Target Math Domain | Primary Verification API / Interface | Verification Mode |
| :--- | :--- | :--- | :--- |
| **SymPy (Python 3.11+)** | Algebra, Calculus, Linear Algebra | Native Python API (`sympy.simplify`, `sympy.equals`, `sympy.solveset`) | Deterministic Algebraic Equivalence |
| **Lean 4 Formal Prover** | Discrete Math, Number Theory, Logic Proofs | Lean 4 REPL / `lean --run` verification engine | Formal Theorem Proving / Type Checking |
| **Wolfram Engine (Optional)** | Complex Calculus, Differential Equations | WSTP / Wolfram Script CLI | Symbolic Computation & Simplification |

---

## 3. Mathematical Verification Scope

### 3.1 In-Scope Domains (V1 Engine)

1. **Algebra**:
   - Linear equations, quadratics, polynomial factorization.
   - Systems of linear equations ($A \mathbf{x} = \mathbf{b}$).
   - Exponents, logarithms, inequality solving.
   - Rational expression simplification.
2. **Calculus**:
   - Single-variable limits: $\lim_{x \to a} f(x)$.
   - Symbolic differentiation: $\frac{d^n}{dx^n} f(x)$.
   - Indefinite & definite integrals: $\int f(x) \, dx, \int_a^b f(x) \, dx$.
   - First-order ordinary differential equations (ODEs).
3. **Linear Algebra**:
   - Matrix addition, multiplication, inversion, determinant calculation.
   - Eigenvalues, eigenvectors, characteristic polynomials.
   - Vector space operations, dot/cross products.
4. **Discrete Mathematics**:
   - Set theory operations ($\cup, \cap, \setminus, \mathcal{P}(S)$).
   - Truth tables and propositional logic equivalence ($\neg, \land, \lor, \implies, \iff$).
   - Modular arithmetic ($a \equiv b \pmod m$).
   - Basic combinatorics ($nCr, nPr$).

### 3.2 Out-of-Scope Domains (V1 Engine)

- Non-Euclidean Geometry & Topology.
- Stochastic Differential Equations & Measure-Theoretic Probability.
- High-dimensional Partial Differential Equations (PDEs).
- Graph Theory isomorphism verification (Deferred to V2).
- Continuous Fluid Dynamics / Numerical Finite Element Analysis.

---

## 4. Verification Pipeline Sequence & Data Schema

```
[ LLM Solution Draft ] 
        │
        ▼
[ Step Parser Engine ] ──(Extracts Step i & Step i+1)──> [ SymPy AST Converter ]
                                                                 │
                                                                 ▼
[ Socratic Output ] <──(Re-evaluate if Fail)── [ Symbolic Equivalence Check ]
```

### 4.1 Step Parser & AST Extraction Engine

The Step Parser extracts mathematical claims from LaTeX or standard text blocks and evaluates step transitions using SymPy CAS:

```python
import re
from sympy import Eq, simplify, solveset, Symbol
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)

# Custom transformation pipeline supporting implicit multiplication (e.g. '3x + 7') and exponentiation ('^')
TRANSFORMATIONS = standard_transformations + (
    implicit_multiplication_application,
    convert_xor,
)

def _sanitize_latex_fallback(s: str) -> str:
    """
    Fallback sanitizer for LaTeX math expressions when parse_latex is unavailable or fails.
    Converts common LaTeX macros into SymPy-compatible string syntax.
    """
    s = s.strip()
    while r"\frac" in s:
        s = re.sub(r"\\frac\s*\{([^}]+)\}\s*\{([^}]+)\}", r"((\1)/(\2))", s)
    s = re.sub(r"\\sqrt\s*\{([^}]+)\}", r"sqrt(\1)", s)
    s = re.sub(r"\\(cdot|times)\b", "*", s)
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

    # 1. LaTeX Parsing via sympy.parsing.latex.parse_latex when backslash '\' is present
    if "\\" in expr_str:
        try:
            from sympy.parsing.latex import parse_latex
            return parse_latex(expr_str)
        except Exception:
            # Fallback if parse_latex is unavailable or fails
            expr_str = _sanitize_latex_fallback(expr_str)

    # 2. Implicit multiplication application & SymPy AST parsing
    return parse_expr(expr_str, transformations=TRANSFORMATIONS)


def parse_math_step(step_str: str):
    """
    Parses a mathematical step string into either a SymPy Eq object
    (for equations containing '=') or a standard SymPy expression.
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
                # Compare solution sets over the principal free variable via solveset(e1, sym) == solveset(e2, sym)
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
                # Constant equations without free variables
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
```

### 4.2 Symbolic Verification Payload Schema (`math_verification_event_v2.json`)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "MathVerificationEventV2",
  "type": "object",
  "required": [
    "verification_id",
    "timestamp",
    "domain",
    "step_index",
    "prior_expression_latex",
    "claimed_expression_latex",
    "verification_status",
    "oracle_used"
  ],
  "properties": {
    "verification_id": { "type": "string", "format": "uuid" },
    "timestamp": { "type": "string", "format": "date-time" },
    "domain": { 
      "type": "string", 
      "enum": ["ALGEBRA", "CALCULUS", "LINEAR_ALGEBRA", "DISCRETE_MATH"] 
    },
    "step_index": { "type": "integer", "minimum": 1 },
    "prior_expression_latex": { "type": "string" },
    "claimed_expression_latex": { "type": "string" },
    "verification_status": { 
      "type": "string", 
      "enum": ["VALID", "DISCREPANCY_DETECTED", "SYNTAX_ERROR", "ORACLE_TIMEOUT"] 
    },
    "oracle_used": { "type": "string", "enum": ["SYMPY_V1_12", "LEAN_4_REPL", "WOLFRAM_ENGINE"] },
    "discrepancy_details": {
      "type": "object",
      "properties": {
        "residual": { "type": "string" },
        "counterexample_substitutions": { "type": "object" }
      }
    }
  }
}
```

---

## 5. Discrepancy Flagging & LLM Re-Evaluation Pipeline

When the Symbolic Oracle flags a `DISCREPANCY_DETECTED`, the system blocks the LLM response from reaching the student UI and initiates a self-correction re-evaluation loop.

```
       ┌────────────────────────────────────────────────────────┐
       │ LLM Socratic Engine Generates Step Candidate           │
       └───────────────────────────┬────────────────────────────┘
                                   │
                                   ▼
       ┌────────────────────────────────────────────────────────┐
       │ Symbolic Oracle Evaluates Step                         │
       └───────────────────────────┬────────────────────────────┘
                                   │
                  ┌────────────────┴────────────────┐
                  ▼                                 ▼
         [ Status: VALID ]               [ Status: DISCREPANCY ]
                  │                                 │
                  ▼                                 ▼
       ┌────────────────────┐            ┌────────────────────┐
       │ Pass to Student UI │            │ Inject Error Context│
       └────────────────────┘            │ into Prompt & Retry│
                                         └──────────┬─────────┘
                                                    │
                                                    ▼
                                         [ Max Retries: 3 ]
```

### 5.1 Re-Evaluation Prompt Injection

```text
[SYSTEM WARNING: SYMBOLIC VERIFICATION FAILURE]
Your proposed hint claim: "3x + 7 = 22 implies 3x = 14"
Symbolic Oracle Result: DISCREPANCY DETECTED.
SymPy residual (3x + 7 - 7) = 15, but claimed value was 14.
Arithmetic Error: 22 - 7 is 15, not 14.

RE-EVALUATION INSTRUCTION:
Correct your internal mathematical model. Do NOT state the answer 15 directly to the student.
Instead, formulate a Socratic question guiding the student to subtract 7 from 22 correctly.
```

---

## 6. Socratic Evaluation Flow, Evidence Vector Updates & Student Visibility Control

A core pedagogical requirement is maintaining a strict separation between **internal mathematical verification proofs** and **student-facing Socratic dialog**, while channeling verification results into the learner's **Capability Evidence Chain**.

### 6.1 Visibility & Capability Evidence Routing Matrix

```
       ┌────────────────────────────────────────────────────────┐
       │               Full Math Verification Pipeline           │
       └───────────────────────────┬────────────────────────────┘
                                   │
         ┌─────────────────────────┼─────────────────────────┐
         ▼                         ▼                         ▼
┌───────────────────────────────┐ ┌─────────────────────────┐ ┌───────────────────────────────┐
│ Internal System Engine View   │ │ Capability Evidence Chain│ │ Student UI Layer View         │
│ (Hidden / Logged Only)        │ │ (Living Evidence Graph) │ │ (Publicly Rendered)           │
├───────────────────────────────┤ ├─────────────────────────┤ ├───────────────────────────────┤
│ • Full SymPy AST & Code       │ │ • v2 Application Step   │ │ • Socratic Prompts            │
│ • Intermediate Solutions      │ │ • v5 Error Detection    │ │ • Conceptual Scaffolding      │
│ • Numerical Ground Truth      │ │ • v6 Recovery Gradient  │ │ • Encouraging Feedback        │
│ • Proof Validation Logs       │ │ • Hardware Attestation  │ │ • Hint Dialogs                │
└───────────────────────────────┘ └─────────────────────────┘ └───────────────────────────────┘
```

1. **Proof & CAS Invisibility**: Students NEVER see SymPy code, raw proof objects, numerical answer dumps, or system error messages.
2. **Socratic Alignment**: The system uses CAS ground truth solely to determine *if* the student's reasoning is mathematically valid, selecting hints based on the exact step where the algebraic branch diverged.
3. **Capability Evidence Generation**: Each emitted `MathVerificationEventV2` directly scores **Evidence Vector $v_2$ (Application)** for procedural accuracy, records misconceptions under **Evidence Vector $v_5$ (Failure)**, and measures self-correction under **Evidence Vector $v_6$ (Recovery)**, maintaining an unalterable behavioral record without answer leaking.
