# Milestone 1: R1 VRAM Budget vs. GPU Hardware Inconsistency Analysis

**Document Author**: Explorer Agent  
**Target Files**: `TRD.md`, `architecture.md`, `State.md`, `PRD.md`  
**Date**: 2026-08-09  
**Status**: Read-Only Analysis & Surgical Edit Plan Complete  

---

## 1. Executive Summary

A comprehensive read-only audit of the 4 core project documents (`TRD.md`, `architecture.md`, `State.md`, `PRD.md`) revealed critical hardware specification inconsistencies and mathematical contradictions regarding GPU VRAM calculations, GPU model allocations, and GPU pool listings.

### Primary Findings:
1. **Mathematical & Hardware Contradiction in `TRD.md` (Line 55)**:
   - Line 55 asserts: `M_GPU_total = 18.50 + 7.00 + 2.50 = 28.00 GB <= 32.00 GB (Fits in 1x NVIDIA A10G 24GB [70B requires A100 80GB])`.
   - **Contradiction**: A total VRAM calculation of **28.00 GB** cannot fit in a 24GB GPU (`1x NVIDIA A10G 24GB` or `1x NVIDIA L4 24GB`). Furthermore, the reference threshold `<= 32.00 GB` is arbitrary and misleading because 32GB single-GPU hardware does not exist in the project's GPU pool matrix. An 80GB GPU (such as 1x NVIDIA A100 80GB or 1x H100 80GB) or a multi-GPU configuration (e.g., 2x L4 24GB = 48GB total or 2x A10G 24GB = 48GB total) is required to host the 28.00 GB workload.
2. **Invalid Hardware Reference in `architecture.md` (Line 354)**:
   - Line 354 asserts: `Leaves ~12–13 GB headroom in 32GB GPU instances (g2-standard-8 or L4 24GB/48GB pools) for KV cache and execution state.`
   - **Hardware Error**:
     - NVIDIA L4 GPUs physically exist **only in a 24GB GDDR6 single-GPU VRAM capacity**. Referring to `"L4 24GB/48GB"` is factually incorrect.
     - GCP instance `g2-standard-8` features **1x NVIDIA L4 GPU with 24GB VRAM**, not 32GB RAM/VRAM.
     - Host requirements for Qwen2.5-32B (28.00 GB VRAM total) require an 80GB GPU (A100 80GB / H100 80GB) or multi-GPU pool (2x L4 24GB = 48GB).
3. **Mismatched Instance Mappings in `State.md` (Lines 17 & 87)**:
   - Lines 17 and 87 state that heavy Qwen2.5-32B INT4 LLM inference runs on standard GCP GPU pools (`g2-standard-8`).
   - `g2-standard-8` only supplies 1x L4 24GB (insufficient for a 28.00 GB total VRAM requirement). 32B model inference must map to 80GB GPU instances (`a2-highgpu-1g` / A100 80GB or H100 80GB) or multi-GPU instances (e.g. `g2-standard-16` / 2x L4 24GB).
4. **Hardware Pool Classification Inconsistencies across `PRD.md`, `TRD.md`, `architecture.md`, `State.md`**:
   - The core documents mix single 24GB GPU references (A10G 24GB, L4 24GB) and 80GB GPU references (A100 80GB, H100 80GB) without explicitly clarifying the tiering:
     - **24GB GPUs (A10G 24GB, L4 24GB)**: Reserved for lighter workloads, vector embeddings, small auxiliary models, or multi-GPU pools.
     - **80GB GPUs (A100 80GB, H100 80GB)**: Dedicated for 32B (28.00 GB VRAM) and 70B (57.00 GB VRAM) primary LLM inference workloads.

---

## 2. Detailed File-by-File Audit & Exact Snippets

### 2.1 Audit of `TRD.md`

