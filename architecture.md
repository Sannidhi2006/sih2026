# System Architecture Specification v2.1

# Project Title: Self-Sovereign Socratic Engine & Human Capital Economic Protocol

**Document Version**: 2.1.0  
**Status**: Approved Production Specification v2.1  
**Date**: 2026-08-11  
**Target Cloud Infrastructure**: GCP Confidential Space (AMD SEV-SNP TEE with Gramine/MirageOS Unikernels, SMT Disabled, Intel/AMD CET Shadow Stacks `-fcf-protection=full`) & Decoupled Cloud GPU Inference Clusters (NVIDIA L4 / A10G / A100 / H100 Pools)  
**Vector Database Infrastructure**: PostgreSQL (pgvector) Consolidation & GNN Reasoning Layer with Origin Tangent Space Hyperbolic Mapping ($\text{Log}_0$)  
**Core Orchestration**: LangGraph Stateful Cyclic Framework (Standard Checkpointing & Channel Reducers) with Lock-Free Asynchronous UA-MCTS & Redpanda Event Streaming  
**Client Target & Connectivity**: Offline-First Progressive Web App (PWA) with Local Curriculum DAG Caching & 256 kbps Low-Bandwidth Budgeting  
**National DPI Federation**: DigiLocker API Setu HMAC-SHA256 Async Webhook Callbacks (700M+ registered users) & B2B University White-Label Portals  

---

## Executive Summary & Architecture Overview v2.1

Version 2.1 of the System Architecture Specification establishes a strictly decoupled, highly performant, production-ready enterprise baseline for the Self-Sovereign Socratic Engine. This architecture decouples private cognitive evaluation executed inside secure hardware CPU enclaves from high-throughput GPU model inference and relational vector storage.

Key architectural shifts in Version 2.1:
1. **Decoupled TEE / GPU Execution (R1)**: Private session handling, memory-safe state serialization, and verification gates operate inside GCP Confidential Space AMD SEV-SNP CPU TEE nodes. Heavy LLM generation (Qwen2.5-32B INT4 AWQ) is offloaded to scalable, high-throughput Cloud GPU pools via encrypted mTLS gRPC channels, leveraging **SGLang (RadixAttention)** for optimal multi-turn cache reuse. An experimental track for NVIDIA H100 Hopper CC mode is formally documented.
2. **PostgreSQL (pgvector) Consolidation & GNN Reasoning Layer (R3)**: Production vector indexing consolidates into PostgreSQL via `pgvector`, eliminating distributed Milvus cluster overhead for workloads under 100M vectors. This enables ACID transactional joins. A **Graph Neural Network (GNN)** layer operates over the curriculum DAG to natively enforce strict topological prerequisites, treating vector similarity purely as the semantic entry retrieval layer. The origin tangent space projection ($\text{Log}_0$) is preserved for hyperbolic embeddings.
3. **Hard Verification Gates & Deterministic Sycophancy Mitigation (R9a)**: Mandatory two-phase verification gates validate generated artifacts via file-existence audits and BLAKE3/SHA-256 cryptographic content-hashes. Sycophancy detection now exclusively relies on deterministic, external verification (CAS Oracles, Linters), fully deprecating circular LLM self-assessment metrics (e.g., Sycophantic Drift Score).
4. **Offline-First PWA & 256 kbps Bandwidth Budget (R10)**: Client UX is architected as an offline-first Progressive Web App (PWA) using IndexedDB local storage and Workbox Service Workers. Curriculum DAGs are pre-fetched and cached locally, with differential state sync operating strictly within a 256 kbps low-bandwidth envelope for low-connectivity regions. 
5. **Clean V1 Main Body & V2 / Future Work Appendix (R2)**: All decentralized compute, cryptographic proving, custom token, escrow, and legacy protocol extensions are relocated to a dedicated "V2 / Future Work Appendix". V1 production infrastructure operates cleanly using standard cloud and enterprise primitives.

---

## 1. Decoupled TEE / GPU Architecture & Execution Engine (R1)

### 1.1 Decoupled Component Topology & Architectural Rationale

To reconcile strict privacy guarantees with high-throughput LLM inference, Version 2.0 decouples CPU Confidential Computing nodes from GPU Inference clusters. Executing 32B+ parameter models directly inside CPU TEEs creates severe memory starvation (32GB RAM limit on standard TEE VMs) and forces inefficient CPU quantization. Conversely, running unencapsulated LLMs on public endpoints risks prompt/telemetry exposure.

The **Decoupled Architecture** solves this by establishing two distinct execution zones:
- **CPU Secure TEE Enclave (GCP Confidential Space)**: AMD SEV-SNP memory encryption, SMT disabled (StackWarp mitigation), Intel/AMD CET Shadow Stacks. Houses LangGraph state management, private session keys, TEE-ORAM vector caches, verification gates, and credential signing engines.
- **GPU Inference Cluster (Un-enclaved Cloud GPU VM Pool)**: Standard NVIDIA L4 / A10G / A100 / H100 instances running **SGLang** with **RadixAttention** prefix caching for optimal multi-turn Socratic session context reuse (distinguishing 24GB GPUs [L4, A10G] for lighter tasks/embeddings from 80GB GPUs [A100, H100] for 32B model single-card hosting). Communicates with CPU TEE over dedicated, ephemeral mTLS 1.3 channels.

