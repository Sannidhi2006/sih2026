# System Context & Active Decision Log v2.0

# Project Title: Self-Sovereign Socratic Engine & Living Evidence Graph of Human Capability

**Document Version**: 2.1.1  
**Status**: Approved Production Context Baseline v2.1 (Living Evidence Graph & 7 Evidence Vectors)  
**Current Active Phase**: Phase 1 Sprint 1 Execution (TASK-001 Foundation Complete, TASK-002–004 Underway)  
**Last Updated**: 2026-08-18T05:30:00Z  

---

## 1. Executive Summary & Active System Context v2.0

The active system context and decision baseline have been fully updated to Version 2.1. This baseline aligns the system architecture, component boundaries, verification gates, and review processes with an enterprise production environment while relocating all decentralized compute, custom tokens, cryptographic proving circuits, escrows, and legacy extensions to a dedicated V2 / Future Work Appendix.

Version 2.1 establishes an uncheatable, privacy-preserving Socratic learning engine anchored in a **Living Evidence Graph of Human Capability** and **Capability Evidence Chains**. Recognizing that internal mental knowledge and cognitive states cannot be directly observed or proven, the platform accumulates verifiable empirical evidence across the **7 Evidence Vectors**:
1. $v_1$ **Questioning**: Probing depth, curiosity, hypothesis formulation, and Socratic inquiry.
2. $v_2$ **Application**: Direct problem execution, task completion, and deterministic CAS-verified calculation.
3. $v_3$ **Transfer**: Cross-domain synthesis and isomorphism mapping across the topological concept DAG.
4. $v_4$ **Explanation**: Active teaching, Feynman protocol, reverse-teaching Turing Novice personas, and PoTI scoring.
5. $v_5$ **Failure**: Productive struggle, misconception taxonomy categorization, and error characterization.
6. $v_6$ **Recovery**: Unassisted self-correction, hint absorption rate, and autonomous reasoning repair.
7. $v_7$ **Time**: Retention decay resistance, longitudinal stability, and spaced evaluation recurrence.

Binary "mastery" (`MASTERED`) is universally superseded by `Demonstrated Competence` (*Evidence that the learner successfully demonstrated defined capabilities under the stated assessment conditions*). The learner's **Skill Vault** is explicitly defined as their **Living evidence graph of human capability**. Static certificates and "certificate wallets" are superseded by **Evidence-backed capability profiles** wrapping cryptographic Capability Evidence Chains. Employers discover and evaluate talent via the **Employer Semantic Capability Query API**, executing sub-150ms natural language queries over the living capability graph.

Private capability attestation, session keys, state serialization, and verification gates operate inside secure hardware CPU enclaves (**GCP Confidential Space AMD SEV-SNP with Gramine/MirageOS unikernels**, SMT disabled for StackWarp CVE-2025-29943 defense, and Intel/AMD CET Shadow Stacks). Heavy LLM generation is offloaded to un-enclaved Cloud GPU inference clusters (**Qwen2.5-32B INT4 AWQ** running on NVIDIA L4 / A10G / H100 pools via vLLM with native Multi-Token Prediction and N-gram prompt lookup speculative decoding, delivering $\le 350\text{ms}$ target / $450\text{ms}$ ceiling TTFT, $t_{\text{first\_token}} \le 750\text{ms}$ streaming target, and total turn SLA $\le 1200\text{ms}$ target / $1800\text{ms}$ ceiling). An experimental track for NVIDIA H100 Hopper Confidential Computing mode is formally documented.

Vector search utilizes a distributed **Milvus** vector database cluster paired with an origin tangent space hyperbolic projection layer ($\text{Log}_0(u) = \text{artanh}(\|u\|)\frac{u}{\|u\|}$), preserving Poincaré tree hierarchy metrics while using standard Euclidean HNSW indices. Client interactions operate under an **Offline-First Progressive Web App (PWA)** model using Workbox Service Workers and local IndexedDB DAG caching, maintaining a strict **256 kbps low-bandwidth budget**. National DPI federation delivers Evidence-Backed Capability Profiles to **700M+ registered DigiLocker user accounts** via API Setu HMAC-SHA256 async webhooks (`/api/v1/digilocker/callback`) and B2B University White-Label Accreditation Adapters for UGC Academic Bank of Credits. STEM step correctness is deterministically adjudicated by a **Symbolic Math Verification Engine** (`docs/math_verification.md`). Statutory privacy and child protection comply with the **DPDP Consent Architecture** (`docs/consent_architecture.md`). Pedagogical efficacy is validated via a Small-N ($N=40$) RCT under the **Efficacy Study Protocol** (`docs/efficacy_study_protocol.md`). All workflow outputs are validated by **Hard Verification Gates** (file-existence audits and BLAKE3/SHA-256 cryptographic content-hash verification) before any pipeline self-certifies as complete. Architectural governance is hardened under an **Internal Review Process (R11)** featuring explicit review criteria, an escalation protocol, and a structured Claim Register.

