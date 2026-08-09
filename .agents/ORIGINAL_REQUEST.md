# Original User Request

## Initial Request — 2026-08-09T05:54:13Z

Fix three documentation issues in the SIH educational platform project: a VRAM/hardware math inconsistency, review process blind spot documentation, and roadmap layout conversion.

Working directory: c:\Users\Vinyas G M\OneDrive\Desktop\SIH
Integrity mode: development

## Requirements

### R1. Fix VRAM Budget vs. GPU Hardware Inconsistency Across All Core Docs

TRD.md line 55 correctly computes the Qwen2.5-32B-Instruct-AWQ total GPU VRAM at **28.00 GB** (`18.50 + 7.00 + 2.50 = 28.00 GB`), but then claims this "Fits in 1x NVIDIA A10G 24GB" — which is mathematically impossible (28 > 24). The comparison threshold is stated as `≤ 32.00 GB` with no explanation of where 32GB comes from (the A10G has 24GB VRAM, not 32GB).

The GPU pool listed across `architecture.md` and `State.md` includes **NVIDIA L4 (24GB)** and **A10G (24GB)** — neither can accommodate 28GB. Only the **A100 (80GB)** and **H100 (80GB)** in that pool actually work. Additionally, `architecture.md` line 354 references "L4 24GB/48GB pools" — the NVIDIA L4 only exists in a 24GB variant; there is no 48GB L4.

Fix this inconsistency across all four core documents (**TRD.md**, **architecture.md**, **State.md**, **PRD.md**):
- Correct the VRAM comparison in TRD.md to accurately reflect which GPU(s) can host the 28GB total.
- Remove or correct the "L4 24GB/48GB" reference in architecture.md (there is no 48GB L4).
- Ensure GPU pool references across all documents consistently reflect which cards can actually run the 32B model at the computed VRAM budget.
- Preserve all existing content, comments, and formulas that are not directly related to this VRAM/GPU fix.

### R2. Document Review Process Blind Spots as a Formal Analysis

The v2 review round (challenger_v2, challenger_recheck, reviewer_v2, reviewer_recheck, auditor_v2) represents genuine improvement — challenger_v2 returned **3 FAIL verdicts** (Poincaré metric, latency sums, CAS parser) — a real advance over the original 25-for-25 VERIFIED pattern. However, the review process has two systematic blind spots that must be explicitly documented:

1. **No VRAM-vs-hardware cross-check**: All five v2 review documents checked computational correctness (formula errors, sum mismatches, code bugs) but none cross-checked VRAM budget figures against the GPU hardware menu. The 28GB > 24GB error survived all reviews undetected.

2. **Zero strategic rejection**: All five v2 review documents contain **zero uses of the word "reject"**. Every finding was computational/mathematical rather than architectural or strategic (e.g., no reviewer questioned whether Milvus is the right vector DB, whether the reward function weighting is justified, or whether the GPU pool composition is optimal for cost). The reviews got better at catching arithmetic bugs but have not been tested on judgment calls.

Create a new analysis document (`.agents/review_blind_spots_analysis.md`) that formally names these gaps, catalogs what each review checked vs. missed, and proposes concrete scope expansions for future review rounds.

### R3. Convert Roadmap Phase Diagram from Horizontal to Vertical Layout

The ASCII phase diagram in `Roadmap.md` lines 18–34 currently uses a horizontal table layout (all 8 phases side-by-side in columns). Convert this to a **vertical layout** where each phase is stacked top-to-bottom, showing the same information (phase name, week range, key topics) but in a vertically-oriented flow diagram. Keep the V2 Appendix box at the bottom. Preserve all phase content — only change the visual arrangement from horizontal to vertical.

## Acceptance Criteria

### VRAM Consistency
- [ ] TRD.md line 55 no longer claims 28GB fits on a 24GB card. The comparison accurately names which GPU(s) can host the full 28GB budget.
- [ ] architecture.md does not reference "L4 48GB" (a nonexistent product).
- [ ] Every GPU pool reference across TRD.md, architecture.md, State.md, and PRD.md is consistent with the computed VRAM requirement.
- [ ] A grep for "A10G 24GB" near the 28GB VRAM calculation returns zero false-fit claims.

### Review Blind Spots Document
- [ ] `.agents/review_blind_spots_analysis.md` exists and contains: (a) a per-document scope matrix showing what each of the 5 v2 reviews checked vs. missed, (b) explicit naming of the VRAM-vs-hardware blind spot, (c) explicit naming of the zero-reject/no-strategic-judgment blind spot, and (d) proposed scope expansions.
- [ ] The document cites specific file paths, line numbers, and evidence (e.g., the grep results showing zero "reject" hits in v2 reviews).

### Roadmap Layout
- [ ] The phase diagram in Roadmap.md is vertically oriented (phases stacked top-to-bottom, not side-by-side in columns).
- [ ] All 8 phase names, week ranges, and topic summaries from the original horizontal diagram are preserved.
- [ ] The V2 Appendix box remains at the bottom of the diagram.
