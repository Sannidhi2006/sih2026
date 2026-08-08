# Project: SIH Project v2.0 Major Specification Cleanup & De-Risking

## Architecture
Master specification document suite for the Self-Sovereign Socratic Engine & Human Capital Economic Protocol (v2.0):
- **Core Document Rewrites (7 files)**: `PRD.md`, `TRD.md`, `architecture.md`, `Roadmap.md`, `ToDo.md`, `State.md`, `context.md` (all rewritten in-place with blockchain/tokenomics relocated to V2 Appendices and version headers updated to v2.0).
- **New Standalone Spec Documents (4 files)**:
  - `docs/consent_architecture.md`: DPDP Act 2023 compliance, parental consent, under-18 telemetry minimization.
  - `docs/pedagogical_spec.md`: 5 pedagogical sections + R9b Anti-Cheat Eval Set (~200 prompts taxonomy + 10-15 examples).
  - `docs/math_verification.md`: CAS symbolic verification oracle pipeline (SymPy/Lean 4/Wolfram).
  - `docs/efficacy_study_protocol.md`: Small-N (30-50 student) SRI Khanmigo style study protocol.

## Milestones
| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| 1 | New Standalone Documents (R5, R6, R7, R8, R9b) | Create `docs/consent_architecture.md`, `docs/pedagogical_spec.md`, `docs/math_verification.md`, `docs/efficacy_study_protocol.md` | none | IN_PROGRESS |
| 2 | Product & Technical Specs Update (R1, R2, R3, R4, R10) | Update `PRD.md` (v2.0) and `TRD.md` (v2.0) with decoupled TEE/GPU, Milvus+Hyperbolic layer, pyKT, Stripe billing, offline PWA, V2 appendices | M1 | PLANNED |
| 3 | Architecture & Context Specs Update (R1, R2, R3, R9a, R10, R11) | Update `architecture.md` (v2.0) with decoupled TEE/GPU, Milvus, Verification Gates (R9a), Offline PWA (R10), V2 Appendix. Update `context.md` (v2.0) with internal review process & claim register (R11) | M1 | PLANNED |
| 4 | Roadmap, ToDo & State Sync (R12) | Update `Roadmap.md` (v2.0), `ToDo.md` (v2.0), and `State.md` (v2.0) reflecting realistic readiness (0% for unbuilt items, no V1 blockchain phases) | M2, M3 | PLANNED |
| 5 | Multi-Agent Quality Gate & Verification | Reviewer (cross-doc consistency & zero leftover V1 blockchain terms), Challenger (math & formulas), Forensic Auditor (integrity & 11-file completeness) | M4 | PLANNED |

## Code Layout & Conventions
- `PRD.md` — Product Requirements Document (v2.0)
- `TRD.md` — Technical Requirements Document (v2.0)
- `architecture.md` — System Architecture (v2.0)
- `Roadmap.md` — Execution Roadmap (v2.0)
- `ToDo.md` — Task List (v2.0)
- `State.md` — System Readiness Index (v2.0)
- `context.md` — Active Context & Decision Log (v2.0)
- `docs/consent_architecture.md` — DPDP-Compliant Consent Architecture (v2.0)
- `docs/pedagogical_spec.md` — Pedagogical Specification & Anti-Cheat Eval Set (v2.0)
- `docs/math_verification.md` — Symbolic / Tool-Verified Math Checking Spec (v2.0)
- `docs/efficacy_study_protocol.md` — Efficacy Study Protocol (v2.0)

## Interface Contracts & Guidelines
- Strict adherence to v2.0 specs: Decoupled TEE/GPU (inference on GPU, TEE for proof/signing), Milvus + Hyperbolic projection, pyKT primary mastery signal, zero blockchain in V1 main body (relocated to V2 Appendix).
- Complete file coverage: all 11 files must exist and be fully populated.
- Zero placeholder or dummy text.
- Version headers must indicate v2.0 or later.