```
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│                        MANDATORY HARDENED ARCHITECTURE BOUNDARIES v2.0                   │
├──────────────────────────┬───────────────────────────────────────────────────────────────┤
│ Decoupled Architecture   │ CPU Secure TEE (SEV-SNP) + Cloud GPU Pool (mTLS gRPC Channel) │
│ Enclave TEE & Security   │ GCP SEV-SNP Memory-Safe Unikernels (SMT Off, CET, PCR0 Quote) │
│ Experimental GPU TEE     │ NVIDIA H100 Hopper Confidential Computing Mode (PCIe IDE)     │
│ Vector Retrieval DB      │ Distributed Milvus Cluster + Log0 Tangent Hyperbolic Layer    │
│ Capability Substrate     │ Living Evidence Graph across 7 Vectors + Demonstrated Competence│
│ System 1 Tutor Engine    │ Qwen2.5-32B INT4 + vLLM MTP / N-gram (TTFT <= 350ms, t_token <= 750ms)│
│ Dialogue Privacy & RAG   │ Decoupled TEE-ORAM (Path/Ring-ORAM in SEV-SNP, <= 100ms)      │
│ Hard Verification Gates  │ Phase 1 File Audit + Phase 2 BLAKE3/SHA-256 Content-Hash Check│
│ Offline PWA & Sync       │ IndexedDB Local DAG Store + Workbox + 256 kbps Budget         │
│ DPI Distribution         │ DigiLocker API Setu Webhooks Delivering Capability Profiles   │
│ Review & Governance      │ R11 Internal Review Process + Structured Claim Register       │
│ Employer Product & SaaS  │ Employer Semantic Capability Query API & Stripe Fiat SaaS     │
│ Multi-Agent Engine       │ LangGraph Standard Checkpointing & Channel Reducers           │
│ Trajectory Planner       │ Lock-Free Async UA-MCTS (Depth<=2, Width<=2, Timeout<=230ms)   │
│ Symbolic Math Engine     │ CAS Oracles (SymPy/Lean 4/Wolfram, docs/math_verification.md) │
│ DPDP Consent Architecture│ Verifiable Parental Consent & 22-Lang Notice (docs/consent_arch.md)│
│ Efficacy Study Protocol  │ N=40 RCT SRI Evaluation Protocol (docs/efficacy_study_protocol.md)│
│ Testing Strategy         │ Dual-Track 5-Tier Testing Framework (Tiers 1-4 Opaque, Tier 5) │
└──────────────────────────┴───────────────────────────────────────────────────────────────┘
```

### Monorepo Code Layout Specification (TASK-001 Baseline)

```
.
├── src/                     # Core Python backend and PWA frontend modules
│   ├── api/                 # FastAPI routes (reflection, capability queries, consent)
│   ├── components/          # PWA UI components (Feynman, chat, timers)
│   ├── core/                # System configuration, constants, and security adapters
│   ├── db/                  # Milvus, pgvector, and Redis checkpointer clients
│   ├── engines/             # Algorithmic engines (pyKT, PoTI evaluator, decay)
│   ├── hyperbolic/          # Poincaré Log₀ tangent space projection adapter
│   ├── schemas/             # Pydantic schemas, Protobuf, and JSON-LD envelopes
│   ├── services/            # Frontend API clients and backend service adapters
│   ├── store/               # Frontend client state & IndexedDB stores
│   ├── telemetry/           # Redpanda event definitions & telemetry loggers
│   ├── tracing/             # pyKT capability tracing & NTKT sycophantic drift heads
│   ├── types/               # TypeScript & Python shared type interfaces
│   ├── verification/        # Hard Verification Gates & CAS math oracles
│   ├── consent/             # DPDP Act 2023 consent ledger & VPC gateway
│   └── credentials/         # W3C VC v2.0 / OB3.0 & DigiLocker Setu models
├── crates/                  # Rust workspace (stwo_host_verifier, CAS, UA-MCTS)
│   ├── Cargo.toml           # Root workspace manifest
│   └── stwo_host_verifier/  # Stwo M31 Host Verifier SDK for SEV-SNP Enclave
├── contracts/ & cairo/      # Cairo 1.0 packages (Stwo M31 circle STARK circuits)
│   ├── Scarb.toml           # Scarb Cairo package manifest
│   └── src/                 # Demonstrated Competence AIR circuits & traits
├── infra/terraform/         # Terraform configurations (GCP GPU pools & SEV-SNP VMs)
├── docs/                    # Architectural specifications & research reports
├── scripts/                 # Verification, benchmarking & testing harnesses
└── tests/                   # Pytest test suites & multi-tier E2E testing
```


