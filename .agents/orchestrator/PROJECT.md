# Project: SIH Educational Platform Documentation Update (R1, R2, R3)

## Architecture
Documentation cleanup and formal review analysis sprint for the SIH Educational Platform (v2.0):
- **Core Document VRAM/GPU Fixes (R1)**: `TRD.md`, `architecture.md`, `State.md`, `PRD.md`. Correct VRAM comparison for Qwen2.5-32B-Instruct-AWQ (28.00 GB) vs GPU hardware menu (A100/H100 80GB vs A10G/L4 24GB), remove nonexistent L4 48GB references, synchronize GPU pool descriptions.
- **Review Process Blind Spots Analysis (R2)**: Create `.agents/review_blind_spots_analysis.md` documenting VRAM-vs-hardware blind spot and zero-reject/no-strategic-judgment blind spot with per-document matrix, citations, line numbers, and scope expansion recommendations.
- **Roadmap Diagram Vertical Conversion (R3)**: `Roadmap.md` ASCII phase diagram conversion from horizontal table to vertical top-to-bottom stacked layout preserving all 8 phase details and V2 Appendix box.

## Milestones
| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| 1 | VRAM Budget & GPU Hardware Alignment (R1) | Fix `TRD.md`, `architecture.md`, `State.md`, `PRD.md` | none | DONE |
| 2 | Review Process Blind Spots Formal Analysis (R2) | Create `.agents/review_blind_spots_analysis.md` | none | DONE |
| 3 | Roadmap Diagram Layout Conversion (R3) | Convert `Roadmap.md` phase diagram to vertical | none | DONE |
| 4 | Quality Gate & Multi-Agent Verification | Reviewer, Challenger, Forensic Auditor verification | M1, M2, M3 | DONE |

## Code Layout & Conventions
- `TRD.md` — Technical Requirements Document (v2.0)
- `architecture.md` — System Architecture Document (v2.0)
- `State.md` — System Readiness Index & Hardware Specifications (v2.0)
- `PRD.md` — Product Requirements Document (v2.0)
- `.agents/review_blind_spots_analysis.md` — Formal Analysis of Review Process Blind Spots
- `Roadmap.md` — Execution Roadmap & Phase Diagram (v2.0)
