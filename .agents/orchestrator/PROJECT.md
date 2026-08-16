# Project: Smitrace Pivot — Living Evidence Graph of Human Capability

## Architecture
- **Paradigm Shift**: Fully executed pivot from "proof of knowledge", static credentials, and "certificate wallets" to a **Living Evidence Graph of Human Capability** and **Capability Evidence Chains**.
- **Core Philosophy**: Acknowledged and enforced across all specifications that internal mental knowledge cannot be directly observed; instead, the system builds and surfaces verifiable empirical evidence accumulated across the **7 Evidence Vectors**:
  1. Questioning ($v_1$)
  2. Application ($v_2$)
  3. Transfer ($v_3$)
  4. Explanation ($v_4$)
  5. Failure ($v_5$)
  6. Recovery ($v_6$)
  7. Time ($v_7$)
- **Terminal Node State**: Universally replaced `MASTERED` with `Demonstrated Competence` (*Evidence that the learner successfully demonstrated defined capabilities under the stated assessment conditions*).
- **Skill Vault**: Explicitly and universally defined as a *Living evidence graph of human capability*.
- **Credentials/Certificates**: Transformed into *Evidence-backed capability profiles*.
- **Employer Product**: Fully redesigned from certificate parsing to semantic capability queries over the living evidence graph (**Employer Semantic Capability Query API** with natural language queries, multi-vector filtering, decay-adjusted scoring, and capability subgraph inspection).

## Milestones
| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| 1 | Multi-Agent Discovery & Audit | Comprehensive analysis of all docs (`PRD.md`, `TRD.md`, `architecture.md`, `idea.md`, `docs/*`, `Roadmap.md`, `ToDo.md`, `State.md`, `context.md`, `validation_report.md`, `src/`) for legacy terminology, philosophy mismatch, and employer API gaps | none | DONE |
| 2 | Core Architecture & System Specs Redesign | Worker updates to `architecture.md`, `TRD.md`, `PRD.md`, `idea.md`, and `docs/*` (`pedagogical_spec.md`, `efficacy_study_protocol.md`, `consent_architecture.md`, `math_verification.md`) | M1 | DONE |
| 3 | Project Governance & Employer API Realignment | Worker updates to `Roadmap.md`, `ToDo.md`, `State.md`, `context.md`, `validation_report.md`, and codebase UI/engine components in `src/` | M2 | DONE |
| 4 | Multi-Agent Review, Adversarial Challenge & Forensic Integrity Audit | 2 Reviewers + 2 Challengers + 1 Forensic Auditor gate verification of 100% acceptance criteria | M3 | DONE |

## Interface Contracts
### Evidence Vector Model
- Every capability claim in the evidence graph is backed by a tuple of observations over $(v_1, \dots, v_7)$ where:
  - $v_1$ = Questioning (probing depth, query formation)
  - $v_2$ = Application (problem execution, task completion, CAS verification)
  - $v_3$ = Transfer (cross-domain synthesis, isomorphism mapping)
  - $v_4$ = Explanation (Feynman technique, PoTI evaluation)
  - $v_5$ = Failure (productive struggle, error characterization)
  - $v_6$ = Recovery (self-correction without spoon-feeding)
  - $v_7$ = Time (temporal decay resistance, Weibull/Ebbinghaus retention)

### Employer Semantic Capability Query API
- Input: Natural language capability query / semantic capability filter over $v_1 \dots v_7$, temporal retention decay window, and assessment condition requirements.
- Output: Attested capability graph subgraph with capability evidence chains, longitudinal demonstrations, and confidence intervals ($t_{\text{query}} \le 150\text{ms}$).