---

## 2. Core Architectural Decisions Log (v2.0 Baseline)

### Decision 1: Decoupled CPU TEE & Cloud GPU Inference Cluster
- **Description**: CPU TEE execution runs on GCP `n2d-standard-8` (32 GB) Confidential VMs with AMD SEV-SNP memory encryption under Gramine/MirageOS unikernels. High-throughput LLM generation is offloaded to un-enclaved Cloud GPU VM pools via encrypted mTLS gRPC channels.
- **StackWarp Security Hardening**: Mitigates CVE-2025-29943 by enforcing mandatory SMT disablement, Intel/AMD CET Shadow Stacks (`-fcf-protection=full`), and TPM $PCR_0$ attestation quote verification via GCP Workload Identity Federation (WIF).
- **Experimental GPU TEE Track**: NVIDIA H100 Hopper CC mode (PCIe IDE encryption) is documented as an experimental track for unified TEE/GPU evaluation.

### Decision 2: Milvus Vector Database with Tangent Space Hyperbolic Layer ($\text{Log}_0$)
- **Description**: Replaces legacy standalone vector engines with a distributed **Milvus** vector database cluster (Proxy, Query, Index, Data nodes, MinIO, Etcd).
- **Hyperbolic Mapping**: Applies origin tangent space mapping $\text{Log}_0(u) = \text{artanh}(\|u\|) \frac{u}{\|u\|}$ prior to Milvus HNSW indexing. Unquantized 32-bit scalar norms $\|u\|$ are preserved to enable exact Poincaré distance reconstruction without metric distortion near the boundary.

### Decision 3: Hard Verification Gates & Self-Certification Policy
- **Description**: Mandates a two-phase verification gate (Phase 1 file-existence audit + Phase 2 BLAKE3/SHA-256 content-hash & schema integrity check) across all pipeline executions, model training runs, and transcript exports.
- **Enforcement**: Process self-certification is blocked unless cryptographic hashes match signed manifests and zero-byte or placeholder dummy content is absent.

### Decision 4: Offline-First PWA Architecture & 256 kbps Bandwidth Budget
- **Description**: Client application is built as an offline-first Progressive Web App using Workbox Service Workers and client-side IndexedDB (`curriculum_dag_store` and `offline_action_queue`) caching the local Living Evidence Graph.
- **Low-Bandwidth Envelope**: Enforces a strict 256 kbps bandwidth budget using compressed Protobuf/CBOR binary delta payloads, enabling seamless operation over degraded networks.

### Decision 5: Qwen2.5-32B INT4 AWQ & vLLM Native MTP / N-gram Decoding
- **Description**: System 1 Socratic Tutor powered by `Qwen2.5-32B-Instruct-AWQ` (~18.5–19.8 GB weight footprint), preserving ~12–13 GB headroom for KV cache and execution state.
- **Speculative Acceleration**: Uses vLLM native Multi-Token Prediction (MTP) or N-gram prompt lookup decoding (`--speculative-model ngram`), achieving $2.09\times\text{--}2.45\times$ speedups without allocating memory for a standalone draft model.

### Decision 6: LangGraph Standard Checkpointing & Differential State Management
- **Description**: Multi-turn dialogue persistence powered by **LangGraph Core ($\ge 1.2$)** with standard checkpointers (`AsyncRedisSaver` / `BaseCheckpointSaver`) and native channel reducers (`typing.Annotated[Sequence[BaseMessage], add_messages]`).
- **Scaling Optimization**: Serializes state diffs $\Delta S_t$, converting state checkpointer write bloat from quadratic $O(N^2)$ to flat linear $O(N)$ over 50+ turns, preserving the $\le 1.20\text{s}$ turn SLA.

### Decision 7: Lock-Free Asynchronous UA-MCTS Trajectory Planner
- **Description**: System 2 Director trajectory planning driven by multi-threaded, lock-free UA-MCTS using atomic Compare-And-Swap (`CAS`) operations on Rust `UAMCTSNode` pointers.
- **Selection Formula & Bounds**: Integrates PUCT with token entropy and logit variance weighting under strict execution bounds ($\text{Depth} \le 2, \text{Width} \le 2, T_{\text{timeout}} \le 230\text{ms}$).

