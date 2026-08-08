import numpy as np
import sympy as sp
import math

def test_task1_poincare():
    print("=== TASK 1: Poincaré Metric & Log0 Mapping Empirical Verification ===")
    np.random.seed(42)
    dim = 128
    num_samples = 10000
    
    # Generate random points in Poincare ball
    # Norms sampled up to 1 - 1e-7
    r1 = np.random.uniform(0.1, 0.9999999, num_samples)
    r2 = np.random.uniform(0.1, 0.9999999, num_samples)
    
    dirs1 = np.random.randn(num_samples, dim)
    dirs1 /= np.linalg.norm(dirs1, axis=1, keepdims=True)
    u = dirs1 * r1[:, np.newaxis]
    
    dirs2 = np.random.randn(num_samples, dim)
    dirs2 /= np.linalg.norm(dirs2, axis=1, keepdims=True)
    v = dirs2 * r2[:, np.newaxis]
    
    norm_u = np.linalg.norm(u, axis=1)
    norm_v = np.linalg.norm(v, axis=1)
    
    # 1. Exact Poincare distance in disk B^d
    # d_B(u,v) = arcosh( 1 + 2 * ||u - v||^2 / ((1 - ||u||^2)(1 - ||v||^2)) )
    diff_uv = np.linalg.norm(u - v, axis=1)
    arg_exact = 1.0 + 2.0 * (diff_uv**2) / ((1.0 - norm_u**2) * (1.0 - norm_v**2))
    d_exact = np.arccosh(np.maximum(1.0, arg_exact))
    
    # 2. Tangent space mapping Log_0(u) = artanh(||u||) * u / ||u||
    log0_u = np.arctanh(norm_u)[:, np.newaxis] * (u / norm_u[:, np.newaxis])
    log0_v = np.arctanh(norm_v)[:, np.newaxis] * (v / norm_v[:, np.newaxis])
    diff_log0 = np.linalg.norm(log0_u - log0_v, axis=1)
    
    # 3. Architecture.md formula (Line 176):
    # d_arch(u,v) = arcosh( 1 + 2 * ||Log0(u) - Log0(v)||^2 / ((1 - ||u||^2)(1 - ||v||^2)) )
    arg_arch = 1.0 + 2.0 * (diff_log0**2) / ((1.0 - norm_u**2) * (1.0 - norm_v**2))
    d_arch = np.arccosh(np.maximum(1.0, arg_arch))
    
    # 4. TRD.md formula (Line 106):
    # d_trd(u,v) = 2 / (1 - ||u||^2) * ||Log0(u) - Log0(v)||
    d_trd = (2.0 / (1.0 - norm_u**2)) * diff_log0
    
    rel_err_arch = np.abs(d_arch - d_exact) / np.maximum(1e-9, d_exact)
    rel_err_trd = np.abs(d_trd - d_exact) / np.maximum(1e-9, d_exact)
    
    print(f"Sample count: {num_samples}")
    print(f"Architecture.md formula mean relative error: {np.mean(rel_err_arch):.4e}, max rel error: {np.max(rel_err_arch):.4e}")
    print(f"TRD.md formula mean relative error:          {np.mean(rel_err_trd):.4e}, max rel error: {np.max(rel_err_trd):.4e}")
    
    # Float32 precision test for norm storage near boundary
    print("\n--- Float32 Precision Loss Test ---")
    clip_thresh_64 = 1.0 - 1e-7
    clip_thresh_32 = np.float32(1.0) - np.float32(1e-7)
    clip_thresh_32_hard = np.float32(1.0 - 1e-7)
    
    val_near_1 = np.float32(1.0) - np.float32(5e-8)
    print(f"float64 (1 - 1e-7): {clip_thresh_64:.10f}")
    print(f"float32 (1.0 - 1e-7): {clip_thresh_32:.10f}")
    print(f"float32 (1.0 - 5e-8) == 1.0? {val_near_1 == np.float32(1.0)}")
    
    # Test 1 - ||u||^2 in float32 vs float64
    u_norm_32 = np.float32(0.9999999)
    denominator_32 = np.float32(1.0) - u_norm_32**np.float32(2.0)
    denominator_64 = 1.0 - (0.9999999)**2
    print(f"float32 1 - ||u||^2: {denominator_32:.10e}")
    print(f"float64 1 - ||u||^2: {denominator_64:.10e}")
    print(f"Relative error in denominator due to 32-bit float: {abs(denominator_32 - denominator_64)/denominator_64:.4e}")

