# MCTS Benchmark Summary & Telemetry Report

## Milestone 2: MCTS Benchmark Implementation & Execution

### Execution Overview
- **Script:** `scripts/benchmark_mcts.py`
- **Output JSON:** `scripts/benchmark_results.json`
- **Scenarios Evaluated:** 100 episodes per configuration (700 total episodes, 3,212 total planning decisions)
- **Learner Archetypes:** Novice, Struggling, Overconfident, Intermediate (ZPD), Advanced
- **SLA Target:** 230.0 ms | **SLA Ceiling:** 400.0 ms

### Telemetry Matrix
| Config ID | Topology | Mean Lat (ms) | P50 (ms) | P95 (ms) | P99 (ms) | Max (ms) | Nodes | Reward | Mastery Gain | Frust | Syc Risk % | SLA Viol % | Peak RAM |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Config A** | $D=1, W=2$ | 5.20 | 3.72 | 11.83 | 28.01 | 42.79 | 3.0 | -0.06 | +0.157 | 0.28 | 1.50% | 0.0% | 473 KB |
| **Config B** | $D=2, W=2$ (Base) | 11.42 | 10.26 | 18.10 | 30.22 | 34.38 | 7.0 | -0.08 | +0.155 | 0.27 | 3.33% | 0.0% | 510 KB |
| **Config C** | $D=2, W=4$ | 17.84 | 15.82 | 28.06 | 37.85 | 43.11 | 21.0 | **+0.26** | **+0.267** | 0.20 | 2.17% | 0.0% | 542 KB |
| **Config D** | $D=3, W=2$ | 16.89 | 15.29 | 25.30 | 38.85 | 46.92 | 14.9 | **+0.20** | **+0.263** | 0.21 | 3.67% | 0.0% | 562 KB |
| **Config E** | $D=3, W=3$ | 33.95 | 29.90 | 54.55 | 75.90 | 107.73 | 38.9 | +0.21 | +0.199 | 0.19 | 1.67% | 0.0% | 775 KB |
| **Config F** | $D=4, W=2$ | 30.55 | 28.52 | 43.42 | 57.48 | 85.00 | 29.6 | +0.08 | +0.172 | 0.19 | 3.50% | 0.0% | 696 KB |
| **Config G** | Beam ($D=3, W=2$) | 2.71 | 2.52 | 4.77 | 10.29 | 19.35 | 26.0 | +0.40 | +0.337 | 0.20 | 3.83% | 0.0% | 37 KB |

### Key Conclusions
1. **SLA Compliance:** 100% compliance across all tested configs (0.0% violations under 230ms SLA).
2. **Optimal Configuration:** **Config C ($D=2, W=4$)** delivers the highest mastery gain ($+0.267$) and best reward ($+0.260$) among MCTS algorithms with $17.84\text{ ms}$ mean latency.
3. **Deep Horizon Planner:** **Config D ($D=3, W=2$)** provides superior multi-turn trajectory planning with $+0.263$ mastery gain at $16.89\text{ ms}$ mean latency.