### Decision 8: DigiLocker 700M+ Async Webhooks & Evidence-Backed Capability Profiles
- **Description**: Delivers Evidence-Backed Capability Profiles (W3C VC v2.0 / Open Badges 3.0 wrapping 7-vector Capability Evidence Chains) directly to student APAAR accounts across **700M+ registered DigiLocker users** via API Setu **HMAC-SHA256 authenticated async webhook callbacks** (`/api/v1/digilocker/callback`).
- **UGC Compliance**: Direct automated ABC credit deposits are gated behind B2B University White-Label Portals and empanelled accreditation adapters.

### Decision 9: Internal Review Process Hardening & Governance (R11)
- **Description**: Establishes a rigorous review process for technical claims and architectural changes based on Feasibility, Evidence Basis, and Scope for V1.
- **Governance Tooling**: Employs a structured Claim Register tracking claim state (`ACCEPTED`, `DEFERRED`, `REJECTED`) and an explicit escalation workflow.

### Decision 10: Employer Semantic Capability Query API & Stripe Fiat Monetization
- **Description**: Enables enterprise employers to search candidate Living Evidence Graphs using natural language capability queries and multi-vector filters (e.g. 7-vector depth, cross-domain transfer, failure recovery, longitudinal stability) rather than parsing static certificates ($t_{\text{query}} \le 150\text{ms}$). Subscription tiers and query usage are billed via Stripe fiat APIs (USD/INR). Client authentication handled via OAuth2 / JWT and TLS 1.3 session encryption.

### Decision 11: Decoupled Hardware TEE-ORAM Private RAG Retrieval
- **Description**: Replaces legacy homomorphic PIR with **TEE-ORAM** (Path-ORAM / Ring-ORAM inside AMD SEV-SNP CPU TEE memory), achieving sub-100ms (~10–50ms) access-pattern hidden retrieval.

### Decision 12: Dual-Track 5-Tier E2E Testing Framework
- **Description**: Formalized 5-tier testing suite: Tiers 1–4 Opaque-box requirement testing (unit, event log, DPI sandbox, load), Tier 5 White-box adversarial testing (TEE StackWarp injection, offline storage tampering, prompt injection).

### Decision 13: Symbolic Math Verification Engine & CAS Oracles
- **Description**: STEM step correctness is deterministically checked by external Computer Algebra System (CAS) Oracles (SymPy, Lean 4, Wolfram Engine) as specified in [`docs/math_verification.md`](docs/math_verification.md), eliminating LLM arithmetic hallucinations and operationalizing Vector 2 (Application).

### Decision 14: DPDP-Compliant Consent Architecture & Parental Consent Gateway
- **Description**: Enforces India's DPDP Act 2023 compliance (`docs/consent_architecture.md`), including Section 9 Verifiable Parental Consent (VPC) for minor users ($<18$), 22 Scheduled Language notices, zero-targeting telemetry, purpose-bound capability tracking scope, and 1-click revocation.

### Decision 15: Small-N (N=40) RCT Efficacy Study Protocol
- **Description**: Establishes a standardized experimental protocol adapted from SRI International (`docs/efficacy_study_protocol.md`) to evaluate Socratic AI tutoring gains across all 7 Evidence Vectors, learning efficiency, metacognitive calibration error reduction, and persistence.

### Decision 16: Single Adaptive PWA with Dynamic Tier Loading & Asymmetric Budgets
- **Description**: Frontend is a unified codebase serving a Mobile Lite tier ($\le 150\text{ KB}$ gzip) for 256 kbps environments and lazily loading a Desktop Studio chunk ($\sim 1.2\text{ MB}$) based on multi-signal `NetworkInformation` API detection and user overrides.
- **Offline Parity**: Both tiers share the identical IndexedDB `curriculum_dag_store` and sync via $\le 1.2\text{ KB}$ Protobuf deltas.

### Decision 17: Explicit Timed-Feynman Reflection Mode & Telemetry Metric Segregation
- **Description**: Extends passive ambient decay pop-quizzes ($M(t) < 0.50 \cdot M_0$) with an explicit, voluntary Timed-Feynman Reflection mode ($30\text{s}\text{--}300\text{s}$ countdown) callable on-demand for any concept node, operationalizing Vector 4 (Explanation) and Vector 6 (Recovery).
- **Telemetry Segregation**: Emits dedicated Redpanda telemetry events with `telemetry_source: "explicit_timed_feynman"`, capturing duration, elaboration depth, PoTI score, and decay mitigation delta $\Delta M(t)$, preventing pollution of ambient passive pop-quiz analytics.

