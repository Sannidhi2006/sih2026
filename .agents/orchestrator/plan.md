# Execution Plan: SIH v1.7.0 System Architecture & Product Strategy Review

## Objectives
1. Perform independent claim validation for all 25 proposed architectural improvements against primary sources, building on pre-validated findings.
2. Produce `validation_report.md` in the project root.
3. Update all 7 core project documents in project root: `PRD.md`, `TRD.md`, `architecture.md`, `Roadmap.md`, `State.md`, `context.md`, and create `review_analysis.md`.
4. Perform Cross-Document Consistency Audit & Mathematical Correctness Check.
5. Ensure SIH Competition Readiness (DPI integration, cryptographic rigor, clean documentation).
6. Create `handoff.md` and claim victory.

## Work Breakdown & Subagent Topology

### Phase 1: Preparation & Claim Validation (Exploration Track)
- **Subagent 1**: `teamwork_preview_explorer` (Explorer 1 - Cryptographic & Hardware Enclave Specialist)
  - Tasks: Investigate Claims 1-12 (StackWarp CVE-2025-29943, RAM math, Stwo M31, TEE instance specs, etc.) and Claims 15-17 (Nexus zkVM deprecation, PIR replacement with TEE-ORAM, Sybil gateway).
- **Subagent 2**: `teamwork_preview_explorer` (Explorer 2 - AI Infrastructure & DPI Protocol Specialist)
  - Tasks: Investigate Claims 13-14 (RaBitQ hyperbolic adaptation, Speculative decoding AWQ shift) and Claims 18-25 (ABC regulatory white-label, Web2.5 monetization, RepOps, DigiLocker 700M+, LangGraph DeltaChannels, UA-MCTS, Dual-Track E2E).
- **Orchestrator Action**: Synthesize findings into `validation_report.md` draft and review analysis.

### Phase 2: Document Revision (Worker Track)
- **Subagent 3**: `teamwork_preview_worker` (Worker 1 - Strategy & Product Lead)
  - Tasks: Write `validation_report.md` and `review_analysis.md`, update `PRD.md`, `Roadmap.md`, `State.md`, `context.md`.
- **Subagent 4**: `teamwork_preview_worker` (Worker 2 - Technical & Architecture Lead)
  - Tasks: Update `TRD.md` and `architecture.md` (v1.6.0 -> v1.7.0), updating mathematical formulas, diagrams, tables, and Section 15 Review Verdict Matrix.

### Phase 3: Review & Verification (Reviewer & Auditor Track)
- **Subagent 5**: `teamwork_preview_reviewer` (Reviewer 1 - Technical & Consistency Auditor)
  - Tasks: Conduct cross-document consistency audit, check version increments, verify no deprecated Nexus zkVM or SealPIR/OnionPIR references remain, check DigiLocker 700M+ count, ABC white-label pivot.
- **Subagent 6**: `teamwork_preview_challenger` (Challenger 1 - Mathematical & Proof Verifier)
  - Tasks: Verify mathematical formulas (TEE RAM calculation, quantization footprint, M31 field properties, Poincaré hyperbolic metric adaptation for RaBitQ).
- **Subagent 7**: `teamwork_preview_auditor` (Forensic Auditor 1 - Integrity Auditor)
  - Tasks: Perform forensic verification of updated documents to guarantee authentic implementation, clean verdict, and SIH readiness.

### Phase 4: Final Synthesis & Handoff
- **Orchestrator Action**: Verify all checks pass, write `.agents/orchestrator/handoff.md`, and report completion to caller.