#### Occurrence 1: Document Header (Line 8)
- **Line Number**: 8
- **Exact Snippet**:
  ```markdown
  **Target Infrastructure**: Decoupled Compute Topology — Standard Cloud GPU Cluster (NVIDIA L4 / A10G / A100 / H100) for V1 LLM Inference & Dedicated Hardware TEE (GCP Confidential Space / AMD SEV-SNP with Gramine Unikernels, SMT Disabled, Intel/AMD CET Shadow Stacks `-fcf-protection=full`) for Async Zero-Knowledge Proving & Credential Signing
  ```
- **Analysis**: Lists standard pool GPUs (`L4 / A10G / A100 / H100`). Requires explicit context that L4/A10G provide 24GB (for light/multi-GPU) while A100/H100 provide 80GB (for 32B/70B models).

#### Occurrence 2: Architectural Component Matrix (Line 25)
- **Line Number**: 25
- **Exact Snippet**:
  ```markdown
  | **Standard GPU LLM Inference Pool** | **vLLM Engine on Standard Cloud GPUs (NVIDIA L4 / A10G / A100 / H100)** | Standard GPU Cloud Instances (e.g. 1x NVIDIA A100 80GB or 2x L4 24GB). Executing Qwen2.5-32B INT4 AWQ or Qwen2.5-70B INT4 AWQ with vLLM speculative N-gram lookup. | Delivers ultra-fast first-token streaming response ($t_{\text{first\_token}} \le 750\text{ms}$ streaming target) without being bottlenecked by hardware enclave memory overhead or virtualization latency. |
  ```
- **Analysis**: Mentions `1x NVIDIA A100 80GB or 2x L4 24GB`. This correctly recognizes that a 28.00 GB workload needs either 1x 80GB GPU or multi-GPU (2x 24GB = 48GB total).

#### Occurrence 3: VRAM Formula for Qwen2.5-32B (Lines 50–55)
- **Line Numbers**: 50–55
- **Exact Snippet**:
  ```markdown
  - **Qwen2.5-32B-Instruct-AWQ (4-bit INT4 quantization, group size $G=128$)**:
    $$M_{\text{weights}} = 32.5 \times 10^9 \text{ params} \times 0.5 \text{ bytes/param} \approx 16.25 \text{ GB}$$
    $$M_{\text{metadata\_overhead}} \approx 2.25 \text{ GB} \implies M_{\text{weights\_total}} \approx 18.50 \text{ GB}$$
    $$M_{\text{KV\_cache}} (32\text{k max context window}) \approx 7.00 \text{ GB}$$
    $$M_{\text{vLLM\_runtime}} \approx 2.50 \text{ GB}$$
    $$M_{\text{GPU\_total}} = 18.50 + 7.00 + 2.50 = 28.00 \text{ GB} \le 32.00 \text{ GB (Fits in 1x NVIDIA A10G 24GB [70B requires A100 80GB])}$$
  ```
- **Detailed Inconsistency Analysis**:
  - Mathematical steps: $18.50 \text{ GB (weights total)} + 7.00 \text{ GB (KV cache)} + 2.50 \text{ GB (vLLM runtime)} = 28.00 \text{ GB}$. The math itself ($18.50 + 7.00 + 2.50 = 28.00$) is mathematically correct.
  - The conclusion text in Line 55 is contradictory: `28.00 GB <= 32.00 GB (Fits in 1x NVIDIA A10G 24GB [70B requires A100 80GB])`.
  - $28.00\text{ GB} > 24.00\text{ GB}$. An A10G GPU only possesses **24 GB** of physical VRAM. Claiming $28.00\text{ GB}$ fits in a 24GB GPU is a physical impossibility.
  - Comparing against `\le 32.00 \text{ GB}` creates confusion because no 32GB GPU exists in the specified cloud GPU pool (the pool consists of 24GB L4/A10G GPUs and 80GB A100/H100 GPUs).
- **Required Correction**:
  - Retain the exact mathematical terms and values ($18.50 + 7.00 + 2.50 = 28.00 \text{ GB}$).
  - Replace the comparison text with:
    `$$M_{\text{GPU\_total}} = 18.50 + 7.00 + 2.50 = 28.00 \text{ GB} \le 80.00 \text{ GB (Requires 1x NVIDIA A100 80GB or 1x H100 80GB, or 2x L4/A10G 24GB multi-GPU pool)}$$`