### Decision 18: Living Evidence Graph of Human Capability & 7 Evidence Vectors
- **Description**: Replaces obsolete "proof of knowledge", static credentials, and "certificate wallets" with a **Living Evidence Graph of Human Capability**. Recognizes that internal mental knowledge cannot be directly observed; instead, continuously constructs verifiable **Capability Evidence Chains** over $(v_1, \dots, v_7)$: (1) Questioning, (2) Application, (3) Transfer, (4) Explanation, (5) Failure, (6) Recovery, (7) Time.
- **Skill Vault**: Formally defined as the *Living evidence graph of human capability*.
- **Terminal State**: Replaces `MASTERED` universally with `Demonstrated Competence` (*Evidence that the learner successfully demonstrated defined capabilities under the stated assessment conditions*).
- **Profiles**: Replaces static certificates with *Evidence-backed capability profiles*.

---

## 3. Internal Review Process Hardening & Governance (R11)

### 3.1 Review Criteria Framework

All proposed architectural additions, technical claims, or system modifications must be formally evaluated against three core criteria before being accepted into the V1 production baseline:

1. **Feasibility**:
   - Theoretical soundness, computational complexity bounds, and resource availability (e.g. RAM, GPU VRAM, TEE limits, network bandwidth).
   - Compatibility with the target 256 kbps low-bandwidth budget and sub-1.20s turn SLA.
2. **Evidence Basis**:
   - Empirical proof via reproducible benchmarks, prototype test runs, published peer-reviewed research, or hardware vendor advisories.
   - Claims lacking empirical verification or relying on unverified assumptions are flagged for audit.
3. **Scope for V1**:
   - Essential production requirements necessary for core functional, privacy, or national DPI delivery.
   - Non-essential, speculative, or high-complexity features (e.g. decentralized compute networks, Cairo STARK provers, custom tokenomics) are scoped to the V2 / Future Work Appendix.

---

### 3.2 Escalation Process & Resolution Protocol

When an architectural claim, benchmark discrepancy, or technical dispute arises, the following escalation protocol is executed:

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                               INTERNAL REVIEW ESCALATION PROTOCOL                                │
│                                                                                                  │
│  ┌───────────────────────────┐                                                                   │
│  │   1. Technical Claim      │  Architectural claim or modification proposal submitted with      │
│  │      Submission           │  supporting documentation & benchmark evidence.                   │
│  └─────────────┬─────────────┘                                                                   │
│                ▼                                                                                 │
│  ┌───────────────────────────┐    Verified Pass  ┌───────────────────────────────────────────┐  │
│  │   2. Independent Audit    ├──────────────────►│ ACCEPT & MERGE INTO V1 PRODUCTION BASELINE │  │
│  │      Review (QA/Auditor)  │                   └───────────────────────────────────────────┘  │
│  └─────────────┬─────────────┘                                                                   │
│                │ Evidence Gap / Scope Inflation / Feasibility Concern                            │
│                ▼                                                                                 │
│  ┌───────────────────────────┐                                                                   │
│  │   3. Architecture Review  │  Tri-role review panel (Implementer, QA, Specialist) evaluates    │
│  │      Board Triage         │  trade-offs against Feasibility, Evidence, & Scope.               │
│  └─────────────┬─────────────┘                                                                   │
│                ├───────────────────────────────────────┬─────────────────────────────────────────┤
│                ▼                                       ▼                                         ▼
│  ┌───────────────────────────┐       ┌──────────────────────────────────┐     ┌──────────────────┐
│  │ ACCEPT WITH MODIFICATIONS │       │ DEFER TO V2 / FUTURE WORK        │     │ REJECT CLAIM     │
│  │ (Refine scope / parameters)│       │ (Move to Appendix; preserve spec)│     │ (Invalid / Flawed)│
│  └───────────────────────────┘       └──────────────────────────────────┘     └──────────────────┘
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

### 3.3 Architectural Claim Register Template

The Architectural Claim Register tracks all technical claims, their empirical evidence basis, review verdicts, and target milestones.

