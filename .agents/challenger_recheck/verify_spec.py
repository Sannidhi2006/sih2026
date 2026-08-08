import sys
import math
import numpy as np
import sympy
from sympy import Eq, simplify, solveset, Symbol
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)

print(f"Python version: {sys.version}")
print(f"SymPy version: {sympy.__version__}")

# ==========================================
# TASK 1: Poincaré Distance & Exp0 / Log0 Mapping Verification
# ==========================================
print("\n--- TASK 1: Poincaré Distance & Exp0 / Log0 Mapping ---")

def log0(u):
    norm_u = np.linalg.norm(u)
    if norm_u == 0:
        return np.zeros_like(u)
    return np.arctanh(norm_u) * (u / norm_u)

def exp0(x):
    norm_x = np.linalg.norm(x)
    if norm_x == 0:
        return np.zeros_like(x)
    return np.tanh(norm_x) * (x / norm_x)

def poincare_dist_exact(u, v):
    norm_u_sq = np.sum(u**2)
    norm_v_sq = np.sum(v**2)
    diff_sq = np.sum((u - v)**2)
    delta = 1.0 + 2.0 * diff_sq / ((1.0 - norm_u_sq) * (1.0 - norm_v_sq))
    return np.arccosh(delta)

def poincare_dist_reconstructed(x, y):
    u_rec = exp0(x)
    v_rec = exp0(y)
    norm_u_sq = np.sum(u_rec**2)
    norm_v_sq = np.sum(v_rec**2)
    diff_sq = np.sum((u_rec - v_rec)**2)
    delta = 1.0 + 2.0 * diff_sq / ((1.0 - norm_u_sq) * (1.0 - norm_v_sq))
    return np.arccosh(delta)

# Test 1.1: Exp0(Log0(u)) == u roundtrip
np.random.seed(42)
u_test = np.random.randn(128)
u_test = u_test / np.linalg.norm(u_test) * 0.85 # norm 0.85
v_test = np.random.randn(128)
v_test = v_test / np.linalg.norm(v_test) * 0.90 # norm 0.90

x_tangent = log0(u_test)
y_tangent = log0(v_test)

u_recovered = exp0(x_tangent)
v_recovered = exp0(y_tangent)

roundtrip_err_u = np.max(np.abs(u_test - u_recovered))
roundtrip_err_v = np.max(np.abs(v_test - v_recovered))
print(f"Roundtrip max error u: {roundtrip_err_u:.16e}")
print(f"Roundtrip max error v: {roundtrip_err_v:.16e}")

# Test 1.2: Exact distance vs Reconstructed via Exp0
d_exact = poincare_dist_exact(u_test, v_test)
d_reconstructed = poincare_dist_reconstructed(x_tangent, y_tangent)
reconstruction_diff = abs(d_exact - d_reconstructed)
print(f"Exact Poincaré Distance:         {d_exact:.12f}")
print(f"Reconstructed Distance (Exp0):   {d_reconstructed:.12f}")
print(f"Reconstruction Absolute Diff:    {reconstruction_diff:.16e}")

# Test 1.3: Tangent space approximation without double-scaling
d_tangent_approx = np.linalg.norm(x_tangent - y_tangent)
print(f"Tangent Space Distance ||x - y||: {d_tangent_approx:.12f}")

# Near-origin behavior check
u_near = np.array([0.01, 0.02])
v_near = np.array([-0.01, 0.015])
d_near_exact = poincare_dist_exact(u_near, v_near)
d_near_tangent = np.linalg.norm(log0(u_near) - log0(v_near))
print(f"Near-origin exact dist:          {d_near_exact:.12f}")
print(f"Near-origin tangent dist:        {d_near_tangent:.12f}")
print(f"Near-origin rel diff:            {abs(d_near_exact - d_near_tangent)/d_near_exact:.6%}")

task1_pass = (roundtrip_err_u < 1e-14) and (reconstruction_diff < 1e-14)
print(f"TASK 1 RESULT: {'PASS' if task1_pass else 'FAIL'}")


# ==========================================
# TASK 2: Table 1.3 Latency Budget Verification
# ==========================================
print("\n--- TASK 2: Table 1.3 Latency Budget Verification ---")

