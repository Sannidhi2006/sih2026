# Milestone 1 Analysis Report: R1 VRAM Budget vs. GPU Hardware Inconsistency

**Author**: Explorer Agent (Milestone 1)  
**Date**: 2026-08-09  
**Status**: Read-Only Analysis & Surgical Edit Plan Complete  
**Scope**: `TRD.md`, `architecture.md`, `State.md`, `PRD.md`  

---

## Executive Summary

This report delivers a comprehensive, evidence-based investigation into all occurrences of GPU VRAM calculations, GPU hardware listings, and GPU pool references across the four core architecture documents: `TRD.md`, `architecture.md`, `State.md`, and `PRD.md`.

### Core Findings
1. **TRD.md (Line 55)** correctly calculates the total VRAM required for `Qwen2.5-32B-Instruct-AWQ` as **28.00 GB** ($18.50 \text{ GB weights} + 7.00 \text{ GB KV cache} + 2.50 \text{ GB runtime} = 28.00 \text{ GB}$), but erroneously asserts that this total `\le 32.00 \text{ GB (Fits in 1x NVIDIA A10G 24GB)}`. An NVIDIA A10G has only **24 GB** of VRAM. It is physically impossible for a 28.00 GB VRAM workload to fit into a single 24 GB GPU.
2. **architecture.md (Line 354)** contains multiple technical errors:
   - References a nonexistent product `"L4 24GB/48GB pools"` (NVIDIA L4 GPUs exist exclusively in a 24 GB VRAM variant).
   - Misidentifies `"n2d-standard-8"` (a GCP AMD EPYC CPU VM type used for TEE enclaves) as a GPU instance type.
   - References fictitious `"32GB GPU instances"`.
   - Claims 18.5–19.8 GB model weights leave ~12–13 GB headroom in a 32GB GPU, ignoring that total VRAM including KV cache (7.00 GB) and runtime (2.50 GB) equals 28.00 GB, which cannot fit on single 24GB GPUs (L4 or A10G).
3. **State.md (Lines 17 & 87)** states that heavy `Qwen2.5-32B INT4` model inference runs on standard GCP GPU pools (`g2-standard-8`). A GCP `g2-standard-8` instance contains a single NVIDIA L4 GPU with **24 GB** VRAM. Because 28.00 GB > 24 GB, `g2-standard-8` alone cannot host 32B model inference.
4. **PRD.md (Line 90)** omits `A10G` in the SLA-01 hardware specification listing `(NVIDIA L4/A100/H100)`.

To resolve these inconsistencies across the project, GPU hardware roles across all 4 documents must be strictly and consistently categorized into two tiers:
- **24 GB Tier (NVIDIA L4 24GB / A10G 24GB / GCP `g2-standard-8`)**: For lighter workloads, vector/embedding processing, speculative N-gram lookup, or multi-GPU configurations.
- **80 GB Tier (NVIDIA A100 80GB / H100 80GB / GCP `a2-highgpu-1g`)**: For single-node 32B model inference (28.00 GB total VRAM, leaving ~52 GB headroom for KV cache and runtime) and 70B model inference (57.00 GB total VRAM).

---

## 1. Line-by-Line Inventory & Evidence Chain

### 1.1 `TRD.md`