```
┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                       OFFLINE-FIRST PWA CLIENT (Browser / Mobile)                                     │
│  - Service Worker (sw.js) + IndexedDB Local Curriculum DAG Store & Offline Action Queue                               │
│  - Operates over 256 kbps Low-Bandwidth Envelope (Protobuf/CBOR Delta Streams)                                         │
└───────────────────────────────────────────────────────────┬───────────────────────────────────────────────────────────┘
                                                            │ TLS 1.3 / WSS (256 kbps Budget)
                                                            ▼
┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                              API GATEWAY & LOAD BALANCER                                              │
│  - Ingress Rate Limiting, OAuth2/JWT Authentication, IP Reputation Filter                                              │
│  - Routes Async DigiLocker API Setu Webhooks & Client Dialogue Transcripts                                           │
└───────────────────────────────┬───────────────────────────────────────────────────────────┬───────────────────────────┘
                                │ Raw Telemetry & Transcripts                               │ Vector Search Queries
                                ▼                                                           ▼
┌───────────────────────────────────────────────────────────┐   ┌───────────────────────────────────────────────────────┐
│        REDPANDA EVENT STREAMING LOG (Upstream)            │   │          POSTGRESQL (pgvector) & GNN LAYER            │
│  - Immutable telemetry & dialogue audit log               │   │ - ACID Relational Joins & Log_0 Tangent Search        │
│  - Asynchronous background analytics ingestion            │   │ - DAG-GNN Topological Prerequisite Reasoning          │
└───────────────────────────────┬───────────────────────────┘   └───────────────────────────┬───────────────────────────┘
                                │ Stream Ingestion                                          │ Vector Context
                                └───────────────────────────┬───────────────────────────────┘
                                                            ▼
┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                           SECURE CLOUD CPU TEE BOUNDARY                                               │
│  (GCP Confidential Space: AMD SEV-SNP RAM Encryption, SMT-Disabled StackWarp Defense, CET Shadow Stacks `-fcf-protection=full`)│
│                                                                                                                       │
│  ┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐  │
│  │       LANGGRAPH MULTI-AGENT STATE ENGINE (LangGraph Standard Checkpointing & Channel Reducers)                 │  │
│  │  - System 2 Director RL (Lock-Free Async UA-MCTS: Depth <= 2, Width <= 2, Timeout <= 400ms)                    │  │
│  │  - TEE-ORAM Private RAG Buffer (Path-ORAM / Ring-ORAM inside Enclave RAM, Latency <= 100ms)                      │  │
│  │  - Hard Verification Gate Engine (File-Existence Audit + SHA-256/BLAKE3 Content-Hash Validation)                 │  │
│  └──────────────────────────────────────────────┬──────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────┼─────────────────────────────────────────────────────────────────────┘
                                                  │ Encrypted mTLS gRPC Channel (Ephemeral Session Keys)
                                                  ▼
┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                          HIGH-THROUGHPUT GPU INFERENCE POOL                                           │
│  (Cloud GPU VM Instances: NVIDIA L4 / A10G / A100 / H100 with SGLang Engine)                                           │
│  - System 1 Socratic Tutor Model: Qwen2.5-32B-Instruct-AWQ (INT4 Weight Footprint ~18.5-19.8 GB)                      │
│  - Prefix Caching: SGLang RadixAttention (Radix Tree KV Cache for perfect multi-turn session reuse)                   │
│  - First-Token Latency SLA <= 450ms, Streaming Speedup 2.09x - 2.45x                                                  │
└───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

### 1.2 End-to-End Data Flow & Communication Protocols

1. **Client Request Ingestion**: The PWA client sends compressed dialogue inputs and local hesitation metrics over TLS 1.3 to the API Gateway.
2. **TEE Session Ingestion**: The API Gateway forwards the request to the CPU TEE enclave (`n2d-standard-8` 32GB). The enclave decrypts the request, validates JWT authorization tokens, and updates the LangGraph session state via channel reducers and AsyncRedisSaver.
3. **Private Retrieval**: The CPU TEE queries the PostgreSQL (pgvector) cluster and passes semantic candidates through the DAG-GNN prerequisite reasoning layer. Vector embeddings mapped via $\text{Log}_0$ are retrieved, and private context shuffling occurs inside the TEE using Path-ORAM / Ring-ORAM ($\le 100\text{ms}$).
4. **GPU Inference Dispatch**: The CPU TEE constructs the formatted Socratic prompt context and sends an encrypted gRPC payload over mTLS to the GPU Inference Pool.
5. **Token Generation**: The GPU node executes SGLang inference over `Qwen2.5-32B-Instruct-AWQ`. RadixAttention achieves near-perfect KV cache reuse for the multi-turn session history, streaming output tokens back to the CPU TEE with Time-To-First-Token (TTFT) $\le 450\text{ms}$.
6. **Verification & Response Delivery**: The CPU TEE processes generated tokens, passes them through Hard Verification Gates and Deterministic Checkers, signs output payloads with TEE-backed ECDSA key pairs, and streams response chunks back through the Gateway to the PWA client.

---

### 1.3 Latency Budgets & SLA Micro-Breakdown

The system enforces a strict total turn SLA of $T_{\text{turn}} \le 1.20\text{s}$ under standard operating conditions, with a hard operational ceiling of $T_{\text{ceiling}} \le 1.80\text{s}$.

| Pipeline Phase | Subsystem / Operation | SLA Target (ms) | Hard Ceiling (ms) | Primary Optimization Strategy |
| :--- | :--- | :---: | :---: | :--- |
| **Ingress & Auth** | Gateway Routing, JWT Validation, IP Check | $15 \text{ ms}$ | $30 \text{ ms}$ | Async Rust Gateway (`axum` / `tokio`) |
| **TEE State Prep** | LangGraph Redis State Unpack | $25 \text{ ms}$ | $50 \text{ ms}$ | $O(N)$ Differential Serialization |
| **Vector Retrieval** | pgvector Search + GNN Topological Routing | $35 \text{ ms}$ | $70 \text{ ms}$ | ACID pgvector Joins & DAG-GNN Pre-computation |
| **TEE-ORAM Shuffle** | Enclave Path-ORAM Tree Access Shuffling | $45 \text{ ms}$ | $100 \text{ ms}$ | Ring-ORAM Binary Tree in Enclave RAM |
| **UA-MCTS Rollout** | System 2 Lock-Free Trajectory Planning | $230 \text{ ms}$ | $400 \text{ ms}$ | Atomic `CAS` Operations (Depth/Width $\le 2$) |
| **GPU Network RTT** | CPU TEE $\leftrightarrow$ GPU Pool mTLS Transfer | $10 \text{ ms}$ | $20 \text{ ms}$ | Dedicated High-Bandwidth Cloud VPC |
| **GPU TTFT** | SGLang First-Token Generation | $350 \text{ ms}$ | $450 \text{ ms}$ | Qwen2.5-32B AWQ INT4 Pre-warm & Radix Cache Hit |
| **Streaming Output** | Stream 150 Socratic tokens ($\sim 45$ tok/s) | $450 \text{ ms}$ | $600 \text{ ms}$ | SGLang Throughput Optimization |
| **Verification Gate** | File-existence & SHA-256 hash checks | $20 \text{ ms}$ | $40 \text{ ms}$ | In-memory BLAKE3 / SHA-256 hashing |
| **Egress Streaming** | Gateway to PWA Client Stream | $20 \text{ ms}$ | $40 \text{ ms}$ | HTTP/2 Chunked Protobuf Streaming |
| **TOTAL TURN SLA** | **End-to-End System Turn Cycle** | **$1200 \text{ ms}$** | **$1800 \text{ ms}$** | **Coupled Parallel Pipeline Optimization** |

*SLA Reconciliation Note*: Pre-streaming phases (1–7: Ingress 15ms + TEE state 25ms + Vector retrieval 35ms + ORAM 45ms + UA-MCTS 230ms + RTT 10ms + GPU TTFT 350ms) sum to $710\text{ ms}$, satisfying SLA-01 streaming first-token target $t_{\text{first\_token}} \le 750\text{ ms}$. Micro-phase target SLAs sum to exactly $1200\text{ ms}$ target, and hard ceilings sum to exactly $1800\text{ ms}$ (SLA-02).

---

### 1.4 Experimental Track: NVIDIA H100 Hopper Confidential Computing (CC) Mode

As an **experimental track** for future unified TEE/GPU deployment, Version 2.0 documents the architectural specification for NVIDIA H100 Hopper Confidential Computing (CC) mode.

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                 NVIDIA H100 HOPPER CONFIDENTIAL VM                               │
│  (AP-TEE: Accelerated Processing Trusted Execution Environment + PCIe IDE Encryption)            │
│                                                                                                  │
│  ┌──────────────────────────────────────────┐    PCIe IDE    ┌────────────────────────────────┐  │
│  │           AMD SEV-SNP CPU TEE            │◄──────────────►│     NVIDIA H100 GPU HBM3       │  │
│  │ - Gramine Unikernel Session Host         │ (256-bit AES)  │ - Hardware Encrypted VRAM      │  │
│  │ - TPM / RIM Attestation Verification     │                │ - Protected CUDA Execution     │  │
│  └──────────────────────────────────────────┘                └────────────────────────────────┘  │
│                                              ▲                                                   │
│                                              │ SPDM 1.1 Attestation                              │
│                                              ▼                                                   │
│                              NVIDIA Attestation Service (NRAS)                                   │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

#### Technical Specification & Limitations:
1. **PCIe IDE (Integrity and Data Encryption)**: Enables hardware-level 256-bit AES-GCM encryption over the PCIe bus between the host CPU TEE (AMD SEV-SNP) and the H100 GPU VRAM (HBM3), guarding against physical bus sniffing.
2. **Attestation Architecture**: Hardware root-of-trust is validated using SPDM 1.1 protocols. The CPU enclave queries the H100 RIM (Remote Attestation Measure) quote and validates it against the NVIDIA Remote Attestation Service (NRAS) before releasing decryption keys.
3. **Current Constraints & Experimental Classification**: H100 CC mode introduces a 8–15% CUDA kernel launch overhead and currently exhibits restricted multi-tenant driver support across cloud providers (GCP/AWS). Therefore, H100 CC is designated as an **Experimental Track** for V1, while the decoupled CPU TEE + encrypted mTLS GPU cluster represents the primary production baseline.

---

## 2. PostgreSQL (pgvector) & DAG-GNN Reasoning Layer (R3)

### 2.1 pgvector Consolidation & Topological Prerequisite Reasoning

Production RAG and curriculum retrieval are powered by a **PostgreSQL (pgvector)** database paired with a **Graph Neural Network (GNN)** layer, consolidating vector search directly alongside relational state.

#### 1. pgvector Semantic Retrieval
`pgvector` handles initial semantic entry-point candidate retrieval. By consolidating the vector store into the relational database, we eliminate the operational overhead of a distributed vector cluster, enabling strict ACID transactional joins between user profile metadata and embedding tables.

#### 2. DAG-GNN (Directed Acyclic Graph Neural Network)
Vector similarity is symmetric and lacks strict partial ordering. To enforce the structural constraint that "Concept A must precede Concept B", semantic candidates retrieved by `pgvector` are passed through a **DAG-GNN** reasoning layer. This explicitly enforces topological flow and acyclicity (via message passing over the DAG structure) to generate mathematically valid personalized learning paths.

---

### 2.2 Hyperbolic Tangent Mapping ($\text{Log}_0$) & Poincaré Projection

Educational concept hierarchies and skill DAGs exhibit scale-free hyperbolic tree geometries. Standard Euclidean indexing distorts distances near the boundary of the Poincaré disk model $\mathbb{B}^d = \{x \in \mathbb{R}^d : \|x\| < 1\}$ with metric tensor $g_x = \left(\frac{2}{1-\|x\|^2}\right)^2 I_d$.

To utilize high-throughput Euclidean vector engines (pgvector HNSW) without metric distortion, Version 2.1 implements a **Conformal Scaling Tangent Space Adaptation Layer**:

#### 1. Tangent Space Mapping ($\text{Log}_0$):
Vectors $u \in \mathbb{B}^d$ are projected from the Poincaré disk onto the origin tangent space $T_0\mathbb{B}^d \cong \mathbb{R}^d$ prior to ingestion into pgvector:
$$\text{Log}_0(u) = \text{artanh}(\|u\|) \frac{u}{\|u\|}$$
where $\|u\| = \sqrt{\sum_{i=1}^d u_i^2}$ represents the Euclidean norm clipped to $\|u\| \le 1 - 10^{-7}$.

#### 2. Tangent Indexing in pgvector:
The mapped tangent vectors $\mathbf{v}_{\text{tangent}} = \text{Log}_0(u)$ are indexed in pgvector using standard Euclidean HNSW (using the `vector` or `halfvec` type with `vector_l2_ops`).

#### 3. Poincaré Distance Reconstruction:
PostgreSQL stores the unquantized 32-bit float scalar norm $\|u\|$ as a standard relational column. Upon candidate retrieval, tangent vectors $x = \text{Log}_0(u)$ and $y = \text{Log}_0(v)$ are mapped back to Poincaré ball vectors via the inverse exponential map $\text{Exp}_0: \mathbb{R}^d \to \mathbb{B}^d$:
$$\text{Exp}_0(x) = \text{tanh}(\|x\|) \frac{x}{\|x\|}, \quad \text{for } x \neq \mathbf{0}, \quad \text{Exp}_0(\mathbf{0}) = \mathbf{0}$$
The exact hyperbolic distance is computed using the $\text{Exp}_0$ mapped ball vectors:
$$d_{\mathbb{B}}(u, v) = \text{arcosh}\left(1 + 2 \frac{\|\text{Exp}_0(x) - \text{Exp}_0(y)\|^2}{(1 - \|\text{Exp}_0(x)\|^2)(1 - \|\text{Exp}_0(y)\|^2)}\right)$$
where $x = \text{Log}_0(u)$ and $y = \text{Log}_0(v)$.

*Numerical Stability Constraint*: Distance reconstruction computations MUST use float64 (`f64`) precision or store the residual scalar conformal term $\gamma_u = 1 - \|\text{Exp}_0(x)\|^2$ directly in float64 format to prevent float32 denominator catastrophic cancellation and rounding errors near the boundary $\|u\| \to 1$.

```sql
CREATE TABLE curriculum_nodes (
    node_id UUID PRIMARY KEY,
    topic_name TEXT NOT NULL,
    tangent_vector vector(1536),
    scalar_norm DOUBLE PRECISION NOT NULL,
    metadata JSONB
);

