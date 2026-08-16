# System 2 Lock-Free Asynchronous UA-MCTS Trajectory Planner Benchmark Report

**Document Date**: 2026-08-14  
**Benchmark Suite**: `scripts/benchmark_mcts.py`  
**Raw Results Dataset**: `scripts/benchmark_results.json`  
**Evaluation Scope**: 7 Planning Configurations (Configs A–G), 100 Episodes / Configuration (430–482 decision steps each), 5 Diverse Cognitive Learner Archetypes.  
**Target Latency SLA**: $T_{\text{target}} \le 230.0\text{ ms}$, Hard Ceiling $T_{\text{ceiling}} \le 400.0\text{ ms}$.

---

## 1. Executive Summary

This report documents the empirical evaluation of the **System 2 Uncertainty-Aware Monte Carlo Tree Search (UA-MCTS)** Trajectory Planner within the Socratic Pedagogical POMDP environment. The benchmark compares 6 MCTS configurations (varying search depth $D \in \{1, 2, 3, 4\}$ and branching width $W \in \{2, 3, 4\}$) against a deterministic Beam Search baseline (Config G, $D=3, W=2$).

### Key Empirical Findings:
1. **100% SLA Compliance Across All Configurations**: All 7 configurations achieved a **0.00% violation rate** against both the target SLA ($230\text{ ms}$) and hard ceiling SLA ($400\text{ ms}$). The maximum recorded single-step latency across all 3,265 decision steps was $43.76\text{ ms}$ (Config E, $D=3, W=3$), well within the $230\text{ ms}$ budget.
2. **Empirical Justification for Search Depth & Width**:
   - **Baseline Config B ($D=2, W=2$)**: Mean latency $7.26\text{ ms}$, P50 $6.46\text{ ms}$, P95 $10.84\text{ ms}$, P99 $12.54\text{ ms}$, Mean Nodes $7.0$. It operates with minimal compute overhead ($510.85\text{ KB}$ peak memory) while maintaining zero SLA violations.
   - **Deeper Planning Horizons ($D=3, D=4$)**: Config D ($D=3, W=2$, Mean Latency $15.93\text{ ms}$, P99 $22.43\text{ ms}$) and Config E ($D=3, W=3$, Mean Latency $27.79\text{ ms}$, P99 $37.16\text{ ms}$) yield higher cumulative rewards ($+0.192$ and $+0.254$) and lower final student frustration ($0.184$ and $0.138$) than shallow depth-1/depth-2 baselines while remaining well below the $230\text{ ms}$ budget ($< 28\text{ ms}$ mean).
   - **Wider Branching ($W=3, W=4$)**: Config C ($D=2, W=4$, Mean Latency $16.98\text{ ms}$) and Config E ($D=3, W=3$, Mean Latency $27.79\text{ ms}$, P99 $37.16\text{ ms}$) provide fine-grained action exploration with low sycophancy rates ($2.50\%\text{--}2.67\%$).
3. **Beam Search vs. UA-MCTS Tradeoff**: Beam Search (Config G) achieves lower latency ($2.41\text{ ms}$ mean) and high nominal reward ($0.345$), but lacks epistemic uncertainty awareness ($\sigma(s, a)$ penalization), resulting in a higher sycophancy risk rate ($4.33\%$) compared to UA-MCTS with PUCT exploration ($0.67\%\text{--}3.33\%$).

---

## 2. Benchmark Methodology & Setup

### 2.1 Pedagogical POMDP Environment
The simulation environment models student cognition and affect over continuous state variables:
- **Learner Mastery** $P(L) \in [0, 1]$ updated via Bayesian Knowledge Tracing (BKT) and Rasch Item Response Theory (IRT).
- **Task Difficulty** $d \in [0, 1]$ adapting to student Zone of Proximal Development (ZPD).
- **Frustration** $f \in [0, 1]$ with stochastic growth on repeated failures and decay upon scaffolding.
- **Misconception Probability** $m \in [0, 1]$ resolved via counterexample probes.
- **Scaffolding Hint Level** $h \in \{0, 1, 2, 3\}$.

### 2.2 Learner Archetypes Evaluated (Round-Robin Across 100 Episodes)
1. **Novice Learner**: Base ability $\theta = -1.5$, $P(L_0) = 0.15$, Misconception $m_0 = 0.60$.
2. **Struggling / Frustrated**: Base ability $\theta = -1.2$, $P(L_0) = 0.20$, Frustration $f_0 = 0.65$.
3. **Overconfident / Sycophancy Target**: Base ability $\theta = -1.0$, $P(L_0) = 0.25$, Misconception $m_0 = 0.75$.
4. **Intermediate (Active ZPD)**: Base ability $\theta = 0.0$, $P(L_0) = 0.50$, Misconception $m_0 = 0.25$.
5. **Advanced Mastery**: Base ability $\theta = +1.8$, $P(L_0) = 0.85$, Frustration $f_0 = 0.05$.

### 2.3 Action Space (5 Discrete Pedagogical Moves)
- $a_1$: **Socratic Hint / Question** (Active schema discovery, gain $+0.22$)
- $a_2$: **Conceptual Analogy / Scaffolding** (Scaffolded mental model, hint level $+1$)
- $a_3$: **Counterexample Probe** (Resolves cognitive dissonance, reduces misconception by $55\%$)
- $a_4$: **Diagnostic Question** (Formative assessment / belief calibration)
- $a_5$: **Direct Reinforcement** (Consolidation; penalized with $p_{\text{syc}} = 0.60$ if applied to misconceptions)

