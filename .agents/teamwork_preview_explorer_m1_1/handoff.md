# Handoff Report: Milestone 1 — R1 VRAM Budget vs. GPU Hardware Inconsistency

**Agent**: Explorer Agent (`teamwork_preview_explorer_m1_1`)  
**Date**: 2026-08-09  
**Handoff Type**: Hard Handoff  
**Target Files**: `TRD.md`, `architecture.md`, `State.md`, `PRD.md`  

---

## 1. Observation

Direct examination of the 4 core documents (`TRD.md`, `architecture.md`, `State.md`, `PRD.md`) revealed the following exact line content and inconsistencies:

1. **TRD.md Line 55**:
   - *Verbatim text*: `$$M_{\text{GPU\_total}} = 18.50 + 7.00 + 2.50 = 28.00 \text{ GB} \le 32.00 \text{ GB (Fits in 1x NVIDIA A10G 24GB [70B requires A100 80GB])}$$`
   - *Observation*: The arithmetic sum $18.50 + 7.00 + 2.50 = 28.00 \text{ GB}$ is correct, but claiming $28.00 \text{ GB} \le 32.00 \text{ GB}$ and "Fits in 1x NVIDIA A10G 24GB" is a direct contradiction because an NVIDIA A10G has only 24 GB of VRAM ($28.00 > 24.00$).

2. **architecture.md Line 354**:
   - *Verbatim text*: `- **Target Model Sizing**: Qwen2.5-32B-Instruct-AWQ (~18.5–19.8 GB weight footprint). Leaves ~12–13 GB headroom in 32GB GPU instances (n2d-standard-8 or L4 24GB/48GB pools) for KV cache and execution state.`
   - *Observation*: Contains 4 errors:
     a) `"L4 24GB/48GB pools"` refers to a nonexistent product (NVIDIA L4 only exists in 24 GB).
     b) `"n2d-standard-8"` is a GCP CPU VM type (AMD EPYC) used for TEE enclaves, not a GPU instance.
     c) `"32GB GPU instances"` refers to a non-existent GPU instance tier.
     d) Ignores that 28.00 GB total VRAM exceeds 24GB GPUs (L4 / A10G).

3. **State.md Line 17 & Line 87**:
   - *Verbatim text (Line 17)*: `Decoupled architecture: Qwen2.5-32B INT4 LLM inference running on standard GCP GPU pools (g2-standard-8), while Stwo M31 proof generation executes in GCP Confidential Space (AMD SEV-SNP TEE)...`
   - *Verbatim text (Line 87)*: `Heavy inference (Qwen2.5-32B INT4) maps to standard GCP GPU pools (g2-standard-8), while TEE enclaves...`
   - *Observation*: GCP `g2-standard-8` is a single 24GB L4 GPU instance. 32B model inference requires 28.00 GB VRAM, so `g2-standard-8` alone cannot host 32B model inference.

4. **PRD.md Line 90**:
   - *Verbatim text*: `| **SLA-01** | **Standard GPU LLM Streaming Latency** | $t_{\text{first\_token}} \le 750\text{ms}$ streaming target (NVIDIA L4/A100/H100) | $> 1160 \text{ milliseconds}$ |`
   - *Observation*: Omits `A10G` in the parenthetical listing compared to lines 8, 29, 115, and 248.

---

## 2. Logic Chain

1. **Step 1**: From TRD.md lines 50–54, total VRAM for `Qwen2.5-32B-Instruct-AWQ` is calculated as $M_{\text{weights\_total}} (18.50\text{ GB}) + M_{\text{KV\_cache}} (7.00\text{ GB}) + M_{\text{vLLM\_runtime}} (2.50\text{ GB}) = 28.00\text{ GB}$.
2. **Step 2**: An NVIDIA A10G GPU has 24 GB VRAM. An NVIDIA L4 GPU has 24 GB VRAM (`g2-standard-8`). Since $28.00\text{ GB} > 24.00\text{ GB}$, 32B model inference cannot fit into a single 24 GB GPU instance.
3. **Step 3**: The GPU hardware pool defined across all 4 documents contains: 24 GB GPUs (L4, A10G) and 80 GB GPUs (A100 80GB, H100 80GB).
4. **Step 4**: Therefore, 32B model inference (28.00 GB total VRAM) requires an 80 GB GPU instance (such as 1x NVIDIA A100 80GB or 1x H100 80GB) from the pool or multi-GPU (e.g. 2x L4 24GB / 2x A10G 24GB), leaving ~52 GB headroom out of 80 GB.
5. **Step 5**: 24 GB GPUs (L4 24GB / A10G 24GB / `g2-standard-8`) must be explicitly designated for lighter workloads, vector/embedding generation, speculative N-gram lookup, or multi-GPU nodes.
6. **Step 6**: Nonexistent product references (`L4 48GB`, `n2d-standard-8 as GPU`, `32GB GPU`) and inconsistent pool listings must be surgically corrected while leaving all un-impacted formulas (such as 70B VRAM calculation of 57.00 GB on Line 57-62 of TRD.md) completely intact.

---

## 3. Caveats

- **Scope Limits**: This investigation focused exclusively on GPU VRAM calculations, GPU hardware listings, and GPU pool references in `TRD.md`, `architecture.md`, `State.md`, and `PRD.md`.
- **Implementation Scope**: As an Explorer agent, no direct modifications were made to the 4 core files. Surgical edit plans are provided in `analysis.md` and this handoff for execution by the Implementer agent.

---

## 4. Conclusion

The core documents contain mathematical and hardware classification errors regarding 32B model VRAM requirements vs. GPU pool hardware. 
A surgical edit plan has been formulated for all 4 files:
- **TRD.md Line 55**: Correct comparison to $\le 80.00 \text{ GB (Requires 1x NVIDIA A100 80GB or 1x H100 80GB, or Multi-GPU 2x L4 24GB / 2x A10G 24GB...)}$
- **architecture.md Line 354 & Pool Listings**: Remove "L4 48GB", "n2d-standard-8 as GPU", "32GB GPU", and harmonize pool listings to `(NVIDIA L4 / A10G / A100 / H100)`.
- **State.md Lines 17 & 87**: Clarify 80GB GPU pools (`a2-highgpu-1g` A100 80GB / H100 80GB) or multi-GPU for 32B model inference (28.00 GB VRAM), reserving `g2-standard-8` (24GB L4) for lighter workloads/embeddings/speculative lookup.
- **PRD.md Line 90**: Harmonize SLA-01 GPU string to `(NVIDIA L4 / A10G / A100 / H100)`.

Detailed analysis report is written to `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\.agents\teamwork_preview_explorer_m1_1\analysis.md`.

---

## 5. Verification Method

To verify:
1. View `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\.agents\teamwork_preview_explorer_m1_1\analysis.md` for full line-by-line diffs and rationale.
2. Inpect lines 50–55 in `TRD.md`, line 354 in `architecture.md`, lines 17 and 87 in `State.md`, and line 90 in `PRD.md`.
3. Invalidation condition: If any text in `TRD.md` still asserts that 28.00 GB fits in a 24GB GPU or 32GB GPU, or if `architecture.md` still references "L4 48GB" or "n2d-standard-8" as a GPU, the fix is incomplete.