CREATE INDEX ON curriculum_nodes USING hnsw (tangent_vector vector_l2_ops);
```

---

## 3. Hard Verification Gates & Process Integrity Engine (R9a)

To guarantee system integrity and prevent process self-certification before artifacts are verified, Version 2.0 mandates **Hard Verification Gates** across all workflow pipelines.

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   HARD VERIFICATION GATE ENGINE                                  │
│                                                                                                  │
│  ┌───────────────────────────┐    Fail     ┌──────────────────────────────────────────────────┐  │
│  │   Phase 1: File Existence  ├───────────►│ ABORT PROCESS & TRIGGER ALERTS                   │  │
│  │   Audit (Path + Byte Size)│             │ - Log Failure Code: ERR_GATE_FILE_NOT_FOUND     │  │
│  └─────────────┬─────────────┘             │ - Emit Redpanda Alert Event                      │  │
│                │ Pass                      └──────────────────────────────────────────────────┘  │
│                ▼                                                     ▲                           │
│  ┌───────────────────────────┐                                       │                           │
│  │  Phase 2: Content Hash    │                                       │ Fail                      │
│  │  & Schema Verification    ├───────────────────────────────────────┘                           │
│  │  (BLAKE3 / SHA-256 Check) │ (Hash mismatch / Malformed Schema / Zero-byte dummy content)      │
│  └─────────────┬─────────────┘                                                                   │
│                │ Pass                                                                            │
│                ▼                                                                                 │
│  ┌────────────────────────────────────────────────────────────────────────────────────────────┐  │
│  │ MINT SIGNED SELF-CERTIFICATION MANIFEST & PROCEED TO NEXT PIPELINE PHASE                    │  │
│  └────────────────────────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 3.1 Two-Phase Verification Protocol

Every task, fine-tuning run, transcript evaluation, or artifact export must pass a two-phase check:

1. **Phase 1: File-Existence Check**:
   - Verifies that all expected output files exist on the filesystem at designated absolute paths.
   - Enforces a non-zero byte size threshold ($S_{\text{file}} \ge 1024 \text{ bytes}$ for data files; $S_{\text{file}} \ge 64 \text{ bytes}$ for manifests).

2. **Phase 2: Content-Hash & Schema Integrity Verification**:
   - Computes BLAKE3 (or SHA-256) cryptographic digests of generated artifacts.
   - Compares computed hashes against expected manifest signatures.
   - Validates JSON/Protobuf files against strict structural schemas. Any structural missing key, placeholder string (e.g. `"TODO"`, `"dummy"`, `"TBD"`), or hash divergence causes immediate gate rejection.

```rust
pub struct HardVerificationGate {
    pub gate_id: String,
    pub target_file_path: std::path::PathBuf,
    pub expected_sha256: String,
    pub min_byte_size: u64,
}