| Claim ID | Claim Subject / Title | Subsystem / Target Section | Evidence Basis & Citations | Review Verdict | Target Milestone | Auditor Verification Timestamp |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| `CLM-001` | Decoupled CPU TEE / GPU Architecture | Architecture §1 / Context §2.1 | Benchmark memory profiling; GCP N2D & GPU specs | **ACCEPTED** | V1 Baseline | 2026-08-08T18:30:00Z |
| `CLM-002` | Milvus + Tangent Space Tangent Mapping | Architecture §2 / Context §2.2 | Gu et al. (2024); Milvus HNSW L2/IP Benchmarks | **ACCEPTED** | V1 Baseline | 2026-08-08T18:30:00Z |
| `CLM-003` | Hard Verification Gates Protocol | Architecture §3 / Context §2.3 | Integrity Mandate; SHA-256 / BLAKE3 specs | **ACCEPTED** | V1 Baseline | 2026-08-08T18:30:00Z |
| `CLM-004` | Offline PWA 256 kbps Bandwidth Budget | Architecture §4 / Context §2.4 | Service Worker Workbox spec; Protobuf CBOR benchmarks | **ACCEPTED** | V1 Baseline | 2026-08-08T18:30:00Z |
| `CLM-005` | DigiLocker 700M+ Async HMAC Webhooks | Architecture §6 / Context §2.8 | MeitY India National DPI Dashboard (2026); API Setu | **ACCEPTED** | V1 Baseline | 2026-08-08T18:30:00Z |
| `CLM-006` | R11 Internal Review & Claim Register | Context §3 | System Governance & ISO/IEC 42001 Auditing | **ACCEPTED** | V1 Baseline | 2026-08-08T18:30:00Z |
| `CLM-007` | NVIDIA H100 Hopper CC Mode | Architecture §1.4 / Context §2.1 | NVIDIA Hopper CC Architecture Whitepaper; PCIe IDE | **ACCEPTED** | V1 Experimental Track | 2026-08-08T18:30:00Z |
| `CLM-008` | Gensyn RepOps Deterministic PoL | Architecture Appendix A2 | Gensyn Whitepaper; CUDA Determinism Spec | **DEFERRED** | V2 Appendix | 2026-08-08T18:30:00Z |
| `CLM-009` | Bittensor Subnet 59 Agent Arena | Architecture Appendix A1 | Bittensor Registry (SN59); Agent Arena Repo | **DEFERRED** | V2 Appendix | 2026-08-08T18:30:00Z |
| `CLM-010` | StarkWare Stwo M31 Circle STARKs | Architecture Appendix A3 | StarkWare Stwo Repo; Haböck et al. (2024) | **DEFERRED** | V2 Appendix | 2026-08-08T18:30:00Z |
| `CLM-011` | SKP Token Buyback & Employer Escrow | Architecture Appendix A4 | ERC-20 / Solana Anchor Escrow Specs | **DEFERRED** | V2 Appendix | 2026-08-08T18:30:00Z |
| `CLM-012` | Native HyperspaceDB Hyperbolic Engine | Architecture Appendix A6 | HyperspaceDB Spec; Poincaré Disk Model | **DEFERRED** | V2 Appendix | 2026-08-08T18:30:00Z |
| `CLM-013` | Symbolic Math Verification Engine | Architecture §5.5 / TRD §1.1 | CAS Oracles SymPy/Lean4/Wolfram (`docs/math_verification.md`) | **ACCEPTED** | V1 Baseline | 2026-08-08T18:30:00Z |
| `CLM-014` | DPDP Consent Architecture | Architecture §6.4 / TRD §1.1 | India DPDP Act 2023 §9 (`docs/consent_architecture.md`) | **ACCEPTED** | V1 Baseline | 2026-08-08T18:30:00Z |
| `CLM-015` | Efficacy Study Protocol | Architecture §8 / TRD §1.1 | SRI International AI Tutor Framework (`docs/efficacy_study_protocol.md`) | **ACCEPTED** | V1 Baseline | 2026-08-08T18:30:00Z |
| `CLM-016` | Single Adaptive PWA Dual-Tier | Architecture §4 / Context §2 | NetworkInformation API; Vite dynamic import benchmarks | **ACCEPTED** | V1 Baseline | 2026-08-08T18:57:00Z |
| `CLM-017` | Explicit Timed-Feynman Mode & Telemetry Segregation | PRD §3 (F6/F14/F16), TRD §2.5, Arch §4.5 | Active recall / elaborative interrogation literature (Dunlosky et al., 2013); Redpanda telemetry schema | **ACCEPTED** | V1 Baseline | 2026-08-14T13:30:00Z |
| `CLM-018` | Living Evidence Graph & 7 Evidence Vectors | Architecture §1.5 / Context §2.18 | Verification of 7 evidence vectors; Dunlosky (2013), Bloom (1984) | **ACCEPTED** | V1 Baseline | 2026-08-16T08:00:00Z |
| `CLM-019` | Demonstrated Competence Terminal State | Architecture §5.4 / PRD §2 | Observable capability demonstration definition; CBE Standards | **ACCEPTED** | V1 Baseline | 2026-08-16T08:00:00Z |
| `CLM-020` | Employer Semantic Capability Query API | Architecture §7 / PRD §3 (F18) | Natural language graph retrieval benchmarks; GraphQL query SLA $\le 150\text{ms}$ | **ACCEPTED** | V1 Baseline | 2026-08-16T08:00:00Z |

---

## 4. Project File Artifact Index