#### Occurrence 4: VRAM Formula for Qwen2.5-70B (Lines 57–62)
- **Line Numbers**: 57–62
- **Exact Snippet**:
  ```markdown
  - **Qwen2.5-70B-Instruct-AWQ (4-bit INT4 quantization)**:
    $$M_{\text{weights}} = 70.6 \times 10^9 \text{ params} \times 0.5 \text{ bytes/param} \approx 35.30 \text{ GB}$$
    $$M_{\text{metadata\_overhead}} \approx 4.20 \text{ GB} \implies M_{\text{weights\_total}} \approx 39.50 \text{ GB}$$
    $$M_{\text{KV\_cache}} (32\text{k max context window}) \approx 14.00 \text{ GB}$$
    $$M_{\text{vLLM\_runtime}} \approx 3.50 \text{ GB}$$
    $$M_{\text{GPU\_total}} = 39.50 + 14.00 + 3.50 = 57.00 \text{ GB} \le 80.00 \text{ GB (Fits in 1x NVIDIA A100 80GB or 1x H100 80GB)}$$
  ```
- **Analysis**: Line 62 is mathematically sound ($57.00\text{ GB} \le 80.00\text{ GB}$) and correctly identifies the 80GB requirement.

---

### 2.2 Audit of `architecture.md`

#### Occurrence 1: Infrastructure Target Header (Line 8)
- **Line Number**: 8
- **Exact Snippet**:
  ```markdown
  **Target Cloud Infrastructure**: GCP Confidential Space (AMD SEV-SNP TEE with Gramine/MirageOS Unikernels, SMT Disabled, Intel/AMD CET Shadow Stacks `-fcf-protection=full`) & Decoupled Cloud GPU Inference Clusters (NVIDIA L4 / A10G / H100 Pools)
  ```
- **Analysis**: Minor omission of A100 in header string (lists L4 / A10G / H100). Should list `(NVIDIA L4 / A10G 24GB & A100 / H100 80GB Pools)` for consistency.

#### Occurrence 2: Executive Summary R1 (Line 21)
- **Line Number**: 21
- **Exact Snippet**:
  ```markdown
  Heavy LLM generation (Qwen2.5-32B INT4 AWQ) is offloaded to scalable, high-throughput Cloud GPU pools via encrypted mTLS gRPC channels...
  ```

#### Occurrence 3: Decoupled Topology GPU Zone (Line 37)
- **Line Number**: 37
- **Exact Snippet**:
  ```markdown
  - **GPU Inference Cluster (Un-enclaved Cloud GPU VM Pool)**: Standard NVIDIA L4 / A10G / H100 instances running vLLM...
  ```

#### Occurrence 4: Architecture Diagram GPU Pool Box (Line 78)
- **Line Number**: 78
- **Exact Snippet**:
  ```markdown
  │  (Cloud GPU VM Instances: NVIDIA L4 / A10G / H100 with vLLM Engine)                                                    │
  ```

#### Occurrence 5: Model Sizing & Headroom Claim (Line 354)
- **Line Number**: 354
- **Exact Snippet**:
  ```markdown
  - **Target Model Sizing**: `Qwen2.5-32B-Instruct-AWQ` (~18.5–19.8 GB weight footprint). Leaves ~12–13 GB headroom in 32GB GPU instances (`n2d-standard-8` or L4 24GB/48GB pools) for KV cache and execution state.
  ```