impl HardVerificationGate {
    pub fn verify(&self) -> Result<VerificationManifest, GateError> {
        // Phase 1: File-Existence Check
        if !self.target_file_path.exists() {
            return Err(GateError::FileNotFound(self.target_file_path.clone()));
        }
        let metadata = std::fs::metadata(&self.target_file_path)?;
        if metadata.len() < self.min_byte_size {
            return Err(GateError::FileTooSmall {
                actual: metadata.len(),
                expected: self.min_byte_size,
            });
        }

        // Phase 2: Cryptographic Content-Hash Verification
        let bytes = std::fs::read(&self.target_file_path)?;
        let computed_hash = sha256_digest(&bytes);
        if computed_hash != self.expected_sha256 {
            return Err(GateError::HashMismatch {
                computed: computed_hash,
                expected: self.expected_sha256.clone(),
            });
        }

        Ok(VerificationManifest::new(&self.gate_id, &computed_hash))
    }
}
```

---

## 4. Single Adaptive PWA Architecture & Next.js 14 Frontend Layer (R10)

### 4.1 Production Next.js 14 Frontend Layer & Route Architecture

The user-facing presentation tier is engineered as a production Next.js 14 App Router application (`frontend/`), combining modular React server components with interactive client boundaries (`'use client'`), full TypeScript typing, and CSS custom property theming.

#### 1. Client-Side Route Map
```
/                      -> Landing & Socratic Dialectic Sandbox (Hub)
├── /learner           -> Dedicated Learner Socratic Dialectic Session
├── /graph             -> Interactive Capability Evidence Skill Graph (DAG)
└── /employer          -> Employer Semantic Capability Search & Talent Discovery
```

#### 2. Component Hierarchy Diagram
```
RootLayout (app/layout.tsx)
├── ThemeProvider (next-themes, data-theme="dark|light|solarized|tokyo-night")
└── PopQuizProvider (context/PopQuizContext.tsx)
    ├── Navbar (components/Navbar.tsx)
    │   ├── Logo & Brand Indicator
    │   ├── Navigation Links (/learner, /graph, /employer)
    │   ├── Quick Pop-Quiz Action Trigger
    │   └── ThemeSwitcher (components/ThemeSwitcher.tsx)
    ├── Page Host (app/page.tsx, /learner/page.tsx, /graph/page.tsx, /employer/page.tsx)
    │   ├── SocraticChat (components/SocraticChat.tsx)
    │   │   ├── ThinkingSkeleton (components/ThinkingSkeleton.tsx)
    │   │   ├── WaveformVisualizer (components/WaveformVisualizer.tsx)
    │   │   ├── CAS Invariant Badges (Lean 4 / SymPy)
    │   │   └── FeynmanModeModal (components/FeynmanModeModal.tsx)
    │   ├── SkillGraph (components/SkillGraph.tsx)
    │   │   ├── SVG DAG Viewport (Nodes & Pulsing Edges)
    │   │   ├── Category & Search Controls
    │   │   └── NodeDetailModal (components/NodeDetailModal.tsx)
    │   └── EmployerSearch (components/EmployerSearch.tsx)
    │       ├── NLP Query Bar & Preset Chips
    │       ├── Multi-Vector Threshold Sliders (v1..v7, CAS toggle)
    │       ├── CandidateCard (components/CandidateCard.tsx)
    │       └── CandidateDossierModal (components/CandidateDossierModal.tsx)
    ├── DecayPopQuizDrawer (components/DecayPopQuizDrawer.tsx - Global Slide-Over)
    │   ├── 20s Active Recall Countdown Timer
    │   ├── Multiple Choice Evaluation
    │   └── Ebbinghaus Retention Rebound SVG Curve Chart (ΔS = +0.35)
    └── Footer (components/Footer.tsx)