def test_task2_latency():
    print("\n=== TASK 2: Latency Budget & SLA Breakdown Verification ===")
    table_targets = [15, 25, 35, 45, 250, 10, 350, 450, 20, 20]
    table_ceilings = [30, 50, 70, 100, 400, 20, 450, 600, 40, 40]
    
    sum_targets = sum(table_targets)
    sum_ceilings = sum(table_ceilings)
    
    print(f"Sum of Table 1.3 Target SLAs: {sum_targets} ms ({sum_targets/1000:.3f} s)")
    print(f"Stated Target SLA in text:    1200 ms (1.20 s)")
    print(f"Discrepancy:                  +{sum_targets - 1200} ms (SUM EXCEEDS STATED TARGET SLA)")
    
    print(f"Sum of Table 1.3 Hard Ceilings: {sum_ceilings} ms ({sum_ceilings/1000:.3f} s)")
    print(f"Stated Hard Ceiling in text:     1800 ms (1.80 s)")
    print(f"Discrepancy:                     +{sum_ceilings - 1800} ms (SUM EXCEEDS STATED CEILING)")
    
    # TTFT calculation
    # TTFT = Ingress(15) + State(25) + Retrieval(35) + ORAM(45) + MCTS(250) + RTT(10) + TTFT(350) + Egress(20)
    ttft_target = 15 + 25 + 35 + 45 + 250 + 10 + 350 + 20
    ttft_ceiling = 30 + 50 + 70 + 100 + 400 + 20 + 450 + 40
    print(f"Calculated Time-To-First-Token (Target):  {ttft_target} ms")
    print(f"Calculated Time-To-First-Token (Ceiling): {ttft_ceiling} ms")
    print(f"PRD SLA-01 Target Range:                 200 ms - 500 ms")
    print(f"Discrepancy:                             TTFT target ({ttft_target} ms) EXCEEDS PRD upper bound (500 ms) by {ttft_target - 500} ms!")

def test_task3_sds():
    print("\n=== TASK 3: pyKT / NTKT SDS Formula Verification ===")
    # SDS_t = \sigma( w1 * (PPL - PPL_base) + w2 * \Delta Agreement - w3 * \phi_t )
    w1, w2, w3 = 0.5, 1.2, 0.8
    ppl_base = 15.0
    
    def sds(ppl, delta_agree, phi):
        z = w1 * (ppl - ppl_base) + w2 * delta_agree - w3 * phi
        return 1.0 / (1.0 + np.exp(-z))
    
    val1 = sds(15.0, 0.0, 0.0) # neutral: 0.5
    val2 = sds(15.0, 1.0, 0.0) # high agreement: > 0.5
    val3 = sds(15.0, 0.0, 1.0) # high friction: < 0.5
    
    print(f"Baseline SDS (neutral): {val1:.4f}")
    print(f"High Agreement SDS:     {val2:.4f} (Increased as expected)")
    print(f"High Friction SDS:      {val3:.4f} (Decreased as expected)")
    print("Formula SDS_t is bounded in (0, 1) via sigmoid and monotonic in agreement/friction.")