| Relative File Path | Document Name & Purpose | State / Status | Baseline Version |
| :--- | :--- | :--- | :---: |
| `PRD.md` | Product Requirements Document (Vision, Personas, Features F1-F19, SLAs) | `APPROVED_BASELINE` | 2.1.0 |
| `TRD.md` | Technical Requirements Document (Stack Matrix, Code Schemas) | `SPEC_UPDATED` | 2.1.0 |
| `architecture.md` | System Architecture Specification (Decoupled TEE/GPU, Milvus, Gates, PWA, V2 Appx) | `APPROVED_BASELINE` | 2.1.0 |
| `Roadmap.md` | Project Implementation Roadmap (8 Phases, Deliverables D1.1-D8.3) | `APPROVED_BASELINE` | 2.1.1 |
| `State.md` | System Readiness Index (SRI 17 Modules, Readiness Matrix) | `ACTIVE_LOG` | 2.1.1 |
| `context.md` | System Context & Active Decision Log (Boundaries, Decisions 1-18, R11 Governance) | `APPROVED_BASELINE` | 2.1.1 |
| `validation_report.md` | Independent Architectural Validation & Verification Report | `APPROVED_BASELINE` | 2.1.0 |
| `docs/math_verification.md` | Symbolic / Tool-Verified Math Checking Specification (CAS Oracles) | `APPROVED_BASELINE` | 2.0.0 |
| `docs/consent_architecture.md` | DPDP-Compliant Consent Architecture (Age-Gate, VPC, 22-Lang Notice) | `APPROVED_BASELINE` | 2.0.0 |
| `docs/efficacy_study_protocol.md` | Efficacy Study Protocol (Small-N N=40 RCT Methodological Framework) | `APPROVED_BASELINE` | 2.0.0 |
| `Cargo.toml` | Root Rust workspace manifest for native computation crates | `IMPLEMENTED_AND_VERIFIED` | 2.1.0 |
| `contracts/Scarb.toml` | Cairo 1.0 Scarb manifest for Stwo M31 ZK capability circuits | `IMPLEMENTED_AND_VERIFIED` | 2.1.0 |
| `cairo/Scarb.toml` | Cairo 1.0 Scarb manifest for Stwo M31 ZK capability circuits | `IMPLEMENTED_AND_VERIFIED` | 2.1.0 |
| `pyproject.toml` | Root Python package manifest & dependencies | `IMPLEMENTED_AND_VERIFIED` | 2.1.0 |
| `frontend/` | Next.js 14 App Router Frontend, 4 Themes, Socratic Chat, Skill Graph, Employer Search, Pop-Quiz Drawer | `IMPLEMENTED_AND_VERIFIED` | 2.1.0 |
| `infra/terraform/` | GCP GPU pools and SEV-SNP Confidential Space Terraform modules | `SCAFFOLDED` | 2.1.0 |
| `scripts/verify_scaffold.py` | Automated monorepo scaffolding integrity test suite | `IMPLEMENTED_AND_VERIFIED` | 2.1.0 |

### 4.1 Production Next.js 14 Frontend Component Directory Map

```
frontend/
├── package.json              # Next.js 14.2, React 18.3, Tailwind 3.4, next-themes, framer-motion, lucide-react
├── tsconfig.json             # Strict TypeScript compiler configuration
├── tailwind.config.ts        # Custom theme extensions, CSS variable color maps, font definitions
├── postcss.config.mjs        # PostCSS with Tailwind & Autoprefixer
├── src/
│   ├── app/
│   │   ├── layout.tsx        # HTML wrapper, ThemeProvider, PopQuizProvider, Navbar, Footer
│   │   ├── page.tsx          # Interactive landing page & Dialectic chat sandbox
│   │   ├── globals.css       # 4 curated CSS variable theme palettes (light, dark, solarized, tokyo-night)
│   │   ├── learner/page.tsx  # Dedicated Learner Socratic Dialectic page
│   │   ├── graph/page.tsx    # Interactive Capability Evidence Skill Graph (DAG)
│   │   └── employer/page.tsx # Employer Semantic Search & Talent Discovery page
│   ├── components/
│   │   ├── ThemeProvider.tsx # next-themes wrapper with mounted state guard
│   │   ├── ThemeSwitcher.tsx # Dropdown theme selector with live color swatches
│   │   ├── Navbar.tsx        # Responsive navigation bar with quick pop-quiz trigger
│   │   ├── Footer.tsx        # Cryptographic attestation badges and standard links
│   │   ├── SocraticChat.tsx  # Socratic dialectic chat with simulated streaming & CAS badges
│   │   ├── ThinkingSkeleton.tsx # Shimmer/pulse cognitive stage reasoning loader
│   │   ├── WaveformVisualizer.tsx # 16-bar dynamic trigonometric audio frequency visualizer
│   │   ├── FeynmanModeModal.tsx # Timed reverse-teaching challenge modal with PoTI evaluation
│   │   ├── SkillGraph.tsx    # Interactive SVG DAG with 10+ nodes and pulsing gradient edges
│   │   ├── NodeDetailModal.tsx # Deep capability modal with 7 Evidence Vectors and W3C VC export
│   │   ├── EmployerSearch.tsx # NLP talent query bar, multi-vector threshold sliders, candidate grid
│   │   ├── CandidateCard.tsx # Candidate card with match score and 7-vector sparkline
│   │   ├── CandidateDossierModal.tsx # Capability dossier with blinded struggle transcripts & TEE seals
│   │   └── DecayPopQuizDrawer.tsx # Slide-over drawer with 20s timer and Ebbinghaus rebound chart
│   ├── context/
│   │   └── PopQuizContext.tsx # Global pop-quiz state manager and drawer trigger
│   ├── types/                # Strict TypeScript schemas (index.ts, graph.ts, socratic.ts, etc.)
│   ├── lib/                  # Utilities, Ebbinghaus formula engine, PoTI evaluator
│   └── data/                 # Rich mock datasets (12 nodes, 3 candidates, transcripts, quizzes)
```