| Line # | Exact Snippet | Issue / Analysis |
| :--- | :--- | :--- |
| **Line 8** | `**Target Infrastructure**: Decoupled Compute Topology — Standard Cloud GPU Cluster (NVIDIA L4 / A10G / A100 / H100) for V1 LLM Inference & Dedicated Hardware TEE...` | **Correct Baseline**: Lists full standard GPU pool: L4 (24GB), A10G (24GB), A100 (80GB), H100 (80GB). Preserve. |
| **Line 25** | `| **Standard GPU LLM Inference Pool** | **vLLM Engine on Standard Cloud GPUs (NVIDIA L4 / A10G / A100 / H100)** | Standard GPU Cloud Instances (e.g. 1x NVIDIA A100 80GB or 2x L4 24GB). Executing Qwen2.5-32B INT4 AWQ or Qwen2.5-70B INT4 AWQ with vLLM speculative N-gram lookup. |` | **Correct Example**: Correctly notes `1x NVIDIA A100 80GB or 2x L4 24GB` for 32B/70B model execution. Preserve. |
| **Line 50–55** | `$$M_{\text{GPU\_total}} = 18.50 + 7.00 + 2.50 = 28.00 \text{ GB} \le 32.00 \text{ GB (Fits in 1x NVIDIA A10G 24GB [70B requires A100 80GB])}$$` | **CRITICAL BUG**: Line 55 correctly calculates $18.50 + 7.00 + 2.50 = 28.00 \text{ GB}$, but then states $\le 32.00 \text{ GB (Fits in 1x NVIDIA A10G 24GB)}$. A 24GB A10G cannot hold 28.00 GB. 32.00 GB is an un-referenced threshold. Must be updated to point to 80GB GPUs (A100/H100 80GB) or Multi-GPU (2x 24GB). |
| **Line 57–62** | `$$M_{\text{GPU\_total}} = 39.50 + 14.00 + 3.50 = 57.00 \text{ GB} \le 80.00 \text{ GB (Fits in 1x NVIDIA A100 80GB or 1x H100 80GB)}$$` | **Correct Formula**: Math for 70B model ($57.00 \text{ GB} \le 80.00 \text{ GB}$) is mathematically valid. Preserve. |

### 1.2 `architecture.md`

| Line # | Exact Snippet | Issue / Analysis |
| :--- | :--- | :--- |
| **Line 8** | `...Decoupled Cloud GPU Inference Clusters (NVIDIA L4 / A10G / H100 Pools)` | **Incomplete List**: Omits `A100`. Harmonize to `(NVIDIA L4 / A10G / A100 / H100 Pools)`. |
| **Line 21** | `...Heavy LLM generation (Qwen2.5-32B INT4 AWQ) is offloaded to scalable, high-throughput Cloud GPU pools via encrypted mTLS gRPC channels...` | **Valid**: General description of offloading LLM generation to GPU pools. Preserve. |
| **Line 37** | `- **GPU Inference Cluster (Un-enclaved Cloud GPU VM Pool)**: Standard NVIDIA L4 / A10G / H100 instances running vLLM...` | **Incomplete List**: Omits `A100`. Harmonize to `Standard NVIDIA L4 / A10G / A100 / H100 instances`. |
| **Line 78** | `│  (Cloud GPU VM Instances: NVIDIA L4 / A10G / H100 with vLLM Engine) │` | **Diagram Box**: Harmonize string to `(Cloud GPU VM Instances: NVIDIA L4 / A10G / A100 / H100 with vLLM Engine)`. |
| **Line 354** | `- **Target Model Sizing**: Qwen2.5-32B-Instruct-AWQ (~18.5–19.8 GB weight footprint). Leaves ~12–13 GB headroom in 32GB GPU instances (n2d-standard-8 or L4 24GB/48GB pools) for KV cache and execution state.` | **CRITICAL BUG**: Contains 4 errors: 1) Nonexistent "L4 48GB"; 2) Conflates CPU TEE `n2d-standard-8` with GPU; 3) Nonexistent "32GB GPU"; 4) Ignores 28.00 GB total VRAM requirement which exceeds 24GB L4/A10G. Needs complete rewrite. |

### 1.3 `State.md`

| Line # | Exact Snippet | Issue / Analysis |
| :--- | :--- | :--- |
| **Line 17** | `Decoupled architecture: Qwen2.5-32B INT4 LLM inference running on standard GCP GPU pools (g2-standard-8), while Stwo M31 proof generation executes in GCP Confidential Space (AMD SEV-SNP TEE)...` | **INCONSISTENCY**: GCP `g2-standard-8` is a single 24GB L4 GPU instance. 32B model inference requires 28.00 GB VRAM. Update to specify 80GB GPU instances (e.g. `a2-highgpu-1g` A100 80GB or H100 80GB) or multi-GPU for 32B inference, while 24GB `g2-standard-8` L4 GPUs host lighter workloads/speculative lookup/embeddings. |
| **Line 87** | `Heavy inference (Qwen2.5-32B INT4) maps to standard GCP GPU pools (g2-standard-8), while TEE enclaves (GCP Confidential Space AMD SEV-SNP) are reserved strictly for ZKP...` | **INCONSISTENCY**: Same as line 17. Update `g2-standard-8` reference to clarify 80GB GPU pools (e.g. `a2-highgpu-1g` A100 80GB / H100 80GB or multi-GPU) for heavy 32B inference, reserving 24GB `g2-standard-8` for lighter workloads. |

