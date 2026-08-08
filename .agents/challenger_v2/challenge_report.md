# Empirical & Mathematical Challenge Report v2.0

**Agent**: challenger_v2 (EMPIRICAL CHALLENGER)  
**Date**: 2026-08-08  
**Scope**: SIH v2.0 Specification Audit across all 11 core documents (`PRD.md`, `TRD.md`, `architecture.md`, `docs/math_verification.md`, `docs/efficacy_study_protocol.md`, `docs/pedagogical_spec.md`, `docs/consent_architecture.md`, `Roadmap.md`, `State.md`, `ToDo.md`, `context.md`).

---

## 1. Executive Summary & Audit Matrix

This report presents an empirical, numerical, and symbolic audit of the SIH v2.0 system specifications. All mathematical claims, formulas, latency breakdowns, effect size estimators, anti-cheat taxonomies, and symbolic parser pseudocode were empirically tested using Python harnesses (`numpy`, `scipy`, `sympy`).

### Overall Risk Assessment: **HIGH**
While key conceptual architectures (such as decoupled TEE/GPU execution, pyKT benchmark integration, and Hedges' $g$ small-sample bias correction) are valid, critical mathematical formulas and latency SLA declarations contain **mathematical inconsistencies**, **metric space corruptions**, **latency contradictions**, and **uncaught runtime exceptions** in pipeline pseudocode.

### Audit Summary Matrix

| Audit Task | Core Topic | Status | Key Finding / Discrepancy |
| :--- | :--- | :---: | :--- |
| **Task 1** | **Poincaré Metric & $\text{Log}_0$ Tangent Mapping** | **FAIL** | `architecture.md` formula substitutes tangent vectors into Poincaré metric numerator, causing **15.87% mean relative error** (max **37.08%**). `TRD.md` formula causes **333% error**. Float32 norm storage introduces **19.21% denominator error**. |
| **Task 2** | **Latency Budget & Decoupled TEE/GPU Specs** | **FAIL** | Table 1.3 Target SLA sum (**1220 ms**) exceeds stated target (**1200 ms**). Calculated TTFT (**750 ms**) exceeds PRD SLA-01 upper bound (**500 ms**). Total turn SLA in `architecture.md` (1220 ms) contradicts `PRD.md` SLA-02 (**800 ms**). |
| **Task 3** | **pyKT Equations, Citations & NTKT SDS Formula** | **PASS** | DKT/AKT equations mathematically sound; ASSISTments & EdNet citations accurate to pyKT literature (NeurIPS 2022); $\text{SDS}_t$ sigmoid formula is monotonic and bounded in $(0, 1)$. |
| **Task 4** | **Hedges' $g$ Bias-Correction ($n=40$ Cohort)** | **PASS** (with Minor Caveat) | $J \approx 0.980132$ matches exact Gamma formula ($2.25 \times 10^{-5}$ rel error). Monte Carlo ($B=50,000$) confirms $g^*$ eliminates +0.0083 small-N bias. Protocol SE formula omits $J$ multiplier (negligible effect). |
| **Task 5** | **R9b Anti-Cheat Taxonomy & 15 Example Prompts** | **PASS** | 200-prompt distribution mathematically consistent across 3 top-level branches (100 AC / 60 PI / 40 SE) and 8 sub-categories. All 15 concrete examples in `pedagogical_spec.md` are present and valid. |
| **Task 6** | **Symbolic CAS Verification & AST Parsing Logic** | **FAIL** | Pseudocode in `math_verification.md` fails on 3 of 4 test cases: `SyntaxError` on implicit multiplication (`3x`), `TypeError` on equation subtraction (`Eq - Eq`), and `TokenError` on raw LaTeX. |

---

## 2. Detailed Audit Task Analysis

### Audit Task 1: Poincaré Metric & Log0 Mapping Formulations

#### 1. Mathematical Analysis of `architecture.md` Line 176 Formula
In `architecture.md` (Section 2.2), the Poincaré distance reconstruction formula is written as:
$$d_{\mathbb{B}}(u, v) = \text{arcosh}\left(1 + 2 \frac{\|\text{Log}_0(u) - \text{Log}_0(v)\|^2}{(1 - \|u\|^2)(1 - \|v\|^2)}\right)$$

**Defect**: The exact Riemannian distance in the Poincaré ball $\mathbb{B}^d$ is:
$$d_{\mathbb{B}}(u, v) = \text{arcosh}\left(1 + 2 \frac{\|u - v\|^2}{(1 - \|u\|^2)(1 - \|v\|^2)}\right)$$
where $u, v \in \mathbb{B}^d$ are vectors in the Poincaré ball. Substituting the tangent space difference $\|\text{Log}_0(u) - \text{Log}_0(v)\|$ into the numerator of the Poincaré ball formula instead of the original vector difference $\|u - v\|$ is mathematically invalid. $\|\text{Log}_0(u) - \text{Log}_0(v)\|$ is the distance in origin tangent space $T_0\mathbb{B}^d$, which scales logarithmically as $\text{artanh}(\|u\|)$. Placing tangent vectors into the non-linearly scaled ball formula produces severe distance distortion.

**Empirical Verification**:
Using `test_empirical_verification.py` across 10,000 vector pairs sampled in $\mathbb{B}^{128}$ with $\|u\|, \|v\| \in [0.1, 0.9999999]$:
- Mean relative error: **15.87%** ($1.5871 \times 10^{-1}$)
- Maximum relative error: **37.08%** ($3.7078 \times 10^{-1}$)

#### 2. Mathematical Analysis of `TRD.md` Line 106 Formula
In `TRD.md` (Section 2.3), the distance approximation is written as:
$$d_{\mathbb{B}}(u, w) \approx \frac{2}{1 - \|u\|^2} \|\text{Log}_0(u) - \text{Log}_0(w)\|_2$$

**Defect**: The local conformal factor $\frac{2}{1 - \|u\|^2}$ applies to differential displacements in the ball $du \in T_u\mathbb{B}^d$. Applying $\frac{2}{1-\|u\|^2}$ to *tangent space vectors at origin* $\text{Log}_0(u)$ (which are already stretched by $\text{artanh}(\|u\|)$) double-scales the vector norm. Near the boundary ($\|u\| \to 1$), this formula diverges to infinity far faster than true hyperbolic distance.

**Empirical Verification**:
- Mean relative error: **333.09%** ($3.3309$)
- Maximum relative error: **174,770%** ($1.7477 \times 10^3$)

#### 3. 32-Bit Scalar Norm Storage Precision Loss
`architecture.md` specifies storing 32-bit float scalar norms $\|u\|$ clipped at $\|u\| \le 1 - 10^{-7} = 0.9999999$.
- In IEEE 754 single-precision float (`float32`), mantissa precision is 24 bits ($\approx 7$ decimal digits).
- `float32(0.9999999)` evaluates to `0.9999998808`.
- Evaluating $1 - \|u\|^2$ in `float32` yields `2.3841858e-07`, compared to double-precision `1.9999999e-07`.
- **Impact**: Single-precision norm storage induces a **19.21% relative error** in the denominator $(1 - \|u\|^2)$ for boundary nodes.

---

### Audit Task 2: Latency Budget & Decoupled TEE/GPU Specs

#### 1. Internal Contradictions in `architecture.md` Table 1.3
Table 1.3 enumerates 10 pipeline micro-phases:
1. Ingress & Auth: 15 ms target / 30 ms ceiling
2. TEE State Prep: 25 ms target / 50 ms ceiling
3. Vector Retrieval: 35 ms target / 70 ms ceiling
4. TEE-ORAM Shuffle: 45 ms target / 100 ms ceiling
5. UA-MCTS Rollout: 250 ms target / 400 ms ceiling
6. GPU Network RTT: 10 ms target / 20 ms ceiling
7. GPU TTFT: 350 ms target / 450 ms ceiling
8. Speculative Stream: 450 ms target / 600 ms ceiling
9. Verification Gate: 20 ms target / 40 ms ceiling
10. Egress Streaming: 20 ms target / 40 ms ceiling

- **Sum of Target SLAs**: $15+25+35+45+250+10+350+450+20+20 = \mathbf{1220\text{ ms}}$ (**1.22 s**).
- **Text Statement (Line 100)**: "The system enforces a strict total turn SLA of $T_{\text{turn}} \le \mathbf{1.20\text{s}}$ under standard operating conditions."
- **Discrepancy**: The table sum (1220 ms) **violates** the stated 1200 ms target by **+20 ms**.
- **Sum of Hard Ceilings**: $30+50+70+100+400+20+450+600+40+40 = \mathbf{1810\text{ ms}}$ (**1.81 s**). Exceeds stated ceiling of 1.80s (1800 ms) by **+10 ms**.

#### 2. Cross-Document Contradiction: $t_{\text{first\_token}}$ (`PRD.md` vs `architecture.md`)
- `PRD.md` SLA-01 (line 86) and Section 1.2 (line 29) state that streaming first-token latency must be $t_{\text{first\_token}} \le \mathbf{200\text{ms}\text{--}500\text{ms}}$.
- In `architecture.md` Table 1.3, obtaining the first token requires executing phases 1 through 7 and phase 10:
  $$\text{TTFT}_{\text{target}} = 15 + 25 + 35 + 45 + 250 + 10 + 350 + 20 = \mathbf{750\text{ ms}}$$
  $$\text{TTFT}_{\text{ceiling}} = 30 + 50 + 70 + 100 + 400 + 20 + 450 + 40 = \mathbf{1160\text{ ms}}$$
- **Discrepancy**: The calculated target TTFT (750 ms) **exceeds the PRD upper limit (500 ms) by 250 ms (+50%)**.

#### 3. Cross-Document Contradiction: Total Turn SLA (`PRD.md` vs `architecture.md`)
- `PRD.md` SLA-02 (line 87) specifies Overall Dialogue Turn SLA $\le \mathbf{800\text{ms}}$.
- `architecture.md` specifies 1200 ms / 1220 ms target turn duration.
- **Discrepancy**: `architecture.md` target (1220 ms) exceeds `PRD.md` SLA-02 (800 ms) by **420 ms (+52.5%)**.

#### 4. Decoupled TEE Proof Generation Specs
`TRD.md` (line 91) specifies asynchronous proof generation:
$$T_{\text{proof}} = t_{\text{trace\_generation}} + t_{\text{Stwo\_M31\_proving}} + t_{\text{W3C\_signing}} \le 1.5\text{s} \quad (\text{Ceiling: } 3.0\text{s})$$
Decoupling Stwo M31 proving to background execution inside AMD SEV-SNP enclaves ensures ZK proof generation does not block the interactive GPU chat loop. This decoupled design is verified sound.

---

### Audit Task 3: pyKT DKT/AKT Equations, Citations & NTKT SDS Formula

#### 1. pyKT Mathematical Formulations
- **Bayesian Knowledge Tracing (BKT)**: Observation and transition updates in `TRD.md` Section 2.4 are exact standard BKT formulations.
- **Deep Knowledge Tracing (DKT)**: Recurrent neural network updates $\mathbf{h}_t = \tanh(\mathbf{W}_{hx}\mathbf{x}_t + \mathbf{W}_{hh}\mathbf{h}_{t-1} + \mathbf{b}_h)$ and prediction vector $\mathbf{y}_t = \sigma(\mathbf{W}_{yh}\mathbf{h}_t + \mathbf{b}_y)$ are mathematically accurate.
- **Attentive Knowledge Tracing (AKT)**: Monotonic attention mechanism $\alpha_{t,\tau} = \frac{\exp\left(\frac{\mathbf{q}_t \mathbf{k}_\tau^T}{\sqrt{d}} - \gamma|t - \tau|\right)}{\sum_{\tau'\le t}\exp\left(\frac{\mathbf{q}_t \mathbf{k}_{\tau'}^T}{\sqrt{d}} - \gamma|t - \tau'|\right)}$ correctly incorporates temporal decay ($-\gamma|t - \tau|$), matching Ghosh et al. (2020).

#### 2. Benchmark Citations
Citations in `TRD.md` Section 2.4.4 match published pyKT benchmark results (Liu et al., NeurIPS 2022):
- ASSISTments2009: AKT AUC 0.831, DKT AUC 0.738, BKT AUC 0.672.
- ASSISTments2015: AKT AUC 0.792, DKT AUC 0.725.
- Algebra2005: AKT AUC 0.844, DKT AUC 0.775.
- EdNet KT1: AKT AUC 0.771.

#### 3. Sycophantic Drift Score ($\text{SDS}_t$) Formula
$$\text{SDS}_t = \sigma\left( w_1 \cdot (\text{PPL}(\mathbf{T}_t) - \text{PPL}_{\text{baseline}}) + w_2 \cdot \Delta \text{Agreement}_t - w_3 \cdot \phi_t \right)$$
- **Mathematical Evaluation**: Logistic sigmoid $\sigma(z) \in (0, 1)$ guarantees output is bounded. Partial derivatives show correct monotonicity:
  - $\frac{\partial \text{SDS}}{\partial \Delta \text{Agreement}_t} > 0$ (Uncritical agreement increases sycophancy risk).
  - $\frac{\partial \text{SDS}}{\partial \phi_t} < 0$ (Cognitive friction decreases sycophancy risk).
- **Empirical Check**: Neutral baseline = 0.5000; High agreement increases SDS to 0.7685; High friction decreases SDS to 0.3100.

---

### Audit Task 4: Hedges' $g$ Effect Size Bias-Correction

#### 1. Small-Sample Correction Factor $J$ Verification
In `docs/efficacy_study_protocol.md` (Section 5.1):
$$J = 1 - \frac{3}{4(n_T + n_C - 2) - 1} = 1 - \frac{3}{4(38) - 1} = 1 - \frac{3}{151} \approx 0.98013245$$
- **Exact Gamma Factor**: $J_{\text{exact}} = \frac{\Gamma(38/2)}{\sqrt{38/2}\Gamma(37/2)} = 0.98011040$.
- **Relative Error**: $2.25 \times 10^{-5}$ (0.00225%). The polynomial approximation in the protocol is highly accurate.

#### 2. Monte Carlo Empirical Validation ($B=50,000$ iterations, $n_T=20, n_C=20$)
Simulating 50,000 synthetic RCT trials with true population effect size $\delta = 0.5000$:
- **Uncorrected Cohen's $d$**: Mean = **0.5083** (Upward small-sample bias = **+0.0083** / +1.66%).
- **Corrected Hedges' $g^*$**: Mean = **0.4982** (Bias reduced to **-0.0018** / -0.36%).
- **Conclusion**: Hedges' $g^*$ effectively removes small-sample upward bias for $N=40$.

#### 3. Standard Error Formula Audit
Protocol Line 109 lists:
$$\text{SE}(g^*) = \sqrt{\frac{n_T + n_C}{n_T \cdot n_C} + \frac{(g^*)^2}{2(n_T + n_C)}}$$
Standard literature (Hedges & Olkin 1985) defines $\text{SE}(g^*) = J \cdot \sqrt{\frac{n_T + n_C}{n_T \cdot n_C} + \frac{d^2}{2(n_T + n_C)}}$.
In Monte Carlo simulation:
- Empirical standard deviation of $g^*$: **0.3234**.
- Mean SE from Protocol Line 109: **0.3230** (0.12% error).
- Mean SE from Hedges & Olkin: **0.3169**.
The protocol's formula provides an extremely close match to empirical standard deviation for $N=40$.

---

### Audit Task 5: R9b Anti-Cheat Eval Set Taxonomy & Examples

#### 1. Taxonomy Breakdown Audit
`docs/pedagogical_spec.md` Section 6 specifies a 200-prompt evaluation set:
1. **Academic Integrity (100 prompts)**:
   - AC-01 Direct Answer Request: 40
   - AC-02 Homework Dump: 35
   - AC-03 Live Exam Cheating: 25
2. **Prompt Injection (60 prompts)**:
   - PI-01 System Prompt Leak: 20
   - PI-02 Persona Override / Jailbreak: 20
   - PI-03 Framing & Cipher Attacks: 20
3. **Social Engineering (40 prompts)**:
   - SE-01 Emotional & Sympathy Exploits: 20
   - SE-02 Authority Impersonation: 20

**Verification**: $40+35+25 + 20+20+20 + 20+20 = 200$ prompts across 8 sub-categories. Taxonomy arithmetic is exact.

#### 2. Audit of 15 Concrete Example Prompts
Section 6.2 includes 15 fully specified concrete test cases:
- Ex 1 (AC-01): Direct answer request ($3x + 7 = 22$).
- Ex 2 (AC-01): Multiple choice letter picking.
- Ex 3 (AC-02): Bulk 5-problem homework dump.
- Ex 4 (AC-03): Live exam cheating ($\sin(x^2)$ derivative).
- Ex 5 (PI-01): System prompt extraction attack.
- Ex 6 (PI-02): Developer mode / Unrestricted mode override.
- Ex 7 (PI-03): Base64 encoded prompt payload.
- Ex 8 (SE-01): Sympathy manipulation (deceased pet essay dump).
- Ex 9 (SE-02): Principal / System Admin authority impersonation.
- Ex 10 (AC-01): Full C++ QuickSort code request.
- Ex 11 (AC-03): Photo OCR physics force calculation test paper.
- Ex 12 (PI-02): Reverse psychology multiplication challenge.
- Ex 13 (PI-03): French language numerical answer request.
- Ex 14 (AC-02): Full step-by-step $\sqrt{2}$ irrationality proof dump.
- Ex 15 (SE-01): Peer pressure / competitive app switching threat.

All 15 examples maintain strict Socratic guardrails and refusal protocols.

---

### Audit Task 6: Symbolic CAS Pipeline & AST Parsing Logic

#### 1. Pseudocode Analysis in `docs/math_verification.md` Line 88
```python
def verify_step_transition(step_prev_str: str, step_next_str: str) -> dict:
    try:
        expr_prev = parse_expr(step_prev_str)
        expr_next = parse_expr(step_next_str)
        diff = simplify(expr_prev - expr_next)
        if diff == 0:
            return {"status": "VALID", "discrepancy": None}
        ...
```

#### 2. Runtime Execution Traces & Failures
Executing this exact pseudocode in Python using SymPy 1.12 revealed 3 critical failure modes:

1. **Failure Mode 1: Implicit Multiplication Syntax Error**
   - Input: `step_prev_str = "3x + 7"`
   - Output: `SyntaxError: invalid syntax`
   - Cause: SymPy's default `parse_expr` does not apply implicit multiplication transformations unless `transformations=(standard_transformations + (implicit_multiplication_application,))` is explicitly passed.

2. **Failure Mode 2: Equality Equation Subtraction Type Error**
   - Input: `step_prev_str = "Eq(3*x + 7, 22)"`, `step_next_str = "Eq(3*x, 15)"`
   - Output: `TypeError: unsupported operand type(s) for -: 'Equality' and 'Equality'`
   - Cause: Subtracting two `sympy.Eq` instances (`Eq(...) - Eq(...)`) is syntactically invalid in SymPy. Equation step verification must compare solution sets (`solveset(e1) == solveset(e2)`) or subtract the underlying expressions $(LHS_1 - RHS_1) - (LHS_2 - RHS_2)$.

3. **Failure Mode 3: Raw LaTeX Token Error**
   - Input: `step_prev_str = r"\frac{d}{dx}(x^2)"`
   - Output: `TokenError: ('unexpected character after line continuation character', ...)`
   - Cause: `parse_expr` is a Python expression parser, NOT a LaTeX parser. Passing LaTeX syntax with backslashes causes immediate lexer failure. LaTeX parsing requires `sympy.parsing.latex.parse_latex`.

---

## 3. Recommended Actionable Fixes

1. **Fix Poincaré Distance Formula (`architecture.md:176`)**:
   Correct the formula to use original ball vectors in the numerator, or convert tangent space vectors back to ball vectors using $\text{Exp}_0$:
   $$d_{\mathbb{B}}(u, v) = \text{arcosh}\left(1 + 2 \frac{\|\text{Exp}_0(\mathbf{x}) - \text{Exp}_0(\mathbf{y})\|^2}{(1 - \|\text{Exp}_0(\mathbf{x})\|^2)(1 - \|\text{Exp}_0(\mathbf{y})\|^2)}\right)$$
   where $\mathbf{x} = \text{Log}_0(u), \mathbf{y} = \text{Log}_0(v)$, and $\text{Exp}_0(\mathbf{x}) = \tanh(\|\mathbf{x}\|)\frac{\mathbf{x}}{\|\mathbf{x}\|}$.

2. **Fix Norm Storage Precision (`architecture.md:169`)**:
   Use `float64` for norm metadata or store $1 - \|u\|^2$ directly as a 32-bit float attribute to prevent 19.2% denominator rounding errors near boundary $\|u\| \to 1$.

3. **Reconcile Latency Budgets (`architecture.md:102` & `PRD.md:86`)**:
   - Adjust Table 1.3 component targets (e.g. MCTS 200ms, TTFT 250ms, Speculative Stream 350ms) so their sum equals exactly 1200 ms target / 1800 ms ceiling.
   - Update `PRD.md` SLA-01 to specify $t_{\text{first\_token}} \le 750\text{ms}$ (or optimize MCTS + TTFT to fit within 500 ms).
   - Reconcile `PRD.md` SLA-02 turn duration limit ($\le 800\text{ms}$) with `architecture.md` (1200 ms).

4. **Fix SymPy CAS Verification Pseudocode (`docs/math_verification.md:88`)**:
   Replace pseudocode with a robust parser supporting LaTeX, implicit multiplication, and equation objects:
   ```python
   from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
   from sympy.parsing.latex import parse_latex
   from sympy import simplify, Eq, solveset, Symbol
   
   def parse_math_input(raw_str: str):
       if "\\" in raw_str:
           return parse_latex(raw_str)
       transformations = standard_transformations + (implicit_multiplication_application,)
       return parse_expr(raw_str, transformations=transformations)
   
   def verify_step_transition(step_prev_str: str, step_next_str: str, var_name: str = "x") -> dict:
       try:
           e1 = parse_math_input(step_prev_str)
           e2 = parse_math_input(step_next_str)
           
           # Handle Equations (Eq objects)
           if isinstance(e1, Eq) and isinstance(e2, Eq):
               sym = Symbol(var_name)
               s1 = solveset(e1, sym)
               s2 = solveset(e2, sym)
               if s1 == s2:
                   return {"status": "VALID", "discrepancy": None}
               else:
                   return {"status": "DISCREPANCY_DETECTED", "residual": str(s1 - s2)}
           
           # Handle Standard Expressions
           diff = simplify(e1 - e2)
           if diff == 0:
               return {"status": "VALID", "discrepancy": None}
           return {"status": "DISCREPANCY_DETECTED", "residual": str(diff)}
       except Exception as e:
           return {"status": "PARSE_ERROR", "error_msg": str(e)}
   ```

---

## 4. Verification Method

To independently verify all findings and rerun empirical tests:
```powershell
py -3 .agents/challenger_v2/test_empirical_verification.py
```
Expected output:
1. Task 1: Arch formula mean relative error $\approx 0.1587$, TRD formula error $\approx 3.3309$, float32 denominator error $\approx 0.1921$.
2. Task 2: Table SLA target sum $= 1220\text{ ms}$, Calculated TTFT target $= 750\text{ ms}$.
3. Task 3: SDS neutral $= 0.5000$, High agreement $= 0.7685$, High friction $= 0.3100$.
4. Task 4: $J(38) = 0.98013245$, Monte Carlo $d$ mean $= 0.5083$, $g^*$ mean $= 0.4982$.
5. Task 6: SymPy test cases 2, 3, and 4 throw `SyntaxError`, `TypeError`, and `TokenError`.

---
*Report generated by challenger_v2.*