---

## 5. Operational Directives for Implementation Workers

1. **Strict Non-Cheating & Integrity Mandate**: All code implementations must be genuine. Hardcoded test results, facade implementations, or circumventing verification steps will trigger immediate rejection by Forensic Auditors.
2. **v2.1 Architectural Fidelity**: All implementation code authored in `src/` must adhere strictly to the Living Evidence Graph across the 7 Evidence Vectors, terminal state Demonstrated Competence, Decoupled TEE/GPU, Milvus `Log_0` tangent mapping, Hard Verification Gates, and Offline PWA 256 kbps budget specified in `architecture.md` v2.1 and `context.md` v2.1.
3. **Claim Register Governance**: Any proposed modification to the architectural baseline must be submitted via the R11 Claim Register escalation workflow and approved prior to code implementation.

---

## V2 / Future Work Appendix

All legacy V1 mentions of decentralized compute networks, Web3 tokenomics, Cairo/STARK zero-knowledge provers, employer escrows, and related protocol extensions are relocated to this appendix.

### Appendix B1: Decentralized Compute Networks & AI Evolution
- **Bittensor Subnet 59 (Agent Arena)**: Competitive AI agent trajectory evaluation and policy evolution.
- **Bittensor Subnet 42 (Masa Network)**: Real-time web scraping and social data crawling.
- **Gensyn Verde RepOps**: Bitwise-identical CUDA execution wrappers for Proof-of-Learning validation ($d_{\text{grad}} \le 10^{-5}$).

---

### Appendix B2: Cryptographic Proving & Zero-Knowledge Circuits
- **StarkWare Stwo M31 Circle STARKs**: Mersenne 31 prime field ($p = 2^{31} - 1$) proving substrate using 32-bit AVX-512 SIMD vector registers for sub-second felt range micro-proof generation (`skill_mastery.cairo` legacy circuit reference).

---

### Appendix B3: Protocol Tokenomics & Smart Contract Escrows
- **SKP Tokenomics ($\gamma_{\text{skp}} = 3.0\%$)**: Backend fiat API value capture engine routing $3.0\%$ of revenue to market-buy and burn SKP tokens.
- **Employer Escrow Vaults**: Smart contracts (`EmployerEscrowVault.sol` on EVM Polygon, `employer_escrow.rs` on Solana Anchor) for automated bounty settlement.
- **Learner Data DAO**: Dividend distribution engine for anonymized trajectory contributors (`ILearnerDataDAO.sol`).

---

### Appendix B4: Web3 Identity & Sybil Gateway
- **Human Passport Protocol**: Gateway Sybil filtering enforcing Unique Humanity Score $\ge 20.0$, backed by 24h Redis score caching.
- **Open Campus DIDs**: Decentralized identity federation (`did:key`, `did:polygon`, `did:ocid`).

---

### Appendix B5: Native Hyperbolic Database Engine (HyperspaceDB)
- Native Poincaré disk vector database engine (HyperspaceDB / HyEm) utilizing 3072-bit Hamming binary embeddings ($\mathbb{H}_b^n$).

---

### Appendix B6: Vernacular & Multi-Language NLP Pipeline
- Regional language Socratic fine-tuning adapters (Indic-BERT, Llama-3-Indic) and low-latency speech-to-text models for multi-lingual learner interaction.

---

*End of System Context & Active Decision Log v2.0*