### 1.4 `PRD.md`

| Line # | Exact Snippet | Issue / Analysis |
| :--- | :--- | :--- |
| **Line 8** | `...Standard Cloud GPU Cluster (NVIDIA L4 / A10G / A100 / H100) for V1 LLM Inference...` | **Correct Baseline**: Full hardware listing. Preserve. |
| **Line 29** | `...Standard cloud GPUs (NVIDIA L4 / A10G / A100 / H100) handle real-time V1 LLM inference...` | **Correct Baseline**: Full hardware listing. Preserve. |
| **Line 90** | `| **SLA-01** | **Standard GPU LLM Streaming Latency** | $t_{\text{first\_token}} \le 750\text{ms}$ streaming target (NVIDIA L4/A100/H100) | $> 1160 \text{ milliseconds}$ |` | **Minor Inconsistency**: Omits `A10G` in parenthetical. Harmonize to `(NVIDIA L4 / A10G / A100 / H100)`. |
| **Line 115** | `- **F1.1 Standard GPU Inference Pool**: ... (NVIDIA L4 / A10G / A100 / H100)...` | **Correct Baseline**: Full hardware listing. Preserve. |
| **Line 248** | `│ (NVIDIA L4 / A10G / A100 / H100) │` | **Correct Baseline**: Full hardware listing in diagram. Preserve. |

---

## 2. Precise Surgical Edit Plan

### File 1: `TRD.md`

**Target File**: `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md`  
**Location**: Line 55  
**Action**: Replace mathematically erroneous comparison string while preserving lines 50–54 and lines 56–62.

```markdown
<<<< Existing Lines 50-55
- **Qwen2.5-32B-Instruct-AWQ (4-bit INT4 quantization, group size $G=128$)**:
  $$M_{\text{weights}} = 32.5 \times 10^9 \text{ params} \times 0.5 \text{ bytes/param} \approx 16.25 \text{ GB}$$
  $$M_{\text{metadata\_overhead}} \approx 2.25 \text{ GB} \implies M_{\text{weights\_total}} \approx 18.50 \text{ GB}$$
  $$M_{\text{KV\_cache}} (32\text{k max context window}) \approx 7.00 \text{ GB}$$
  $$M_{\text{vLLM\_runtime}} \approx 2.50 \text{ GB}$$
  $$M_{\text{GPU\_total}} = 18.50 + 7.00 + 2.50 = 28.00 \text{ GB} \le 32.00 \text{ GB (Fits in 1x NVIDIA A10G 24GB [70B requires A100 80GB])}$$
==== Replacement Line 55
  $$M_{\text{GPU\_total}} = 18.50 + 7.00 + 2.50 = 28.00 \text{ GB} \le 80.00 \text{ GB (Requires 1x NVIDIA A100 80GB or 1x H100 80GB, or Multi-GPU 2x L4 24GB / 2x A10G 24GB; 70B requires A100/H100 80GB)}$$
>>>>
```

---

### File 2: `architecture.md`

**Target File**: `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md`  
**Locations**: Line 8, Line 37, Line 78, Line 354  
**Actions**:
1. Harmonize GPU pool listings on Lines 8, 37, and 78 to include `A100` alongside `L4 / A10G / H100`.
2. Rewrite Line 354 to eliminate "L4 48GB", "n2d-standard-8 as GPU", "32GB GPU", and correctly align 28.00 GB VRAM requirement with 80GB GPUs (or multi-GPU 2x 24GB).