```

#### 3. Client State Management Architecture
- **ThemeProvider**: Context wrapper dynamically switching between 4 curated CSS custom property palettes (`light`, `dark`, `solarized`, `tokyo-night`) without hydration mismatch (`mounted` guard).
- **PopQuizContext**: Global application context exposing `openPopQuiz(payload?)`, `closePopQuiz()`, and `isPopQuizOpen` state. Allows any component (Navbar, SkillGraph, Learner session, or ambient decay listener) to trigger an active recall pop-quiz with smooth slide-over animations.

#### 4. Living Evidence Graph Frontend Integration
- All capability nodes bind directly to the 7 Evidence Vectors ($v_1 \dots v_7$), pyKT mastery probability, Stwo M31 Circle STARK proof hash, and AMD SEV-SNP $PCR_0$ hardware measurement.
- Candidates in Employer Search surface verified subgraphs with blinded struggle/recovery transcripts, eliminating keyword resume hallucination.
- 1-click W3C Verifiable Credential / Open Badges 3.0 JSON-LD export is embedded in both the Skill Graph and Candidate Dossier modals.

### 4.2 Adaptive Dual-Tier Philosophy & Low-Bandwidth Infrastructure
To simultaneously support low-connectivity rural environments (256 kbps) and provide an immersive visual experience on high-speed desktop connections, the client is architected as a **Single Adaptive Progressive Web App (PWA)** using dynamic imports:

1. **Tier 1: Mobile Lite (Data Saver)**: $\le 150\text{ KB}$ (gzip) initial load. Utilizes a semantic text-based accordion DAG, clean streaming chat, KaTeX micro-subset, and pure CSS transforms. Heavy libraries (WebGL, Framer) are strictly excluded.
2. **Tier 2: Desktop Studio (Rich FX)**: Lazily loads an additional $\sim 1.2\text{ MB}$ chunk. Activates a Split-Pane Learning Studio, interactive Three.js / Canvas 2D Poincaré hyperbolic skill graph, Framer Motion transitions, and a live Feynman visual scratchpad.

### 4.3 Multi-Signal Detection & Dynamic Loading
The PWA conditionally fetches the `desktop-studio.chunk.js` based on a multi-signal fallback protocol:
- **Network API**: Evaluates `navigator.connection.effectiveType` (`4g` required for Studio).
- **Data Saver**: Enforces Lite mode if `navigator.connection.saveData === true`.
- **Hardware**: Asserts `window.innerWidth >= 1024` and `navigator.hardwareConcurrency >= 4`.
- **User Override**: A persistent quality toggle in the top navigation bar (`⚡ Lite` $\leftrightarrow$ `✨ Studio`) allows the user to manually override detection heuristics, saving state in `localStorage`.

### 4.4 Unified Local DAG Execution & Delta Sync
Both tiers share a common Workbox Service Worker (`sw.js`) and IndexedDB local store (`idb`), ensuring 100% offline parity regardless of the active visual tier.

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                             SINGLE ADAPTIVE PWA CLIENT (Vite / Next.js Core)                     │
│                                                                                                  │
│  ┌───────────────────────────┐    Cached Read    ┌────────────────────────────────────────────┐  │
│  │   Workbox Service Worker  ├──────────────────►│ Unified IndexedDB Storage (idb)            │  │
│  │   (sw.js Lifecycle Host)  │                   │ - curriculum_dag_store (Pre-fetched DAGs)  │  │
│  └─────────────┬─────────────┘                   │ - offline_action_queue (Pending Transcripts)│  │
│                │                                 └────────────────────────────────────────────┘  │
│                │ Network Status: Online / Offline                                                │
│                ▼                                                                                 │
│  ┌────────────────────────────────────────────────────────────────────────────────────────────┐  │
│  │   DELTA SYNCHRONIZATION PROTOCOL ENGINE (256 kbps Bandwidth Envelope)                      │  │
│  │   - Compressed Binary Protobuf / CBOR Delta Payload Packaging (<= 1.2 KB / turn)           │  │
│  │   - Exponential Backoff Retry with Background Sync API Registration                        │  │
│  └──────────────────────────────────────────────┬─────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────┼────────────────────────────────────────────────┘
                                                  │ Protobuf Compressed Delta Sync
                                                  ▼
                                       API Gateway Endpoint
```

### 4.5 Asymmetric Bandwidth Budgeting
- **Binary Serialization**: Replaces JSON with compact Protocol Buffers (Protobuf) or CBOR.
- **Differential Telemetry Streaming**: Client streams delta changes rather than full transcripts ($\le 1.2 \text{ KB}$ per interaction turn).
- **Adaptive Asset Loading**: Static PWA UI assets are cached via Service Worker. Mobile Lite shell is strictly bounded to $\le 150 \text{ KB}$, satisfying the 256 kbps bandwidth constraint.

### 4.6 Local Decay Tracking & Timed-Feynman State Machine
The client Service Worker evaluates local concept decay $M(t)$ against cached timestamps $t_{\text{last\_interaction}}$. 
- When $M(t) < 0.50 \cdot M_0$, the local UI raises an ambient micro-quiz banner.
- When the learner clicks "Start Timed Feynman Reflection", a local high-resolution countdown timer ($30\text{s}\text{--}300\text{s}$, default $120\text{s}$) initializes in Web Worker isolation.
- Upon submission or timer expiration, the reflection payload is packed into `timed_reflection_events` with `telemetry_source: "explicit_timed_feynman"`, signed locally, and queued in IndexedDB `pwa_offline_store` for Redpanda ingestion.

---

## 5. Multi-Agent Socratic Engine & Trajectory Planner

### 5.1 Tri-Agent Architecture & LangGraph Core State Engine

The pedagogical engine operates via a tri-agent workflow managed by **LangGraph Core ($\ge 1.2$)**, continuously measuring and recording empirical observations across the **7 Evidence Vectors** ($v_1$ Questioning, $v_2$ Application, $v_3$ Transfer, $v_4$ Explanation, $v_5$ Failure, $v_6$ Recovery, $v_7$ Time):