- **Detailed Inconsistency Analysis**:
  - Fact 1: `"L4 24GB/48GB pools"` — Physical NVIDIA L4 GPUs only exist in **24GB** VRAM capacity. There is no single 48GB L4 GPU.
  - Fact 2: `"32GB GPU instances (n2d-standard-8 or L4 24GB/48GB pools)"` — `n2d-standard-8` is a CPU instance type (or `g2-standard-8` is a single 24GB L4 GPU instance). Neither provides 32GB VRAM.
  - Fact 3: The 32B model weight footprint (~18.5–19.8 GB) combined with KV cache (~7.0 GB) and vLLM runtime (~2.5 GB) totals **28.00 GB VRAM**, which exceeds a 24GB single GPU.
- **Required Correction**:
  - Correct Line 354 to state:
    `- **Target Model Sizing**: Qwen2.5-32B-Instruct-AWQ (~18.5–19.8 GB weight footprint, ~28.00 GB total VRAM required with KV cache and runtime). Deployed on 80GB GPU instances (NVIDIA A100 80GB / H100 80GB) or multi-GPU pools (e.g. 2x L4 24GB / 2x A10G 24GB = 48GB VRAM pool), providing ample headroom for 32k context KV cache and execution state. Single 24GB GPUs (L4 24GB / A10G 24GB) are reserved for lighter workloads and vector embeddings.`

---

### 2.3 Audit of `State.md`

#### Occurrence 1: System Readiness Index Table (Line 17)
- **Line Number**: 17
- **Exact Snippet**:
  ```markdown
  | **Module 1: Decoupled TEE/GPU Compute & Security Infrastructure** | 100% | **0%** | `READY_FOR_KICKOFF` | Decoupled architecture: Qwen2.5-32B INT4 LLM inference running on standard GCP GPU pools (`g2-standard-8`), while Stwo M31 proof generation executes in GCP Confidential Space (AMD SEV-SNP TEE) with SMT disabled and Intel/AMD CET Shadow Stacks enabled (`-fcf-protection=full`). Specification v2.0 complete; software implementation 0%. |
  ```
- **Analysis**: GCP `g2-standard-8` is equipped with **1x NVIDIA L4 GPU (24GB VRAM)**. Because Qwen2.5-32B INT4 requires **28.00 GB VRAM**, it cannot run on a single `g2-standard-8` (24GB VRAM). It requires an 80GB GPU instance (e.g., `a2-highgpu-1g` with 1x A100 80GB) or a multi-GPU instance (e.g., `g2-standard-16` with 2x L4 24GB = 48GB VRAM).

#### Occurrence 2: Architectural Component Matrix Table (Line 44)
- **Line Number**: 44
- **Exact Snippet**:
  ```markdown
  | LLM Inference Engine     | GPU Pool (Qwen2.5-32B INT4 AWQ) │ SPEC_APPROVED (0% Implementation)    │
  ```
- **Analysis**: Standard approved component line.

#### Occurrence 3: Context State Log (Line 87)
- **Line Number**: 87
- **Exact Snippet**:
  ```markdown
  2. **Decoupled TEE/GPU Architecture (R1)**: Decoupled LLM inference from hardware TEE enclaves. Heavy inference (Qwen2.5-32B INT4) maps to standard GCP GPU pools (`g2-standard-8`), while TEE enclaves (GCP Confidential Space AMD SEV-SNP) are reserved strictly for zero-knowledge proof generation (Stwo M31) and cryptographic credential signing.
  ```
- **Analysis**: Same error as Line 17. Erroneously maps 32B INT4 (28.00 GB VRAM) to single L4 24GB instance (`g2-standard-8`). Must be updated to cite 80GB GPU pools (A100 80GB / H100 80GB) or multi-GPU instances (e.g., `g2-standard-16` with 2x L4 24GB = 48GB VRAM), reserving single `g2-standard-8` (24GB) for lighter workloads/embeddings.

---

### 2.4 Audit of `PRD.md`

#### Occurrence 1: Document Header (Line 8)
- **Line Number**: 8
- **Exact Snippet**:
  ```markdown
  **Target Infrastructure**: Decoupled Compute Architecture — Standard Cloud GPU Cluster (NVIDIA L4 / A10G / A100 / H100) for V1 LLM Inference & Dedicated Hardware TEE (GCP Confidential Space / AMD SEV-SNP with Gramine Unikernels) for Zero-Knowledge Proof Generation and Credential Signing
  ```

