# Master Plan: SIH Educational Platform Documentation Update (R1, R2, R3)

## Objective
Execute the documentation updates for SIH Educational Platform:
1. R1: Fix VRAM Budget vs. GPU Hardware Inconsistency across `TRD.md`, `architecture.md`, `State.md`, and `PRD.md`.
2. R2: Document Review Process Blind Spots as a Formal Analysis in `.agents/review_blind_spots_analysis.md`.
3. R3: Convert Roadmap Phase Diagram in `Roadmap.md` from horizontal table layout to vertical stacked layout.

## Phased Execution Strategy

### Phase 1: Exploration & Investigation
Dispatch 3 Explorer agents in parallel:
- **Explorer 1 (R1 VRAM/GPU)**: Inspect `TRD.md`, `architecture.md`, `State.md`, `PRD.md` to identify all line numbers, formulas, and references to VRAM budgets (28.00 GB), A10G 24GB claims, "L4 24GB/48GB", and GPU pool definitions.
- **Explorer 2 (R2 Review Blind Spots)**: Inspect past review artifacts (`.agents/reviewer_v2`, `.agents/challenger_v2`, `.agents/auditor_v2`, `.agents/reviewer_recheck`, `.agents/challenger_recheck`), perform greps for "reject", check VRAM cross-check absence, and collect evidence for matrix.
- **Explorer 3 (R3 Roadmap Diagram)**: Inspect lines 18-34 of `Roadmap.md` to analyze horizontal layout ASCII diagram, phase descriptions, week ranges, and V2 Appendix box.

### Phase 2: Implementation & Creation
Dispatch Worker agents based on Explorer findings:
- **Worker 1 (R1 Fixes)**: Update `TRD.md`, `architecture.md`, `State.md`, `PRD.md` to mathematically align 28GB VRAM budget with 80GB GPU hardware (A100/H100), remove nonexistent L4 48GB references, and harmonize GPU pools.
- **Worker 2 (R2 Analysis Doc)**: Create `.agents/review_blind_spots_analysis.md` with scope matrix, blind spot 1 & 2 analysis, file/line evidence, and scope expansion proposals.
- **Worker 3 (R3 Roadmap Conversion)**: Re-layout `Roadmap.md` phase diagram from horizontal to vertical stacked structure while preserving all phase content and V2 Appendix box.

### Phase 3: Verification & Quality Gate
Dispatch verification subagents:
- **Reviewer (`teamwork_preview_reviewer`)**: Verify cross-document consistency of GPU/VRAM terminology across all core docs and verify layout completeness.
- **Challenger (`teamwork_preview_challenger`)**: Verify mathematical precision of VRAM budget vs hardware capacity, grep checks for zero "A10G 24GB" false fits, and vertical diagram completeness.
- **Forensic Auditor (`teamwork_preview_auditor`)**: Perform forensic integrity audit across all updated files and `.agents/review_blind_spots_analysis.md`.

## Acceptance Criteria
- [ ] TRD.md VRAM comparison reflects A100/H100 80GB capacity for 28.00 GB total budget.
- [ ] architecture.md, State.md, PRD.md are harmonized with zero "L4 48GB" references and consistent GPU pools.
- [ ] Grep for "A10G 24GB" near 28GB budget yields zero false-fit claims.
- [ ] `.agents/review_blind_spots_analysis.md` created with matrix, blind spots 1 & 2, evidence citations, and scope expansions.
- [ ] `Roadmap.md` phase diagram is vertical, preserving all 8 phase names/weeks/topics and V2 Appendix box.
- [ ] Multi-agent verification passed with CLEAN audit verdict.