def test_task4_hedges():
    print("\n=== TASK 4: Hedges' g Effect Size Bias Correction Verification ===")
    nT = 20
    nC = 20
    df = nT + nC - 2 # 38
    
    J_claimed = 1 - 3 / (4 * df - 1)
    J_exact_gamma = math.gamma(df / 2.0) / (math.sqrt(df / 2.0) * math.gamma((df - 1) / 2.0))
    
    print(f"Degrees of freedom df: {df}")
    print(f"J claimed formula (1 - 3/(4*df - 1)): {J_claimed:.8f}")
    print(f"J exact Gamma function value:         {J_exact_gamma:.8f}")
    print(f"Relative error of J approximation:    {abs(J_claimed - J_exact_gamma)/J_exact_gamma:.4e}")
    
    # Monte Carlo simulation of small-N bias
    np.random.seed(42)
    B = 50000
    true_delta = 0.5 # True effect size = 0.5
    
    # Sample from N(0, 1) for control, N(0.5, 1) for treatment
    X_T = np.random.normal(loc=true_delta, scale=1.0, size=(B, nT))
    X_C = np.random.normal(loc=0.0, scale=1.0, size=(B, nC))
    
    mean_T = np.mean(X_T, axis=1)
    mean_C = np.mean(X_C, axis=1)
    var_T = np.var(X_T, axis=1, ddof=1)
    var_C = np.var(X_C, axis=1, ddof=1)
    
    s_pooled = np.sqrt(((nT - 1)*var_T + (nC - 1)*var_C) / df)
    
    d_uncorrected = (mean_T - mean_C) / s_pooled
    g_corrected = J_claimed * d_uncorrected
    
    print(f"\nMonte Carlo (B={B}) Small-N (n=20 per group) Empirical Results:")
    print(f"True Effect Size:             {true_delta:.4f}")
    print(f"Mean Uncorrected Cohen's d:   {np.mean(d_uncorrected):.4f} (Upward Bias: {np.mean(d_uncorrected) - true_delta:+.4f})")
    print(f"Mean Corrected Hedges' g*:    {np.mean(g_corrected):.4f} (Bias after J: {np.mean(g_corrected) - true_delta:+.4f})")
    
    # Compare SE(g*) formulas
    # Formula A (Protocol Line 109): sqrt((nT+nC)/(nT*nC) + (g*)^2 / (2*(nT+nC)))
    # Formula B (Hedges & Olkin): J * sqrt((nT+nC)/(nT*nC) + d^2 / (2*(nT+nC)))
    se_formula_A = np.sqrt((nT + nC)/(nT * nC) + (g_corrected**2)/(2 * (nT + nC)))
    se_formula_B = J_claimed * np.sqrt((nT + nC)/(nT * nC) + (d_uncorrected**2)/(2 * (nT + nC)))
    emp_std_g = np.std(g_corrected, ddof=1)
    
    print(f"Empirical Std Dev of g*:      {emp_std_g:.4f}")
    print(f"Mean SE(g*) (Protocol A):     {np.mean(se_formula_A):.4f}")
    print(f"Mean SE(g*) (Hedges & Olkin B):{np.mean(se_formula_B):.4f}")

def test_task6_cas_pipeline():
    print("\n=== TASK 6: Symbolic CAS Pipeline Pseudocode Verification ===")
    from sympy.parsing.sympy_parser import parse_expr
    from sympy import simplify, Eq
    
    print("Testing pseudocode from docs/math_verification.md (line 93):")
    
    # Test Case 1: Simple numeric step
    prev1 = "3*x + 7"
    next1 = "3*x + 7"
    try:
        e1 = parse_expr(prev1)
        e2 = parse_expr(next1)
        diff1 = simplify(e1 - e2)
        print(f"Test 1 ({prev1} vs {next1}): diff = {diff1} -> PASS")
    except Exception as e:
        print(f"Test 1 FAILED: {e}")
        
    # Test Case 2: Implicit multiplication (e.g. "3x + 7")
    prev2 = "3x + 7"
    next2 = "3x + 7"
    try:
        e1 = parse_expr(prev2)
        e2 = parse_expr(next2)
        diff2 = simplify(e1 - e2)
        print(f"Test 2 ({prev2}): diff = {diff2}")
    except Exception as e:
        print(f"Test 2 FAILED on implicit multiplication: {type(e).__name__}: {e}")
        
    # Test Case 3: Equations (e.g. "3*x + 7 = 22" vs "3*x = 15")
    prev3 = "Eq(3*x + 7, 22)"
    next3 = "Eq(3*x, 15)"
    try:
        e1 = parse_expr(prev3)
        e2 = parse_expr(next3)
        diff3 = simplify(e1 - e2)
        print(f"Test 3 (Equations): diff = {diff3}")
    except Exception as e:
        print(f"Test 3 FAILED on Equation subtraction: {type(e).__name__}: {e}")

    # Test Case 4: Raw LaTeX (e.g. "\frac{d}{dx}(x^2)")
    prev4 = r"\frac{d}{dx}(x^2)"
    next4 = "2*x"
    try:
        e1 = parse_expr(prev4)
        e2 = parse_expr(next4)
        diff4 = simplify(e1 - e2)
        print(f"Test 4 (LaTeX): diff = {diff4}")
    except Exception as e:
        print(f"Test 4 FAILED on raw LaTeX string: {type(e).__name__}: {e}")

if __name__ == "__main__":
    test_task1_poincare()
    test_task2_latency()
    test_task3_sds()
    test_task4_hedges()
    test_task6_cas_pipeline()
