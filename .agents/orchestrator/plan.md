# Master Plan: SIH Project v2.0 Major Specification Cleanup & De-Risking

## Objective
Execute the major specification cleanup and de-risk the Self-Sovereign Socratic Engine & Human Capital Economic Protocol (v2.0) across all 12 Requirements (R1-R12) and produce/update 11 document artifacts.

## Phased Strategy

### Milestone 1: Standalone Specification Documents (R5, R6, R7, R8, R9b)
Dispatch a Worker subagent to create:
1. `docs/consent_architecture.md` (R5: DPDP Act 2023 compliance, parental consent, under-18 telemetry)
2. `docs/pedagogical_spec.md` (R6 & R9b: 5 pedagogical sections + Anti-Cheat Eval Set of ~200 prompts taxonomy + 10-15 examples)
3. `docs/math_verification.md` (R7: CAS symbolic verification oracle pipeline, SymPy/Lean 4/Wolfram, integration)
4. `docs/efficacy_study_protocol.md` (R8: SRI Khanmigo style small-N 30-50 evaluation, statistical plan, IRB/ethics)

### Milestone 2: Product & Technical Specs Rewrites (R1, R2, R3, R4, R10)
Dispatch a Worker subagent to update:
1. `PRD.md` to v2.0:
   - Decoupled TEE/GPU (H100 CC experimental, GPU inference in V1, TEE for proof/signing).
   - Relocate ALL blockchain/tokenomics/Cairo/Bittensor/Gensyn/Data DAO to V2 Appendix. Stripe billing for V1. OAuth/DigiLocker identity only.
   - Milvus + Hyperbolic projection layer.
   - pyKT (DKT/AKT) primary mastery signal; NTKT scoped to Sycophantic Drift Score.
   - Offline-first PWA architecture (256 kbps budget). Vernacular to V2 Appendix.
2. `TRD.md` to v2.0:
   - Technical formulas, memory budgets, decoupled TEE/GPU latency SLAs.
   - Smart contracts & tokenomics formulas to V2 Appendix.
   - Milvus vector database & hyperbolic projection specs.
   - pyKT benchmark citations & NTKT Sycophantic Drift Score equations.
   - Offline sync protocol and low-bandwidth spec.

### Milestone 3: Core Architecture & Governance Specs Rewrites (R1, R2, R3, R9a, R10, R11)
Dispatch a Worker subagent to update:
1. `architecture.md` to v2.0:
   - Decoupled TEE/GPU architecture diagrams and data flows.
   - Relocate all decentralized compute to V2 Appendix.
   - Milvus vector database architecture + hyperbolic projection layer.
   - Hard Verification Gates (R9a).
   - Offline-first PWA architecture and sync protocol (R10).
2. `context.md` to v2.0:
   - Decision log updated to v2.0 choices.
   - Internal Review Process Hardening (R11): claim register template (accepted / deferred / rejected), review criteria, escalation process.
   - Relocate V1 blockchain mentions to V2 Appendix.

### Milestone 4: Roadmap, Task & State Synchronization (R12)
Dispatch a Worker subagent to update:
1. `Roadmap.md` to v2.0:
   - Defer blockchain phases (Phase 6, parts of 5 & 7 to V2).
   - Add new phases for consent architecture, pedagogical validation, math verification, efficacy study, offline support, verification gates.
2. `ToDo.md` to v2.0:
   - Task list matched to v2.0 Roadmap.
3. `State.md` to v2.0:
   - System Readiness Index reset to reflect actual readiness (0% for unbuilt components).

### Milestone 5: Verification & Quality Gate
Dispatch subagents to audit:
1. Reviewer (`teamwork_preview_reviewer`): Cross-document consistency check across all 11 files, zero leftover V1 blockchain terms in main bodies, version headers v2.0+.
2. Challenger (`teamwork_preview_challenger`): Verify mathematical correctness, pyKT formulations, latency budgets, and anti-cheat taxonomy.
3. Forensic Auditor (`teamwork_preview_auditor`): Forensic integrity verification across all 11 files.

## Completion Criteria
- 11 files exist and are fully populated.
- Zero V1 blockchain/tokenomics terms in main bodies (relocated to V2 Appendices).
- All technical accuracy, document quality, and consistency checks passed.
- Forensic Auditor verdict CLEAN.