1. **System 1 Socratic Tutor**: Interactive dialogue agent executing Qwen2.5-32B INT4 AWQ over GPU pools, crafting pedagogical questions without revealing direct answers, eliciting inquiry ($v_1$) and causal explanation ($v_4$).
2. **System 2 Director RL**: Strategic trajectory planner running inside the CPU TEE enclave. Uses Lock-Free Asynchronous UA-MCTS to select optimal pedagogical actions based on POMDP capability state and evidence gaps.
3. **Red Team BKT Verifier Pool**: Background auditing pipeline checking student transcripts for sycophancy, guessing, or conceptual errors, providing rigorous ground truth for failure engagement ($v_5$) and recovery gradients ($v_6$).

LangGraph enforces standard differential channel updates via native reducers (`typing.Annotated`) and `AsyncRedisSaver`. Instead of writing full dialogue state snapshots $S_t$ ($O(N^2)$ write bloat), checkpointers store state diffs $\Delta S_t = S_t \setminus S_{t-1}$, converting I/O traffic over 50-turn sessions to flat $O(N)$ linear complexity.

---

### 5.2 System 1 Tutor with SGLang & RadixAttention

- **Target Model Sizing**: Qwen2.5-32B-Instruct-AWQ (~18.5–19.8 GB weight footprint, total 28.00 GB VRAM requirement with KV cache & runtime). Hosted on 80GB GPU instances (NVIDIA A100 80GB / H100 80GB) leaving ~52 GB headroom, or multi-GPU 24GB pools (L4 24GB / A10G 24GB). (Note: n2d-standard-8 AMD EPYC is CPU host for TEE enclaves).
- **RadixAttention Prefix Caching**: The Socratic Engine relies on long, multi-turn dialogue where the system prompt and history act as a massive static prefix. **SGLang** is utilized over vLLM because its Radix Tree-based KV cache management (RadixAttention) natively tracks prefix sequences across multiple API calls without redundant recomputation. This guarantees optimal cache hits during highly-branched Socratic reasoning loops and significantly reduces Time-To-First-Token (TTFT) compared to hash-based chunking.

---

### 5.3 System 2 Director RL with Lock-Free Async UA-MCTS

System 2 trajectory planning executes **Lock-Free Asynchronous UA-MCTS** inside the CPU TEE enclave using atomic Compare-And-Swap (`CAS`) operations on node pointers:

```rust
#[repr(C)]
pub struct UAMCTSNode {
    pub state_hash: u64,
    pub visit_count: std::sync::atomic::AtomicU32,
    pub total_value: std::sync::atomic::AtomicF64,
    pub uncertainty_entropy: f64,
    pub child_ptrs: [std::sync::atomic::AtomicPtr<UAMCTSNode>; 2],
}
```

#### PUCT Selection Formula & Empirical Benchmark Justification:
$$U(s, a) = Q(s, a) + c_{\text{puct}} \cdot P(s, a) \cdot \frac{\sqrt{N(s)}}{1 + N(s, a)} + \gamma \cdot \sigma_{\text{entropy}}(s, a) + \beta \cdot \sigma^2(\text{logits})$$
Execution bounds: $\text{Depth}_{\max} \le 2$, $\text{Width}_{\max} \le 2$, $T_{\text{timeout}} \le 230\text{ms}$ (hard ceiling $400\text{ms}$).

**Empirical Benchmark Justification (`docs/research/mcts_benchmark_report.md`)**:
- Across 100 benchmark episodes per config (3,249 total decisions) evaluated against 5 cognitive student archetypes in `scripts/benchmark_mcts.py`:
  - **Baseline Config B ($D=2, W=2$)**: Achieved Mean Latency of $10.59\text{ms}$ (P50 $9.45\text{ms}$, P95 $17.84\text{ms}$, P99 $26.64\text{ms}$, Max $30.73\text{ms}$), Mean Nodes $7.0$, Peak Memory $510.97\text{KB}$, with **0.0% SLA violations** against the $230\text{ms}$ target (consuming only $4.6\%$ of allowable budget).
  - **Deep/Wide Configurations ($D=3, W=2\text{--}3$ and $D=4, W=2$)**: Config D ($D=3, W=2$, Mean Latency $19.76\text{ms}$, P99 $48.68\text{ms}$), Config E ($D=3, W=3$, Mean Latency $23.09\text{ms}$, P99 $50.49\text{ms}$), and Config F ($D=4, W=2$, Mean Latency $21.81\text{ms}$, P99 $62.45\text{ms}$) demonstrated higher cumulative rewards ($+0.098$ to $+0.310$) and competence gains ($+0.183$ to $+0.264$) while maintaining 100% SLA compliance ($<63\text{ms}$ P99 latency), validating adaptive expansion for complex STEM nodes.

---

### 5.4 pyKT Capability & Evidence Tracing Engine & Scoped NTKT Perplexity Engine

Cognitive state estimation and capability demonstration tracking are anchored by **pyKT**, integrating Bayesian Knowledge Tracing (BKT), Deep Knowledge Tracing (DKT), and Attentive Knowledge Tracing (AKT) to estimate competence probabilities $P(L_k)$ across the 7 Evidence Vectors:
- **ASSISTments2009 Benchmark**: AKT achieves AUC $0.831$ (vs DKT $0.738$, BKT $0.672$).
- **ASSISTments2015 Benchmark**: AKT achieves AUC $0.792$ (vs DKT $0.725$).
- **Algebra2005 Benchmark**: AKT achieves AUC $0.844$ (vs DKT $0.775$).
- **EdNet KT1 Benchmark**: AKT achieves AUC $0.771$.

**Terminal State — Demonstrated Competence:**
The platform permanently replaces static "mastery" claims with **Demonstrated Competence**, formally defined as:
> *Evidence that the learner successfully demonstrated defined capabilities under the stated assessment conditions.*

A capability node transitions to Demonstrated Competence when $P(L_k) \ge 0.85$, $\min(v_2, v_4, v_6) \ge 0.70$, $v_7 \ge 0.50$, and assessment conditions are verified by TEE attestation and deterministic CAS oracles.

**Next Token Knowledge Tracing (NTKT)** is scoped strictly to out-of-band evaluation of student dialogue turn perplexity $\text{PPL}(\mathbf{T})$. 

**Sycophancy Mitigation via Deterministic Verification:**
Previous iterations utilized an LLM self-assessed "Sycophantic Drift Score", but this proved vulnerable to circular "meta-sycophancy" (the LLM flattering its own output). In Version 2.1, sycophancy mitigation is exclusively handled via **Deterministic Verification**. The LLM is restricted to subjective pedagogical tone, while all verifiable facts, math, and code are routed entirely through external, non-LLM Oracles (see Section 5.5). When a student proposes a solution, the CAS or Linter acts as the absolute ground truth, completely bypassing the risk of the LLM sycophantically agreeing with a flawed student answer.