micro_phases = [
    ("Ingress & Auth", 15, 30),
    ("TEE State Prep", 25, 50),
    ("Vector Retrieval", 35, 70),
    ("TEE-ORAM Shuffle", 45, 100),
    ("UA-MCTS Rollout", 230, 400),
    ("GPU Network RTT", 10, 20),
    ("GPU TTFT", 350, 450),
    ("Speculative Stream", 450, 600),
    ("Verification Gate", 20, 40),
    ("Egress Streaming", 20, 40)
]

target_sum = sum(p[1] for p in micro_phases)
ceiling_sum = sum(p[2] for p in micro_phases)
pre_streaming_target_sum = sum(p[1] for p in micro_phases[:7])

print(f"Sum of Target SLAs:             {target_sum} ms (Stated target: 1200 ms)")
print(f"Sum of Hard Ceilings:           {ceiling_sum} ms (Stated ceiling: 1800 ms)")
print(f"Sum of Pre-Streaming Targets (1-7): {pre_streaming_target_sum} ms (SLA-01 threshold: <= 750 ms)")

task2_pass = (target_sum == 1200) and (ceiling_sum == 1800) and (pre_streaming_target_sum <= 750)
print(f"TASK 2 RESULT: {'PASS' if task2_pass else 'FAIL'}")


# ==========================================
# TASK 3: SymPy CAS verify_step_transition Verification
# ==========================================
print("\n--- TASK 3: SymPy CAS verify_step_transition Logic Verification ---")

TRANSFORMATIONS = standard_transformations + (
    implicit_multiplication_application,
    convert_xor,
)

import re

def _sanitize_latex_fallback(s: str) -> str:
    s = s.strip()
    while r"\frac" in s:
        s = re.sub(r"\\frac\s*\{([^}]+)\}\s*\{([^}]+)\}", r"((\1)/(\2))", s)
    s = re.sub(r"\\sqrt\s*\{([^}]+)\}", r"sqrt(\1)", s)
    s = re.sub(r"\\(cdot|times)\b", "*", s)
    s = re.sub(r"\\([a-zA-Z]+)", r"\1", s)
    return s

def parse_single_expression(expr_str: str):
    expr_str = expr_str.strip()
    if expr_str.startswith("$$") and expr_str.endswith("$$"):
        expr_str = expr_str[2:-2].strip()
    elif expr_str.startswith("$") and expr_str.endswith("$"):
        expr_str = expr_str[1:-1].strip()
    elif expr_str.startswith(r"\(") and expr_str.endswith(r"\)"):
        expr_str = expr_str[2:-2].strip()
    elif expr_str.startswith(r"\[") and expr_str.endswith(r"\]"):
        expr_str = expr_str[2:-2].strip()

    if "\\" in expr_str:
        try:
            from sympy.parsing.latex import parse_latex
            return parse_latex(expr_str)
        except Exception:
            expr_str = _sanitize_latex_fallback(expr_str)

    return parse_expr(expr_str, transformations=TRANSFORMATIONS)

def parse_math_step(step_str: str):
    step_str = step_str.strip()
    if "=" in step_str:
        parts = step_str.split("=", 1)
        lhs = parse_single_expression(parts[0])
        rhs = parse_single_expression(parts[1])
        return Eq(lhs, rhs)
    return parse_single_expression(step_str)

def verify_step_transition(step_prev_str: str, step_next_str: str) -> dict:
    try:
        e1 = parse_math_step(step_prev_str)
        e2 = parse_math_step(step_next_str)

        if isinstance(e1, Eq) and isinstance(e2, Eq):
            symbols = sorted(list(e1.free_symbols.union(e2.free_symbols)), key=lambda s: s.name)
            if symbols:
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
                diff = simplify((e1.lhs - e1.rhs) - (e2.lhs - e2.rhs))
                if diff == 0:
                    return {"status": "VALID", "discrepancy": None, "comparison_type": "EQUATION_CONSTANT"}
                else:
                    return {
                        "status": "DISCREPANCY_DETECTED",
                        "comparison_type": "EQUATION_CONSTANT",
                        "residual_difference": str(diff)
                    }

        elif isinstance(e1, Eq) or isinstance(e2, Eq):
            return {
                "status": "DISCREPANCY_DETECTED",
                "error_msg": "Construct mismatch: step transition contains an equation and a raw expression."
            }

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
        import traceback
        traceback.print_exc()
        return {"status": "PARSE_ERROR", "error_msg": str(e)}