#### Occurrence 2: Core Pillars R1 (Line 29)
- **Line Number**: 29
- **Exact Snippet**:
  ```markdown
  1. **Decoupled TEE / Standard GPU Architecture**: Standard cloud GPUs (NVIDIA L4 / A10G / A100 / H100) handle real-time V1 LLM inference (System 1 Socratic Tutor and System 2 UA-MCTS trajectory evaluation)...
  ```

#### Occurrence 3: Core Pillars R5 (Line 33)
- **Line Number**: 33
- **Exact Snippet**:
  ```markdown
  ...orchestrating an empathetic System 1 Socratic Tutor powered by **Qwen2.5-32B INT4 / 70B AWQ** on standard GPUs...
  ```

#### Occurrence 4: User Story US-01 (Line 73)
- **Line Number**: 73
- **Exact Snippet**:
  ```markdown
  | **US-01** | Alex (Learner) | As a learner, I want interactive Socratic responses to stream in under 750ms so that conversation feels natural. | Standard GPU inference achieves first-token latency $t_{\text{first\_token}} \le 750\text{ms}$ via vLLM execution over Qwen2.5-32B/70B INT4 AWQ. |
  ```

#### Occurrence 5: System SLA SLA-01 (Line 90)
- **Line Number**: 90
- **Exact Snippet**:
  ```markdown
  | **SLA-01** | **Standard GPU LLM Streaming Latency** | $t_{\text{first\_token}} \le 750\text{ms}$ streaming target (NVIDIA L4/A100/H100) | $> 1160 \text{ milliseconds}$ |
  ```

#### Occurrence 6: Feature F1.1 (Line 115)
- **Line Number**: 115
- **Exact Snippet**:
  ```markdown
  - **F1.1 Standard GPU Inference Pool**: System 1 Socratic Tutor and System 2 UA-MCTS trajectory evaluation execute on standard cloud GPU instances (NVIDIA L4 / A10G / A100 / H100)...
  ```

#### Occurrence 7: Architectural Topology Box (Lines 246–249)
- **Line Numbers**: 246–249
- **Exact Snippet**:
  ```markdown
  |  STANDARD GPU INFERENCE CLUSTER      |
  |  (NVIDIA L4 / A100 / H100)           |
  |  - vLLM Qwen2.5-32B/70B INT4 AWQ     |
  ```

- **Analysis for `PRD.md`**:
  `PRD.md` consistently lists the GPU hardware tier, but to ensure 100% cross-document alignment, all references to the GPU pool should clearly distinguish between **24GB GPUs** (A10G, L4 for lighter workloads, embeddings, or multi-GPU nodes) and **80GB GPUs** (A100 80GB, H100 80GB for 32B model inference at 28.00 GB VRAM and 70B at 57.00 GB VRAM).

---

## 3. Cross-Document GPU & VRAM Reconciliation Matrix