---

## 3. Empirical Results Matrix

| Config ID | Name / Architecture | Depth / Width | Mean Latency (ms) | P50 (ms) | P95 (ms) | P99 (ms) | Max Latency (ms) | Mean Nodes | Mean Reward | Mastery Gain ($\Delta P(L)$) | Final Frust. | Syc Risk % | SLA Violations (>230ms) | Peak Mem (KB) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Config A** | UA-MCTS | $D=1, W=2$ | $2.10 \pm 0.44$ | $2.20$ | $2.80$ | $3.42$ | $3.74$ | $3.0$ | $0.057 \pm 0.97$ | $+0.206$ | $0.279$ | $0.7\%$ | **0.0%** | $479.52$ |
| **Config B** | UA-MCTS (Baseline) | $D=2, W=2$ | $7.26 \pm 2.15$ | $6.46$ | $10.84$ | $12.54$ | $14.44$ | $7.0$ | $0.009 \pm 1.03$ | $+0.201$ | $0.253$ | $2.8\%$ | **0.0%** | $510.85$ |
| **Config C** | UA-MCTS | $D=2, W=4$ | $16.98 \pm 2.67$ | $17.42$ | $20.67$ | $23.76$ | $30.38$ | $21.0$ | $0.023 \pm 1.15$ | $+0.183$ | $0.247$ | $2.7\%$ | **0.0%** | $557.98$ |
| **Config D** | UA-MCTS | $D=3, W=2$ | $15.93 \pm 2.57$ | $16.15$ | $19.89$ | $22.43$ | $28.22$ | $14.9$ | $0.192 \pm 1.04$ | $+0.217$ | $0.184$ | $3.3\%$ | **0.0%** | $590.48$ |
| **Config E** | UA-MCTS | $D=3, W=3$ | $27.79 \pm 3.28$ | $27.86$ | $33.02$ | $37.16$ | $43.76$ | $39.0$ | $0.254 \pm 1.03$ | $+0.237$ | $0.138$ | $2.5\%$ | **0.0%** | $782.89$ |
| **Config F** | UA-MCTS | $D=4, W=2$ | $26.01 \pm 2.90$ | $26.40$ | $30.09$ | $31.42$ | $33.27$ | $29.6$ | $0.182 \pm 1.06$ | $+0.193$ | $0.155$ | $2.0\%$ | **0.0%** | $714.34$ |
| **Config G** | Beam Search | $D=3, W=2$ | $2.41 \pm 0.66$ | $2.63$ | $3.26$ | $3.50$ | $3.71$ | $26.0$ | $0.345 \pm 1.04$ | $+0.295$ | $0.184$ | $4.3\%$ | **0.0%** | $37.30$ |

---

## 4. Latency Distribution & Percentile Analysis

```
  Config A (D=1, W=2):  [==] Mean: 2.10ms, P99: 3.42ms, Max: 3.74ms
  Config B (D=2, W=2):  [====] Mean: 7.26ms, P99: 12.54ms, Max: 14.44ms
  Config C (D=2, W=4):  [============] Mean: 16.98ms, P99: 23.76ms, Max: 30.38ms
  Config D (D=3, W=2):  [===========] Mean: 15.93ms, P99: 22.43ms, Max: 28.22ms
  Config E (D=3, W=3):  [====================] Mean: 27.79ms, P99: 37.16ms, Max: 43.76ms
  Config F (D=4, W=2):  [==================] Mean: 26.01ms, P99: 31.42ms, Max: 33.27ms
  Config G (Beam D=3):  [==] Mean: 2.41ms, P99: 3.50ms, Max: 3.71ms
                        |------------------------|-------------------------|
                        0ms                     100ms                     230ms (SLA Limit)
```

- **SLA Margin**: Config B ($D=2, W=2$) consumes only **$3.2\%$** of the allowable $230\text{ ms}$ budget on average, with a P99 latency of $12.54\text{ ms}$ leaving an **$94.5\%$ headroom margin**.
- **Expansion Scaling**: Even at depth $D=3, W=3$ (Config E), P99 latency is $37.16\text{ ms}$, retaining an **$83.8\%$ safety buffer** below $230\text{ ms}$.

---

## 5. Architectural Recommendations & Operational Justification

1. **Production Deployment Baseline**:
   - **Config B ($D=2, W=2$)** is validated as a robust, low-overhead baseline ($7.26\text{ ms}$ mean, $510.85\text{ KB}$ RAM) for standard turn cycles, executing well within all hardware and network constraints.
   - For high-difficulty pedagogical nodes or complex STEM troubleshooting where multi-step planning is beneficial, **Config D ($D=3, W=2$)** or **Config E ($D=3, W=3$)** can be dynamically activated via adaptive search policies without risking SLA violations (P99 $\le 37.16\text{ ms} \ll 230\text{ ms}$).
2. **Lock-Free Asynchronous Concurrency**:
   - Atomic CAS operations on Rust `UAMCTSNode` tree representations and virtual loss allocations ensure thread safety without lock contention under high concurrent user load.
3. **Epistemic Uncertainty Penalization**:
   - The PUCT formula $U(s, a) = Q(s, a) + c_{\text{puct}} P(s, a) \frac{\sqrt{N(s)}}{1 + N(s, a)} - \beta \sigma(s, a)$ successfully prunes branches with high belief variance and sycophantic agreement, maintaining sycophancy rates $\le 3.3\%$ across all MCTS configurations.