# Execute test cases for Task 3
test_cases_t3 = [
    ("3x + 7 = 22", "3x = 15", "VALID"),
    ("3x + 7 = 22", "3x = 14", "DISCREPANCY_DETECTED"),
    ("(x + 1)^2", "x^2 + 2x + 1", "VALID"),
    (r"\frac{x}{2} + 1 = 3", r"\frac{x}{2} = 2", "VALID"),
    ("3x + 7 = 22", "3x + 7", "DISCREPANCY_DETECTED"),
    ("x^2 - 4 = 0", "(x-2)(x+2) = 0", "VALID")
]

task3_results = []
for p, n, expected in test_cases_t3:
    res = verify_step_transition(p, n)
    status = res.get("status")
    passed = (status == expected)
    task3_results.append(passed)
    print(f"Test ('{p}' -> '{n}'): expected {expected}, got {status} -> {'PASS' if passed else 'FAIL'}")

task3_pass = all(task3_results)
print(f"TASK 3 RESULT: {'PASS' if task3_pass else 'FAIL'}")


# ==========================================
# TASK 4: Hedges' g, pyKT DKT/AKT & NTKT SDS Verification
# ==========================================
print("\n--- TASK 4: Hedges' g, pyKT, and NTKT SDS_t Verification ---")

# 4.1 Hedges' g calculation and Monte Carlo test
nT, nC = 20, 20
J_exact = 1.0 - 3.0 / (4.0 * (nT + nC - 2) - 1)
print(f"Hedges J factor for nT=20, nC=20: {J_exact:.6f} (Expected: ~0.980132)")

# Monte Carlo simulation (B=20,000 runs)
B = 20000
true_delta = 0.50
d_uncorrected = []
g_corrected = []

for _ in range(B):
    xT = np.random.normal(loc=true_delta, scale=1.0, size=nT)
    xC = np.random.normal(loc=0.0, scale=1.0, size=nC)
    sT_sq = np.var(xT, ddof=1)
    sC_sq = np.var(xC, ddof=1)
    s_pooled = math.sqrt(((nT - 1)*sT_sq + (nC - 1)*sC_sq) / (nT + nC - 2))
    d = (np.mean(xT) - np.mean(xC)) / s_pooled
    g = J_exact * d
    d_uncorrected.append(d)
    g_corrected.append(g)

mean_d = np.mean(d_uncorrected)
mean_g = np.mean(g_corrected)
print(f"True Effect Delta:            {true_delta:.4f}")
print(f"Mean Uncorrected Cohen's d:   {mean_d:.4f} (Bias: {mean_d - true_delta:+.4f})")
print(f"Mean Corrected Hedges' g*:    {mean_g:.4f} (Bias: {mean_g - true_delta:+.4f})")

# 4.2 NTKT SDS_t formula monotonicity test
def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

def compute_sds(ppl, ppl_base, delta_agree, phi, w1=0.5, w2=0.3, w3=0.2):
    z = w1 * (ppl - ppl_base) + w2 * delta_agree - w3 * phi
    return sigmoid(z)

sds_low = compute_sds(ppl=10.0, ppl_base=10.0, delta_agree=0.0, phi=0.5)
sds_high_agree = compute_sds(ppl=10.0, ppl_base=10.0, delta_agree=2.0, phi=0.0)
sds_high_ppl = compute_sds(ppl=25.0, ppl_base=10.0, delta_agree=0.0, phi=0.0)

print(f"SDS baseline:                 {sds_low:.4f}")
print(f"SDS with high agreement:      {sds_high_agree:.4f}")
print(f"SDS with high perplexity:     {sds_high_ppl:.4f}")

task4_pass = (abs(J_exact - 0.98013245) < 1e-5) and (abs(mean_g - true_delta) < abs(mean_d - true_delta)) and (sds_high_agree > sds_low)
print(f"TASK 4 RESULT: {'PASS' if task4_pass else 'FAIL'}")

# ==========================================
# SUMMARY
# ==========================================
all_pass = task1_pass and task2_pass and task3_pass and task4_pass
print(f"\n==========================================")
print(f"ALL RE-CHECK TASKS PASSED: {all_pass}")
print(f"==========================================")