| Core Document | Location | Current Snippet / Claim | Identified Issue | Correct Hardware & VRAM Mapping | Required Action |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `TRD.md` | Line 8 | `(NVIDIA L4 / A10G / A100 / H100)` | Lacks VRAM tier distinction | 24GB GPUs (L4, A10G) vs 80GB GPUs (A100, H100) | Clarify 24GB vs 80GB GPU roles |
| `TRD.md` | Line 55 | `$28.00 \text{ GB} \le 32.00 \text{ GB (Fits in 1x NVIDIA A10G 24GB...)}$` | **Critical Error**: 28.00 GB VRAM does not fit in 24GB A10G; 32GB threshold invalid | 28.00 GB VRAM requires 1x A100 80GB / H100 80GB or 2x L4/A10G 24GB (48GB pool) | Surgical rewrite of line 55 while keeping math formulas intact |
| `architecture.md` | Line 8 | `(NVIDIA L4 / A10G / H100 Pools)` | Missing A100 80GB in header | NVIDIA L4 / A10G (24GB) & A100 / H100 (80GB) | Add A100 80GB to header list |
| `architecture.md` | Line 354 | `32GB GPU instances (g2-standard-8 or L4 24GB/48GB pools)` | **Critical Error**: L4 only exists in 24GB; `g2-standard-8` is 24GB L4 | 32B model at 28.00 GB VRAM requires 80GB GPUs (A100/H100) or multi-GPU 2x L4 24GB | Remove "L4 24GB/48GB", correct 32B host requirement |
| `State.md` | Line 17 | `Qwen2.5-32B INT4 LLM inference running on standard GCP GPU pools (g2-standard-8)` | **Critical Error**: `g2-standard-8` (1x L4 24GB) cannot fit 28.00 GB workload | 32B inference requires 80GB GPU pool (`a2-highgpu-1g` / A100) or multi-GPU (`g2-standard-16` / 2x L4) | Update instance citation to 80GB / multi-GPU pool |
| `State.md` | Line 87 | `Heavy inference (Qwen2.5-32B INT4) maps to standard GCP GPU pools (g2-standard-8)` | **Critical Error**: Same as line 17 | 32B inference requires 80GB GPU pool or multi-GPU pool | Update instance citation to 80GB / multi-GPU pool |
| `PRD.md` | Line 8 | `(NVIDIA L4 / A10G / A100 / H100)` | Lacks VRAM tier distinction | 24GB GPUs (L4, A10G) vs 80GB GPUs (A100, H100) | Clarify 24GB vs 80GB GPU roles in header & F1.1 |

---

## 4. Precise Surgical Edit Plan for Each Core Document

Below is the exact, line-by-line replacement specification for an Implementer agent to execute.

### 4.1 Edit Plan for `TRD.md`

#### Edit 1: Header Line 8
- **Location**: Line 8
- **Target Content**:
  ```markdown
  **Target Infrastructure**: Decoupled Compute Topology — Standard Cloud GPU Cluster (NVIDIA L4 / A10G / A100 / H100) for V1 LLM Inference & Dedicated Hardware TEE (GCP Confidential Space / AMD SEV-SNP with Gramine Unikernels, SMT Disabled, Intel/AMD CET Shadow Stacks `-fcf-protection=full`) for Async Zero-Knowledge Proving & Credential Signing
  ```
- **Replacement Content**:
  ```markdown
  **Target Infrastructure**: Decoupled Compute Topology — Standard Cloud GPU Cluster (NVIDIA L4 / A10G 24GB for light/multi-GPU & A100 / H100 80GB for 32B/70B) for V1 LLM Inference & Dedicated Hardware TEE (GCP Confidential Space / AMD SEV-SNP with Gramine Unikernels, SMT Disabled, Intel/AMD CET Shadow Stacks `-fcf-protection=full`) for Async Zero-Knowledge Proving & Credential Signing
  ```

#### Edit 2: VRAM Calculation Line 55
- **Location**: Line 55
- **Target Content**:
  ```markdown
    $$M_{\text{GPU\_total}} = 18.50 + 7.00 + 2.50 = 28.00 \text{ GB} \le 32.00 \text{ GB (Fits in 1x NVIDIA A10G 24GB [70B requires A100 80GB])}$$
  ```
- **Replacement Content**:
  ```markdown
    $$M_{\text{GPU\_total}} = 18.50 + 7.00 + 2.50 = 28.00 \text{ GB} \le 80.00 \text{ GB (Requires 1x NVIDIA A100 80GB / 1x H100 80GB, or 2x L4/A10G 24GB multi-GPU pool [70B requires A100 80GB])}$$
  ```

---

### 4.2 Edit Plan for `architecture.md`