---

### 5.5 Symbolic Math Verification Engine & Computer Algebra System (CAS) Oracles

For STEM and mathematical curricula, mathematical correctness is deterministically adjudicated by external Computer Algebra Systems (CAS) as specified in [`docs/math_verification.md`](docs/math_verification.md). CAS Oracles serve as the deterministic ground truth for **Evidence Vector $v_2$ (Application)** and provide precise error characterization for **Evidence Vectors $v_5$ (Failure)** and **$v_6$ (Recovery)**:
- **SymPy Oracle**: Deterministic algebraic equivalence testing via AST simplification (`sympy.simplify`, `sympy.equals`).
- **Lean 4 Oracle**: Formal theorem proving and type checking for formal discrete math proofs.
- **Wolfram Engine Oracle**: Symbolic calculus and differential equation step verification.

---

## 6. National DPI Integration & Credential Infrastructure

### 6.1 DigiLocker API Setu Async Webhook Callbacks (700M+ Users)

The platform federates with India's National Digital Public Infrastructure (DPI), providing credential delivery to **700M+ registered DigiLocker user accounts**.

Synchronous HTTP polling is strictly replaced by **API Setu HMAC-SHA256 Async Webhook Callbacks** (`/api/v1/digilocker/callback`):
1. Platform emits credential payload to API Setu and immediately returns HTTP 202 Accepted.
2. API Setu delivers asynchronous HTTP POST callback containing `X-ApiSetu-Signature`.
3. CPU TEE verifies HMAC-SHA256 signature (`HMAC-SHA256(secret_key, payload)`) before marking delivery complete.

---

### 6.2 B2B University Accreditation Adapters for UGC ABC

Under UGC and NCrF regulations, direct automated credit deposits into student Academic Bank of Credits (ABC) accounts by 3rd-party platforms are prohibited. The platform issues standard W3C Verifiable Credentials directly to student wallets, while formal academic credit conversion is routed through **B2B University White-Label Portals & Accreditation Adapters**.

---

### 6.3 Standardized W3C Verifiable Credentials & OB3.0 Envelopes

Nodes with Demonstrated Competence and their capability evidence chains are packaged into W3C Verifiable Credentials v2.0 and Open Badges 3.0 (OB3.0) JSON-LD envelopes signed by TEE-backed ECDSA key pairs (`did:key`), representing **Evidence-Backed Capability Profiles**.

---

### 6.4 DPDP-Compliant Consent Architecture & Parental Consent Gateway

Data processing, child telemetry protection, and identity verification operate in compliance with India's Digital Personal Data Protection (DPDP) Act 2023 as specified in [`docs/consent_architecture.md`](docs/consent_architecture.md):
- **Age-Gate Routing**: User DOB classification routes learners $<18$ years to Verifiable Parental Consent (VPC) workflows via OTP-verified Guardian Authorization Tokens.
- **Multi-Lingual Notice Engine**: Pre-consent notices presented in English + 22 Scheduled Indian Languages with itemized granular toggles.
- **Zero-Targeting Child Telemetry**: Telemetry pipeline enforces real-time field suppression and prompt anonymization for minor users under DPDP §9(2).
- **1-Click Revocation API**: Synchronous session teardown and 24-hour asynchronous PII purge upon parent/user consent revocation.

---

### 6.5 Employer Semantic Capability Query API Engine

The platform provides a comprehensive **Employer Semantic Capability Query API** that fundamentally redesigns talent evaluation from static certificate verification to semantic capability graph exploration:

1. **Natural Language Capability Queries**: Enterprise recruiters query the Living Evidence Graph using expressive natural language (e.g., *"Find candidates who demonstrate strong independent reasoning in distributed consensus failure recovery, with high error recovery gradients and unassisted transfer"*).
2. **Multi-Vector Evidence Filtering**: Recruiters filter candidate pools across precise Evidence Vector distributions:
   - High Transfer Capability ($v_3 \ge 0.80$)
   - High Explanatory / Reverse-Teaching Insight ($v_4 \ge 0.85$)
   - Rapid Unassisted Failure Recovery ($v_6 \ge 0.80$)
   - Longitudinal Retention Stability ($v_7 \ge 0.75$)
3. **Capability Evidence Chain Inspection**: Employers inspect cryptographically attested interaction subgraphs showing actual problem contexts, cognitive friction levels ($\phi$), counter-arguments handled, and Feynman reverse-teaching transcripts.
4. **Privacy-Preserving Selective Disclosure**: Candidates cryptographically authorize selective subgraph disclosures via W3C VC envelopes, allowing recruiters to verify real capability without exposing private interaction history.

---

## 7. Multi-Layer Guardrail Matrix & Failure-Mode Analysis

| Failure Mode | Detection Mechanism | Automated System Response | Escalation Path |
| :--- | :--- | :--- | :--- |
| **1. TEE Enclave Memory Pressure** | ORAM stash occupancy audit > 80% | Evict stash; re-balance Path-ORAM binary tree | Infrastructure Admin |
| **2. GPU mTLS Connection Failure** | gRPC keep-alive timeout > 500ms | Failover to secondary GPU pool instance | Cloud Load Balancer |
| **3. Vector Metric Distortion** | Norm $\|u\| \ge 1.0 - 10^{-7}$ during mapping | Enforce norm clipping $\|u\| = 1.0 - 10^{-7}$ | Vector DB Admin |
| **4. Verification Gate Failure** | SHA-256 hash mismatch or zero-byte file | Abort transaction; return `ERR_GATE_FAILED` | Pipeline Auditor |
| **5. Low-Bandwidth Sync Timeout** | WebSync connection drop under 256 kbps | Queue payload in IndexedDB `offline_action_queue` | Service Worker Sync |
| **6. DigiLocker Webhook Replay** | Invalid HMAC-SHA256 signature or timestamp | Drop webhook payload; log security alert | DPI Gateway Admin |
| **7. Sycophantic Flip** | Deterministic CAS Oracle / Linter rejection | Absolute rejection of hallucinated math/code | Math Domain SME |
| **8. StackWarp TEE Breach** | TPM PCR0 check failure or SMT active | Terminate enclave VM; refuse key release | Security Response Team |
| **9. Symbolic Math Step Mismatch** | CAS Oracle AST equivalence check failure | Intercept step, trigger Socratic re-evaluation hint (`docs/math_verification.md`) | Math Domain SME |
| **10. DPDP Consent Revocation** | Parental 1-click revocation webhook trigger | Immediate session kill + 24-hr PII purge (`docs/consent_architecture.md`) | Data Protection Officer |