```markdown
<<<< Line 8 Existing
**Target Cloud Infrastructure**: GCP Confidential Space (AMD SEV-SNP TEE with Gramine/MirageOS Unikernels, SMT Disabled, Intel/AMD CET Shadow Stacks `-fcf-protection=full`) & Decoupled Cloud GPU Inference Clusters (NVIDIA L4 / A10G / H100 Pools)
==== Line 8 Replacement
**Target Cloud Infrastructure**: GCP Confidential Space (AMD SEV-SNP TEE with Gramine/MirageOS Unikernels, SMT Disabled, Intel/AMD CET Shadow Stacks `-fcf-protection=full`) & Decoupled Cloud GPU Inference Clusters (NVIDIA L4 / A10G / A100 / H100 Pools)
>>>>

<<<< Line 37 Existing
- **GPU Inference Cluster (Un-enclaved Cloud GPU VM Pool)**: Standard NVIDIA L4 / A10G / H100 instances running vLLM with native Multi-Token Prediction (MTP) and N-gram prompt lookup speculative decoding. Communicates with CPU TEE over dedicated, ephemeral mTLS 1.3 channels.
==== Line 37 Replacement
- **GPU Inference Cluster (Un-enclaved Cloud GPU VM Pool)**: Standard NVIDIA L4 / A10G / A100 / H100 instances running vLLM with native Multi-Token Prediction (MTP) and N-gram prompt lookup speculative decoding. Communicates with CPU TEE over dedicated, ephemeral mTLS 1.3 channels.
>>>>

<<<< Line 78 Existing
│  (Cloud GPU VM Instances: NVIDIA L4 / A10G / H100 with vLLM Engine)                                                    │
==== Line 78 Replacement
│  (Cloud GPU VM Instances: NVIDIA L4 / A10G / A100 / H100 with vLLM Engine)                                             │
>>>>

<<<< Line 354 Existing
- **Target Model Sizing**: `Qwen2.5-32B-Instruct-AWQ` (~18.5–19.8 GB weight footprint). Leaves ~12–13 GB headroom in 32GB GPU instances (`n2d-standard-8` or L4 24GB/48GB pools) for KV cache and execution state.
==== Line 354 Replacement
- **Target Model Sizing**: `Qwen2.5-32B-Instruct-AWQ` (~18.5–19.8 GB weight footprint). Requires 28.00 GB total VRAM (18.50 GB weights + 7.00 GB KV cache + 2.50 GB runtime), deployed on 80GB GPU instances (1x NVIDIA A100 80GB or 1x H100 80GB) leaving ~52 GB VRAM headroom, or multi-GPU nodes (2x L4 24GB / 2x A10G 24GB); 24GB GPUs (L4 / A10G) serve lighter workloads, speculative N-gram lookup, and embeddings.
>>>>
```

---

### File 3: `State.md`

**Target File**: `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\State.md`  
**Locations**: Line 17, Line 87  
**Actions**: Update GCP GPU pool instance references for 32B model inference from single `g2-standard-8` (24GB L4) to 80GB GPU instances (`a2-highgpu-1g` A100 80GB / H100 80GB) or multi-GPU nodes, while clarifying `g2-standard-8` (24GB L4) role for lighter workloads/embeddings/speculative lookup.