#### Edit 1: Header Line 8
- **Location**: Line 8
- **Target Content**:
  ```markdown
  **Target Cloud Infrastructure**: GCP Confidential Space (AMD SEV-SNP TEE with Gramine/MirageOS Unikernels, SMT Disabled, Intel/AMD CET Shadow Stacks `-fcf-protection=full`) & Decoupled Cloud GPU Inference Clusters (NVIDIA L4 / A10G / H100 Pools)
  ```
- **Replacement Content**:
  ```markdown
  **Target Cloud Infrastructure**: GCP Confidential Space (AMD SEV-SNP TEE with Gramine/MirageOS Unikernels, SMT Disabled, Intel/AMD CET Shadow Stacks `-fcf-protection=full`) & Decoupled Cloud GPU Inference Clusters (NVIDIA L4 / A10G 24GB & A100 / H100 80GB Pools)
  ```

#### Edit 2: Section 5.2 Target Model Sizing Line 354
- **Location**: Line 354
- **Target Content**:
  ```markdown
  - **Target Model Sizing**: `Qwen2.5-32B-Instruct-AWQ` (~18.5–19.8 GB weight footprint). Leaves ~12–13 GB headroom in 32GB GPU instances (`n2d-standard-8` or L4 24GB/48GB pools) for KV cache and execution state.
  ```
- **Replacement Content**:
  ```markdown
  - **Target Model Sizing**: `Qwen2.5-32B-Instruct-AWQ` (~18.5–19.8 GB weight footprint, ~28.00 GB total VRAM required with KV cache and runtime). Deployed on 80GB GPU instances (NVIDIA A100 80GB / H100 80GB) or multi-GPU pools (e.g. 2x L4 24GB / 2x A10G 24GB = 48GB VRAM pool), providing ample headroom for 32k context KV cache and execution state. Single 24GB GPUs (L4 24GB / A10G 24GB) are reserved for lighter workloads and vector embeddings.
  ```

---

### 4.3 Edit Plan for `State.md`

#### Edit 1: Table Row Module 1 Line 17
- **Location**: Line 17
- **Target Content**:
  ```markdown
  | **Module 1: Decoupled TEE/GPU Compute & Security Infrastructure** | 100% | **0%** | `READY_FOR_KICKOFF` | Decoupled architecture: Qwen2.5-32B INT4 LLM inference running on standard GCP GPU pools (`g2-standard-8`), while Stwo M31 proof generation executes in GCP Confidential Space (AMD SEV-SNP TEE) with SMT disabled and Intel/AMD CET Shadow Stacks enabled (`-fcf-protection=full`). Specification v2.0 complete; software implementation 0%. |
  ```
- **Replacement Content**:
  ```markdown
  | **Module 1: Decoupled TEE/GPU Compute & Security Infrastructure** | 100% | **0%** | `READY_FOR_KICKOFF` | Decoupled architecture: Qwen2.5-32B INT4 LLM inference running on 80GB GPU pools (`a2-highgpu-1g` / A100 80GB or H100 80GB, or multi-GPU `g2-standard-16` 2x L4 24GB for 28.00 GB VRAM budget; single 24GB `g2-standard-8` L4 reserved for light/embeddings), while Stwo M31 proof generation executes in GCP Confidential Space (AMD SEV-SNP TEE) with SMT disabled and Intel/AMD CET Shadow Stacks enabled (`-fcf-protection=full`). Specification v2.0 complete; software implementation 0%. |
  ```

#### Edit 2: Context State Log Item 2 Line 87
- **Location**: Line 87
- **Target Content**:
  ```markdown
  2. **Decoupled TEE/GPU Architecture (R1)**: Decoupled LLM inference from hardware TEE enclaves. Heavy inference (Qwen2.5-32B INT4) maps to standard GCP GPU pools (`g2-standard-8`), while TEE enclaves (GCP Confidential Space AMD SEV-SNP) are reserved strictly for zero-knowledge proof generation (Stwo M31) and cryptographic credential signing.
  ```