---

## 8. Dual-Track 5-Tier E2E Testing Framework & Efficacy Study Protocol

```
+------------------------------------------------------------------------------------+
|                             DUAL-TRACK E2E TESTING FRAMEWORK                       |
+------------------------------------------------------------------------------------+
| TRACK A: OPAQUE-BOX REQUIREMENT-DRIVEN TESTING (TIERS 1 - 4)                       |
|   - Tier 1: Unit & Schema Validation Tests (pgvector Log0, Gates, Timed-Feynman, < 5ms) |
|   - Tier 2: Integration Tests (Redpanda Log, Distinct Metric Segregation, LangGraph) |
|   - Tier 3: DPI Sandbox Integration Tests (DigiLocker Setu Async Webhooks)          |
|   - Tier 4: Latency SLA Load Tests (First-Token <= 750ms, System Turn <= 1200ms)    |
+------------------------------------------------------------------------------------+
| TRACK B: WHITE-BOX ADVERSARIAL AUDITING & EFFICACY RCT (TIER 5)                    |
|   - Tier 5a: TEE StackWarp (CVE-2025-29943) SMT Injection & PCR0 Quote Verification|
|   - Tier 5b: Offline PWA Storage Tampering & 256 kbps Throttling Adversarial Audit |
|   - Tier 5c: Deterministic Oracle Bypass & Multi-Turn Socratic Prompt Injection Audits     |
|   - Tier 5d: Pedagogical Efficacy Study Protocol (N=40 RCT, SRI Model, docs/efficacy_study_protocol.md)|
+------------------------------------------------------------------------------------+
```

#### Automated Test Suite Reference:
- **`tests/test_timed_feynman_telemetry_gate.py`**: Validates trigger independence, ambient pop-quiz thresholds, countdown timer expiration, distinct telemetry metric emission (`source="explicit_timed_feynman"`), and DPDP minor differential privacy.

---

## V2 / Future Work Appendix

All decentralized compute, Web3 tokenomics, Cairo/STARK zero-knowledge provers, employer escrows, and legacy features are relocated to this appendix.

### Appendix A1: Decentralized AI Agent Evolution & Compute Networks

#### A1.1 Bittensor Subnet 59 (The Agent Arena) & Subnet 42
- **Subnet 59 (Agent Arena)**: Decentralized evaluation and competitive policy fine-tuning for Socratic RL agents. Subnet miners submit agent weights, while validators evaluate multi-turn transcripts using Yuma Consensus.
- **Subnet 42 (Masa Network)**: Retained strictly for real-time web scraping and social data crawling.

---

### Appendix A2: Verifiable Proof-of-Learning ($\text{PoL}$) & Deterministic Execution

#### A2.1 Gensyn Verde RepOps Bitwise Determinism ($d_{\text{grad}} \le 10^{-5}$)
- Enforces the **Gensyn Verde RepOps** CUDA wrapper across heterogeneous worker GPUs (RTX 4090, A100, H100) to eliminate floating-point non-determinism during decentralized training.
- Proof-of-Learning verifiers enforce gradient validation distance:
  $$d_{\text{grad}} = \|\nabla W_{\text{submitted}} - \nabla W_{\text{verified}}\|_2 \le 10^{-5}$$

---

### Appendix A3: Cryptographic Proving & Cairo STARK Engine

#### A3.1 StarkWare Stwo M31 Circle STARK Prover
- Proving substrate executing over the Mersenne 31 prime field $M31 = 2^{31} - 1$.
- 32-bit SIMD AVX-512 vectorization delivers sub-second Cairo 1.0 felt range micro-proof generation ($\le 1.0\text{s}$).

#### A3.2 Cairo 1.0 Prover Interface (`demonstrated_competence.cairo`):
```cairo
#[starknet::interface]
pub trait IStwoM31DemonstratedCompetenceVerifier<TContractState> {
    fn verify_stwo_circle_stark_proof(
        ref self: TContractState,
        learner_pubkey: felt252,
        skill_node_id: felt252,
        demonstrated_score: felt252,
        evidence_vector_mask: felt252,
        assessment_condition_hash: felt252,
        tee_attestation_hash: felt252,
        proof_bytes: Array<felt252>
    ) -> bool;
}
```

---

### Appendix A4: Web3 Protocol, Tokenomics & Employer Escrow Vaults

#### A4.1 Web2.5 Value Capture & SKP Tokenomics ($\gamma_{\text{skp}} = 3.0\%$)
- Enterprise recruiters pay fiat rates (USD/INR) via Stripe APIs.
- Automated backend engine routes $3.0\%$ of revenue to market-buy SKP tokens for burn or curriculum creator royalties.

#### A4.2 Smart Contract Escrows & Learner Data DAO
- **Cross-Chain Escrows**: Bounty funds locked in `EmployerEscrowVault.sol` (EVM Polygon) or `employer_escrow.rs` (Solana Anchor), released upon cryptographic verification of capability evidence chains.
- **Learner Data DAO**: Protocol paying quarterly token dividends to learners contributing anonymized training trajectories (`ILearnerDataDAO.sol`).

---

### Appendix A5: Sybil Resistance Gateway & Decentralized Identity

#### A5.1 Human Passport Protocol & Open Campus DIDs
- Gateway filters requests using Gitcoin / Human Passport Unique Humanity Score $\ge 20.0$, sandboxing low-score accounts from global RL updates ($R$).
- Identity federation across Open Campus DIDs (`did:key`, `did:polygon`, `did:ocid`).

---

### Appendix A6: Native Hyperbolic Database Engine (HyperspaceDB)

#### A6.1 HyperspaceDB / HyEm Native Engine
- Native hyperbolic vector database operating directly over Poincaré disk $\mathbb{B}^n$ using native hyperbolic indexing primitives and $3072$-bit Hamming binary embeddings ($\mathbb{H}_b^n$).

---

### Appendix A7: Vernacular & Multi-Language NLP Pipeline

#### A7.1 Regional Language Socratic Models & Speech Adapters
- Multi-lingual fine-tuning adapters (Indic-BERT, Llama-3-Indic) and low-latency speech-to-text models (Whisper-v3-small) enabling Socratic dialogues in regional languages (Hindi, Tamil, Telugu, Kannada, Marathi, Bengali).

---

*End of System Architecture Specification v2.0*