```markdown
<<<< Line 17 Existing
| **Module 1: Decoupled TEE/GPU Compute & Security Infrastructure** | 100% | **0%** | `READY_FOR_KICKOFF` | Decoupled architecture: Qwen2.5-32B INT4 LLM inference running on standard GCP GPU pools (`g2-standard-8`), while Stwo M31 proof generation executes in GCP Confidential Space (AMD SEV-SNP TEE) with SMT disabled and Intel/AMD CET Shadow Stacks enabled (`-fcf-protection=full`). Specification v2.0 complete; software implementation 0%. |
==== Line 17 Replacement
| **Module 1: Decoupled TEE/GPU Compute & Security Infrastructure** | 100% | **0%** | `READY_FOR_KICKOFF` | Decoupled architecture: Qwen2.5-32B INT4 LLM inference (28.00 GB VRAM) running on standard GCP 80GB GPU pools (e.g. `a2-highgpu-1g` with 1x NVIDIA A100 80GB / H100 80GB, or multi-GPU; 24GB `g2-standard-8` L4 GPUs for embeddings/speculative lookup), while Stwo M31 proof generation executes in GCP Confidential Space (AMD SEV-SNP TEE) with SMT disabled and Intel/AMD CET Shadow Stacks enabled (`-fcf-protection=full`). Specification v2.0 complete; software implementation 0%. |
>>>>

<<<< Line 87 Existing
2. **Decoupled TEE/GPU Architecture (R1)**: Decoupled LLM inference from hardware TEE enclaves. Heavy inference (Qwen2.5-32B INT4) maps to standard GCP GPU pools (`g2-standard-8`), while TEE enclaves (GCP Confidential Space AMD SEV-SNP) are reserved strictly for zero-knowledge proof generation (Stwo M31) and cryptographic credential signing.
==== Line 87 Replacement
2. **Decoupled TEE/GPU Architecture (R1)**: Decoupled LLM inference from hardware TEE enclaves. Heavy inference (Qwen2.5-32B INT4 requiring 28.00 GB VRAM) maps to standard GCP 80GB GPU pools (e.g. `a2-highgpu-1g` with 1x NVIDIA A100 80GB / H100 80GB, or multi-GPU; 24GB `g2-standard-8` L4 / A10G GPUs reserved for lighter workloads, speculative N-gram lookup, and embeddings), while TEE enclaves (GCP Confidential Space AMD SEV-SNP `n2d-standard-8`) are reserved strictly for zero-knowledge proof generation (Stwo M31) and cryptographic credential signing.
>>>>
```

---

### File 4: `PRD.md`

**Target File**: `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md`  
**Location**: Line 90 (SLA-01 table entry)  
**Action**: Harmonize GPU hardware string to include `A10G`.

```markdown
<<<< Line 90 Existing
| **SLA-01** | **Standard GPU LLM Streaming Latency** | $t_{\text{first\_token}} \le 750\text{ms}$ streaming target (NVIDIA L4/A100/H100) | $> 1160 \text{ milliseconds}$ |
==== Line 90 Replacement
| **SLA-01** | **Standard GPU LLM Streaming Latency** | $t_{\text{first\_token}} \le 750\text{ms}$ streaming target (NVIDIA L4 / A10G / A100 / H100) | $> 1160 \text{ milliseconds}$ |
>>>>
```

---

## 3. Verification Method

To verify these edits independently once applied:

1. **VRAM Calculation & Hardware Alignment Check**:
   - Run grep for `28.00` across all markdown files:
     ```bash
     grep -rn "28.00" *.md
     ```
   - Verify line 55 of `TRD.md` contains `28.00 \text{ GB} \le 80.00 \text{ GB` and cites 1x A100 80GB / H100 80GB or multi-GPU (2x 24GB), with zero references claiming it fits in a 24GB A10G or 32GB GPU.

2. **Nonexistent Product Reference Check**:
   - Run grep for `48GB` across the repository:
     ```bash
     grep -rn "48GB" *.md
     ```
   - Confirm zero occurrences of `"L4 48GB"` or `"24GB/48GB"` exist in `architecture.md` or any other core file.

3. **GPU Hardware Pool Harmonization Check**:
   - Verify that all GPU hardware list strings across `TRD.md`, `architecture.md`, `State.md`, and `PRD.md` consistently read `(NVIDIA L4 / A10G / A100 / H100)`.
   - Verify that `g2-standard-8` (24GB L4) is explicitly distinguished from 80GB GPU instances (`a2-highgpu-1g` A100 80GB / H100 80GB) used for 32B model execution.

---

## 4. Conclusion & Impact Assessment

- **Risk Level**: High architectural clarity impact, low technical risk.
- **Side Effects**: None. All underlying mathematical calculations for weights ($18.50\text{ GB}$), KV cache ($7.00\text{ GB}$), runtime ($2.50\text{ GB}$), 70B model ($57.00\text{ GB}$), and latency SLAs remain 100% intact and unchanged.
- **Implementability**: The surgical edit plan provides exact line-by-line replacement blocks ready for immediate execution by an Implementer agent.