- **Replacement Content**:
  ```markdown
  2. **Decoupled TEE/GPU Architecture (R1)**: Decoupled LLM inference from hardware TEE enclaves. Heavy inference (Qwen2.5-32B INT4 requiring 28.00 GB VRAM) maps to 80GB GCP GPU pools (`a2-highgpu-1g` / A100 80GB or H100 80GB, or multi-GPU 2x L4 24GB pools; single `g2-standard-8` 24GB L4 reserved for light workloads/embeddings), while TEE enclaves (GCP Confidential Space AMD SEV-SNP) are reserved strictly for zero-knowledge proof generation (Stwo M31) and cryptographic credential signing.
  ```

---

### 4.4 Edit Plan for `PRD.md`

#### Edit 1: Header Line 8
- **Location**: Line 8
- **Target Content**:
  ```markdown
  **Target Infrastructure**: Decoupled Compute Architecture — Standard Cloud GPU Cluster (NVIDIA L4 / A10G / A100 / H100) for V1 LLM Inference & Dedicated Hardware TEE (GCP Confidential Space / AMD SEV-SNP with Gramine Unikernels) for Zero-Knowledge Proof Generation and Credential Signing
  ```
- **Replacement Content**:
  ```markdown
  **Target Infrastructure**: Decoupled Compute Architecture — Standard Cloud GPU Cluster (NVIDIA L4 / A10G 24GB for light/multi-GPU & A100 / H100 80GB for 32B/70B) for V1 LLM Inference & Dedicated Hardware TEE (GCP Confidential Space / AMD SEV-SNP with Gramine Unikernels) for Zero-Knowledge Proof Generation and Credential Signing
  ```

#### Edit 2: Feature F1.1 Line 115
- **Location**: Line 115
- **Target Content**:
  ```markdown
  - **F1.1 Standard GPU Inference Pool**: System 1 Socratic Tutor and System 2 UA-MCTS trajectory evaluation execute on standard cloud GPU instances (NVIDIA L4 / A10G / A100 / H100), delivering ultra-fast streaming responses ($t_{\text{first\_token}} \le 200\text{ms}\text{--}500\text{ms}$).
  ```
- **Replacement Content**:
  ```markdown
  - **F1.1 Standard GPU Inference Pool**: System 1 Socratic Tutor and System 2 UA-MCTS trajectory evaluation execute on standard cloud GPU instances (NVIDIA A100 80GB / H100 80GB for 32B/70B models at 28.00 GB+ VRAM; NVIDIA L4 / A10G 24GB for auxiliary workloads, embeddings, or multi-GPU pools), delivering ultra-fast streaming responses ($t_{\text{first\_token}} \le 200\text{ms}\text{--}500\text{ms}$).
  ```

---

## 5. Verification Method & Impact Assessment

To independently verify that the proposed surgical edits eliminate all contradictions without introducing regressions:

1. **VRAM Calculation Verification**:
   - Verify that in `TRD.md`, $M_{\text{GPU\_total}} = 18.50 + 7.00 + 2.50 = 28.00 \text{ GB}$ is compared against an 80GB GPU constraint ($\le 80.00 \text{ GB}$) rather than a 24GB A10G or 32GB threshold.
2. **Hardware Accuracy Verification**:
   - Verify that all references to NVIDIA L4 GPUs accurately specify 24GB physical VRAM.
   - Verify that no references to "L4 48GB single GPU" or "32GB VRAM g2-standard-8" remain.
3. **Instance & Model Mapping Verification**:
   - Verify that Qwen2.5-32B INT4 AWQ inference (28.00 GB total VRAM) is assigned to 80GB GPUs (A100 80GB, H100 80GB) or multi-GPU pools (2x L4 24GB / 2x A10G 24GB).
   - Verify that single 24GB GPU instances (`g2-standard-8` L4 24GB, A10G 24GB) are explicitly designated for lighter workloads, embeddings, or multi-GPU node assemblies.
4. **Formula & Formatting Preservation**:
   - Verify that all un-impacted equations, variables, LaTeX math environments, markdown structures, and surrounding text remain completely untouched.

---
*End of Milestone 1 Analysis Report*
