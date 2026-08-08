## 2026-08-08T18:15:31Z
Perform targeted remediation across `architecture.md`, `TRD.md`, `PRD.md`, and `context.md` to resolve all Reviewer and Challenger findings:

1. Poincaré Distance & Log0 Mapping Formula Fixes:
   - In `architecture.md` (§2.2) and `TRD.md` (§2.3), fix the Poincaré distance reconstruction formula to use Exp0 mapping so tangent space vectors convert back to ball vectors properly:
     d_B(u, v) = arcosh(1 + 2 * (||Exp0(x) - Exp0(y)||^2) / ((1 - ||Exp0(x)||^2)(1 - ||Exp0(y)||^2)))
     where x = Log0(u), y = Log0(v), and Exp0(x) = tanh(||x||) * (x / ||x||).
   - In `TRD.md` (§2.3), fix the distance approximation formula so it does not double-scale tangent vectors.
   - In `architecture.md` (§2.2) and `TRD.md` (§2.3), specify float64 precision or storing (1 - ||u||^2) directly to prevent float32 denominator rounding errors near boundary ||u|| -> 1.

2. Latency Budget & SLA Reconciliation across PRD.md, TRD.md, and architecture.md:
   - Reconcile SLA-01 (streaming first-token latency): Set t_first_token <= 750 ms streaming target consistently across PRD.md, TRD.md, and architecture.md.
   - Reconcile SLA-02 (overall dialogue turn duration): Set total turn SLA <= 1200 ms target (1800 ms ceiling) consistently across PRD.md, TRD.md, and architecture.md.
   - In `architecture.md` Table 1.3, adjust micro-phase targets so they sum to EXACTLY 1200 ms target / 1800 ms ceiling (e.g. Ingress 15ms/30ms, TEE state 25ms/50ms, Vector retrieval 35ms/70ms, ORAM 45ms/100ms, UA-MCTS Rollout 230ms/400ms, RTT 10ms/20ms, GPU TTFT 350ms/450ms, Speculative Stream 450ms/600ms, Gate 20ms/40ms, Egress 20ms/40ms -> Target Sum = 1200 ms, Ceiling Sum = 1800 ms).

3. Add pyKT and NTKT to architecture.md:
   - In `architecture.md` (Subsystems, Topology, and Data Flow sections), explicitly document `pyKT` (BKT/DKT/AKT) with ASSISTments & EdNet benchmark citations as the primary knowledge tracing mastery signal, and scope `NTKT` strictly to Sycophantic Drift Score (SDS_t) computation.

4. Integrate New Docs Subsystems into Core Component & Topology Matrices:
   - In `PRD.md`, `TRD.md`, `architecture.md`, and `context.md`, explicitly add component entries, topology rows, and cross-references for:
     - **Symbolic Math Verification Engine** (`docs/math_verification.md`)
     - **DPDP Consent Architecture** (`docs/consent_architecture.md`)
     - **Efficacy Study Protocol** (`docs/efficacy_study_protocol.md`)
