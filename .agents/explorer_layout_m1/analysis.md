# Polyglot Monorepo Directory Layout Analysis Report (TASK-001)

**Document Version**: 1.0.0  
**Phase**: Phase 1 Sprint 1 (TASK-001)  
**Author**: `explorer_layout_m1`  
**Target Systems**: Python (FastAPI/LangGraph), Rust (Host Verifier, UA-MCTS, Hyperbolic SIMD, Gates), Cairo 1.0 (Stwo M31 STARK AIR Contracts), Terraform (GCP Decoupled Compute & Confidential Space TEE), TypeScript/React (Adaptive PWA)  

---

## 1. Executive Summary & Architectural Overview

The Self-Sovereign Socratic Engine is architected as a decoupled, high-performance polyglot monorepo. The repository must support five distinct technology ecosystems working in concert:
1. **Python Backend & Orchestration (`src/`)**: FastAPI REST/WebSocket endpoints, LangGraph stateful cyclic dialogue graphs with standard channel reducers, pyKT knowledge tracing models, SymPy CAS symbolic math verification, Redpanda telemetry logging, and Milvus/pgvector client adapters.
2. **Rust High-Performance & Enclave Substrate (`crates/`)**: Zero-overhead crates for Stwo M31 Host Verification SDK, TPM 2.0 PCR attestation quote parsing and Poseidon hashing, lock-free asynchronous UA-MCTS search with atomic `CAS` operations, SIMD-accelerated Poincaré $\text{Log}_0$ hyperbolic projection math, and Hard Verification Gates.
3. **Cairo 1.0 STARK Contracts (`contracts/`)**: Scarb-managed Cairo 1.0 AIR circuits compiled over the Mersenne 31 prime field ($p = 2^{31} - 1$) with strict felt boolean range assertions (`assert witness.correct_i * (1 - witness.correct_i) == 0`) and TEE attestation hash verification.
4. **Terraform Infrastructure as Code (`infra/terraform/`)**: Modular declarative infrastructure provisioning standard GCP GPU pools (NVIDIA A100 80GB, H100 80GB, L4 24GB), GCP Confidential Space AMD SEV-SNP VMs (`n2d-standard-8` 32GB) with SMT disabled (`threads_per_core = 1`) and Intel/AMD CET Shadow Stacks, Milvus/pgvector storage, Redpanda streaming, and private mTLS VPC networking across `dev` and `prod` environments.
5. **Frontend Single Adaptive PWA (`src/components/`, `src/services/`, `src/store/`, `src/types/`, `src/workers/`)**: Dual-tier Progressive Web App serving Mobile Lite ($\le 150\text{ KB}$) and Desktop Studio ($\sim 1.2\text{ MB}$) from a unified codebase over a 256 kbps low-bandwidth envelope with IndexedDB local storage and Web Worker isolated countdown timers.

### Terminology Invariant Enforcement
Per repository design invariants (and audited by `scripts/verify_terminology_invariants.py`):
- All capability proofs are termed **Demonstrated Competence** (*"Evidence that the learner successfully demonstrated defined capabilities under the stated assessment conditions"*).
- The skill hierarchy is termed the **Living Evidence Graph** (Skill Vault).
- Deprecated terms like *"proof of knowledge"*, *"proof of competence"*, *"certificate wallet"*, and obsolete enum `"MASTERED"` are strictly eliminated and replaced by `DEMONSTRATED_COMPETENCE` and Evidence-Backed Capability Profiles. Cairo contracts are named `demonstrated_competence.cairo` (not `skill_mastery.cairo`).

---

## 2. Complete Monorepo Root Directory Tree

```
SIH/
├── .agents/                        # Agent workspace metadata ONLY (no code/tests)
├── .github/
│   └── workflows/
│       └── ci.yml                  # GitHub Actions CI matrix (Python, Rust, Cairo, Terraform)
├── contracts/                      # Cairo 1.0 Stwo M31 STARK AIR Contracts
│   ├── Scarb.toml                  # Scarb Cairo package manifest
│   ├── src/
│   │   ├── lib.cairo               # Module root
│   │   ├── demonstrated_competence.cairo # IStwoM31DemonstratedCompetenceVerifier & AIR constraints
│   │   ├── competence_verifier.cairo     # 7 Evidence Vector evaluation circuit
│   │   ├── evidence_chain.cairo          # Capability Evidence Chain hashing
│   │   └── types.cairo             # Cairo data structures (Proof, EvidenceMask, Attestation)
│   └── tests/
│       └── test_demonstrated_competence.cairo # Cairo integration test suite
├── crates/                         # Rust Workspace Crates
│   ├── hyperbolic_math/            # SIMD Poincare Log0 tangent space mapping & distance
│   │   ├── Cargo.toml
│   │   ├── src/
│   │   │   ├── distance.rs         # Float64 Poincare distance reconstruction
│   │   │   ├── lib.rs
│   │   │   ├── poincare.rs         # Poincare disk primitives and norm clipping
│   │   │   ├── simd.rs             # AVX-512 / AVX2 vector accelerated math
│   │   │   └── tangent.rs          # Log0 logarithmic and Exp0 exponential mapping
│   │   └── tests/
│   │       └── test_hyperbolic.rs
│   ├── stwo_host_verifier/         # Stwo M31 Host Verifier SDK for SEV-SNP Enclave
│   │   ├── Cargo.toml
│   │   ├── src/
│   │   │   ├── lib.rs
│   │   │   ├── models.rs           # StwoM31ProofPackage & public input structs
│   │   │   └── verifier.rs         # AIR constraint & felt range verification
│   │   └── tests/
│   │       └── test_verifier.rs
│   ├── uamcts/                     # Lock-Free Asynchronous UA-MCTS Trajectory Planner
│   │   ├── Cargo.toml
│   │   ├── src/
│   │   │   ├── ffi.rs              # C FFI / PyO3 bindings for Python LangGraph
│   │   │   ├── lib.rs
│   │   │   ├── node.rs             # UAMCTSNode with Atomic CAS pointers
│   │   │   ├── puct.rs             # PUCT calculation with entropy & logits variance
│   │   │   └── search.rs           # Bounded depth/width parallel rollout search
│   │   └── tests/
│   │       └── test_mcts.rs
│   ├── verification_gate/          # Hard Verification Gate Engine (Phase 1 & Phase 2)
│   │   ├── Cargo.toml
│   │   ├── src/
│   │   │   ├── gate.rs             # HardVerificationGate struct and 2-phase pipeline
│   │   │   ├── hash.rs             # BLAKE3 / SHA-256 cryptographic digests
│   │   │   ├── lib.rs
│   │   │   └── manifest.rs         # VerificationManifest schema & generator
│   │   └── tests/
│   │       └── test_gate.rs
│   └── zkp_attestation/            # Hardware TEE Attestation & PCR0 Binding Engine
│       ├── Cargo.toml
│       ├── src/
│       │   ├── lib.rs
│       │   ├── poseidon.rs         # Poseidon hash over PCRs & WIF tokens
│       │   ├── sev_snp.rs          # AMD SEV-SNP attestation report parser
│       │   ├── tpm.rs              # TPM 2.0 PCR0-PCR3 measurement verification
│       │   └── wif.rs              # GCP Workload Identity Federation token validation
│       └── tests/
│           └── test_attestation.rs
├── docs/                           # Architectural, mathematical, & pedagogical specs
│   ├── consent_architecture.md
│   ├── efficacy_study_protocol.md
│   ├── math_verification.md
│   ├── pedagogical_spec.md
│   └── research/
├── infra/                          # Infrastructure as Code
│   └── terraform/
│       ├── environments/
│       │   ├── dev/
│       │   │   ├── main.tf
│       │   │   ├── outputs.tf
│       │   │   ├── terraform.tfvars
│       │   │   └── variables.tf
│       │   └── prod/
│       │       ├── main.tf
│       │       ├── outputs.tf
│       │       ├── terraform.tfvars
│       │       └── variables.tf
│       └── modules/
│           ├── confidential_space/ # GCP Confidential Space AMD SEV-SNP (SMT=0, CET)
│           │   ├── main.tf
│           │   ├── outputs.tf
│           │   └── variables.tf
│           ├── event_streaming/    # Redpanda C++ Kafka event bus
│           │   ├── main.tf
│           │   ├── outputs.tf
│           │   └── variables.tf
│           ├── gpu_pools/          # Standard GPU inference pool (A100/H100/L4)
│           │   ├── main.tf
│           │   ├── outputs.tf
│           │   └── variables.tf
│           ├── milvus_cluster/     # Milvus HNSW vector database
│           │   ├── main.tf
│           │   ├── outputs.tf
│           │   └── variables.tf
│           └── networking/         # VPC, subnets, mTLS security groups, Load Balancer
│               ├── main.tf
│               ├── outputs.tf
│               └── variables.tf
├── public/                         # Static web assets for PWA
│   ├── favicon.ico
│   ├── manifest.json               # PWA Web App Manifest
│   └── icons/
├── scripts/                        # Verification, benchmarking & audit scripts
│   ├── benchmark_mcts.py
│   ├── benchmark_results.json
│   ├── test_terminology_suite.py
│   ├── verify_content_hashes.py    # Hard Verification Gate: Phase 2 Content Check
│   ├── verify_files_exist.py       # Hard Verification Gate: Phase 1 Existence Check
│   └── verify_terminology_invariants.py
├── src/                            # Python Backend + React/TypeScript PWA Frontend
│   ├── __init__.py
│   ├── api/                        # FastAPI Web / REST / WebSocket Application
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI app factory, CORS, router mounts
│   │   └── routes/
│   │       ├── __init__.py
│   │       ├── competence.py       # Demonstrated Competence & Evidence status
│   │       ├── consent.py          # DPDP Act 2023 consent ledger & VPC endpoints
│   │       ├── digilocker.py       # API Setu HMAC-SHA256 webhook callback (/api/v1/digilocker/callback)
│   │       ├── employer.py         # Employer Semantic Capability Query API
│   │       ├── health.py           # Health, readiness, liveness probes
│   │       ├── math_verification.py# SymPy/Lean 4 CAS math verification endpoints
│   │       ├── reflection.py       # Timed Feynman reflection endpoints (existing)
│   │       └── socratic.py         # Socratic dialogue streaming turns (SSE/WSS)
│   ├── components/                 # Frontend React / TypeScript UI Components
│   │   ├── common/                 # Reusable atomic UI (Button, Modal, Card, Toast)
│   │   │   ├── Button.tsx
│   │   │   ├── Card.tsx
│   │   │   └── Modal.tsx
│   │   ├── dialogue/               # Socratic Dialogue Chat & Formula Viewers
│   │   │   ├── ChatContainer.tsx
│   │   │   ├── KaTeXRenderer.tsx
│   │   │   └── MessageTurn.tsx
│   │   ├── evidence_graph/         # Living Evidence Graph Visualizers
│   │   │   ├── EvidenceVectorRadar.tsx
│   │   │   ├── HyperbolicGraphCanvas.tsx
│   │   │   └── SkillNodeCard.tsx
│   │   ├── feynman/                # Timed-Feynman Reflection UI (existing)
│   │   │   ├── FeynmanCountdownTimer.tsx
│   │   │   ├── FeynmanExplanationInput.tsx
│   │   │   ├── FeynmanFeedbackCard.tsx
│   │   │   ├── FeynmanTriggerButton.tsx
│   │   │   ├── TimedFeynmanModal.tsx
│   │   │   └── index.ts
│   │   └── tier_selector/          # Adaptive Tier Toggle (Lite vs Studio)
│   │       └── TierToggle.tsx
│   ├── core/                       # Core System Configuration & Security
│   │   ├── __init__.py
│   │   ├── config.py               # Pydantic BaseSettings (GCP, TEE, GPU, Milvus, Redis)
│   │   ├── constants.py            # Global constants (SLAs, friction bounds, thresholds)
│   │   └── security.py             # HMAC-SHA256, JWT, WIF token verification
│   ├── db/                         # Database & Checkpointer Adapters
│   │   ├── __init__.py
│   │   ├── milvus_client.py        # Milvus connection pool & HNSW tangent search
│   │   ├── pgvector_client.py      # PostgreSQL pgvector fallback / relational client
│   │   └── redis_checkpointer.py   # AsyncRedisSaver for LangGraph channel diffs
│   ├── engines/                    # Core Python Cognitive & Algorithmic Engines
│   │   ├── __init__.py
│   │   ├── consent_engine.py       # DPDP consent ledger & differential privacy noise (ε=0.5, δ=10⁻⁶)
│   │   ├── evidence_graph.py       # Living Evidence Graph (Skill Vault) & Demonstrated Competence state
│   │   ├── hyperbolic_adapter.py   # Python Log0 / Exp0 adapter (calls Rust crate / fallback)
│   │   ├── math_cas_oracle.py      # SymPy & Lean 4 AST simplification oracle
│   │   ├── poti_evaluator.py       # Proof of Teaching Insight rubric scoring (existing)
│   │   ├── pykt_engine.py          # BKT, DKT, AKT capability estimation across 7 Evidence Vectors
│   │   ├── red_team.py             # Out-of-band Red Team adversary & NTKT Sycophantic Drift Score
│   │   ├── retention_decay.py      # Parametric Ebbinghaus memory decay & stability boost (existing)
│   │   ├── socratic_agent.py       # LangGraph cyclic dialogue state engine
│   │   ├── turing_novice.py        # Lobotomized Turing Novice persona with stubbornness σ
│   │   └── uamcts_planner.py       # Python wrapper for System 2 Lock-Free Async UA-MCTS
│   ├── schemas/                    # Pydantic Models & TypedDict State Schemas
│   │   ├── __init__.py
│   │   ├── competence.py           # 7 Evidence Vectors (v1..v7), Demonstrated Competence record
│   │   ├── consent.py              # DPDP consent models, Guardian OTP token
│   │   ├── credentials.py          # W3C Verifiable Credentials v2.0 & OB3.0 JSON-LD schemas
│   │   ├── dialogue.py             # SocraticDialogueState TypedDict, DialogueTurn
│   │   ├── employer.py             # Semantic Capability Query request / response schemas
│   │   ├── feynman.py              # Timed Feynman schemas (existing)
│   │   └── sync.py                 # OfflineSyncEnvelope & delta payload schemas
│   ├── services/                   # Frontend / Client API Services
│   │   ├── dialogueApi.ts          # Socratic dialogue streaming client
│   │   ├── evidenceApi.ts          # Living Evidence Graph & W3C VC client
│   │   ├── feynmanApi.ts           # Timed Feynman API client (existing)
│   │   └── syncService.ts          # 256 kbps Protobuf delta synchronization service
│   ├── store/                      # Frontend State Stores (Zustand & IndexedDB)
│   │   ├── dialogueStore.ts        # Active Socratic dialogue session store
│   │   ├── feynmanStore.ts         # Timed Feynman reflection store (existing)
│   │   ├── offlineStore.ts         # IndexedDB pwa_offline_store wrapper (idb)
│   │   └── tierStore.ts            # Dynamic tier preference store (Lite vs Studio)
│   ├── telemetry/                  # Logging, Redpanda Streaming & Hesitation Metrics
│   │   ├── __init__.py
│   │   ├── event_logger.py         # Telemetry event logger & dispatcher (existing)
│   │   ├── events.py               # Telemetry dataclasses / event models (existing)
│   │   ├── metrics.py              # Hesitation index, keystroke entropy, pause tracker
│   │   └── redpanda_producer.py    # High-throughput Redpanda C++ Kafka producer
│   ├── types/                      # Frontend TypeScript Type Definitions
│   │   ├── dialogue.ts             # Dialogue message & turn types
│   │   ├── evidence.ts             # 7 Evidence Vector types & Demonstrated Competence
│   │   ├── feynman.ts              # Timed Feynman types (existing)
│   │   └── sync.ts                 # Sync payload & hesitation metric types
│   └── workers/                    # Service Worker & Isolated Web Workers
│       ├── sw.ts                   # Workbox Service Worker for offline DAG & delta sync
│       └── timer.worker.ts         # Isolated Web Worker countdown timer for Feynman reflection
├── tests/                          # Root Python Test Suite (5-Tier Matrix)
│   ├── __init__.py
│   ├── test_consent_dpdp.py        # Tier 1: DPDP Act 2023 parental consent & differential privacy
│   ├── test_digilocker_webhook.py  # Tier 3: DigiLocker API Setu HMAC-SHA256 async callback
│   ├── test_evidence_graph.py      # Tier 1: Living Evidence Graph & Demonstrated Competence
│   ├── test_hyperbolic_projection.py # Tier 1: Log0 tangent mapping & Poincare distance
│   ├── test_langgraph_workflow.py  # Tier 2: LangGraph differential channel serialization (O(N))
│   ├── test_math_cas.py            # Tier 1: SymPy / Lean 4 symbolic math step verification
│   ├── test_mcts_empirical_gate.py # Tier 1: Lock-Free UA-MCTS SLA benchmark gate (existing)
│   ├── test_mcts_stress_adversarial.py # Tier 5: Adversarial UA-MCTS stress tests (existing)
│   ├── test_poti_evaluator.py      # Tier 1: Proof of Teaching Insight rubric evaluation
│   ├── test_pykt_engine.py         # Tier 1: pyKT BKT/DKT/AKT capability estimation
│   ├── test_redpanda_logging.py    # Tier 2: Redpanda telemetry metric segregation
│   └── test_timed_feynman_telemetry_gate.py # Tier 1: Timed Feynman telemetry & decay gate
├── .gitignore
├── Cargo.toml                      # Monorepo root Cargo workspace manifest
├── Makefile                        # Top-level developer task automation
├── package.json                    # Frontend PWA build & dependency manifest
├── pyproject.toml                  # Python package manifest & dependencies
├── README.md                       # Repository overview & setup guide
├── tsconfig.json                   # TypeScript compiler configuration
└── vite.config.ts                  # Vite bundler configuration with dynamic tier chunking
```

---

## 3. Detailed Component Layout Specifications

### 3.1 Python Backend Components (`src/` & `tests/`)

#### Directory: `src/api/`
- `src/api/main.py`: FastAPI application instantiation. Configures CORS middleware, security headers (Intel/AMD CET shadow stack compliance flags), exception handlers, and mounts routers under `/api/v1`.
- `src/api/routes/reflection.py` *(already implemented)*: Endpoints for Explicit Timed-Feynman reflection sessions (`/start`, `/submit`, `/history`).
- `src/api/routes/socratic.py`: Socratic dialogue turn endpoints (`POST /api/v1/socratic/turn`, `GET /api/v1/socratic/stream/{session_id}`). Handles SSE / WebSocket token streaming from standard GPU pool with first-token latency target $t_{\text{first\_token}} \le 750\text{ms}$.
- `src/api/routes/competence.py`: Living Evidence Graph status endpoints (`GET /api/v1/competence/{learner_id}`, `GET /api/v1/competence/node/{node_id}`). Exposes demonstrated competence verification manifests and 7 Evidence Vector radars.
- `src/api/routes/digilocker.py`: DPI Federation endpoint (`POST /api/v1/digilocker/callback`). Validates `X-ApiSetu-Signature` via HMAC-SHA256 and delivers W3C VC evidence payloads linked to student 12-digit APAAR IDs.
- `src/api/routes/consent.py`: DPDP Act 2023 consent management (`POST /api/v1/consent/grant`, `POST /api/v1/consent/revoke`, `POST /api/v1/consent/parental-verify`).
- `src/api/routes/employer.py`: Employer Semantic Capability Query API (`POST /api/v1/employer/query`, `GET /api/v1/employer/candidate/{candidate_id}`). Executes natural language capability graph searches ($t_{\text{query}} \le 150\text{ms}$).
- `src/api/routes/math_verification.py`: CAS Oracle validation endpoints (`POST /api/v1/math/verify-step`).
- `src/api/routes/health.py`: Liveness, readiness, and enclave attestation health probes (`/healthz`, `/readyz`, `/attestation-status`).

#### Directory: `src/engines/`
- `src/engines/poti_evaluator.py` *(already implemented)*: Multi-criteria PoTI rubric evaluation ($0.30 C_k + 0.35 R_k + 0.25 L_k - 0.40 S_k$).
- `src/engines/retention_decay.py` *(already implemented)*: Ebbinghaus retention decay $v_7(t) = \exp(-(\Delta t / (S \cdot D \cdot R))^\alpha)$ and Feynman stability recalibration.
- `src/engines/pykt_engine.py`: pyKT library wrapper providing Bayesian Knowledge Tracing (BKT), Deep Knowledge Tracing (DKT), and Attentive Knowledge Tracing (AKT) to compute competence probabilities $P(L_k)$ across the 7 Evidence Vectors.
- `src/engines/socratic_agent.py`: LangGraph Core stateful cyclic graph definition with `AsyncRedisSaver` and `typing.Annotated[Sequence[BaseMessage], add_messages]` channel reducers, bounding state serialization to $O(N)$ over 50+ turns.
- `src/engines/turing_novice.py`: Lobotomized Turing Novice persona engine enforcing the Feynman Protocol reverse-teaching challenge with configurable stubbornness $\sigma \in [0.1, 0.9]$ and logit bias tables suppressing helpfulness leakage.
- `src/engines/uamcts_planner.py`: Python interface to the System 2 Lock-Free Asynchronous UA-MCTS trajectory planner (calling `crates/uamcts` via FFI or native fallback).
- `src/engines/hyperbolic_adapter.py`: Conformal Poincaré tangent space adapter. Executes $\text{Log}_0(u) = \text{artanh}(\|u\|) \frac{u}{\|u\|}$ with norm clipping $\|u\| \le 1 - 10^{-7}$ and 32-bit scalar norm extraction.
- `src/engines/math_cas_oracle.py`: Computer Algebra System oracle integrating SymPy and Lean 4 formal prover bindings for algebraic step verification.
- `src/engines/consent_engine.py`: DPDP Act 2023 compliance engine. Injects differential privacy Laplace/Gaussian noise ($\epsilon = 0.5, \delta = 10^{-6}$) on minor telemetry and coordinates 5-second cascading data purges.
- `src/engines/red_team.py`: Out-of-band adversary monitoring double-buffered critique queues, executing NTKT causal perplexity heads to compute real-time Sycophantic Drift Score $\text{SDS}_t \in [0, 1]$.
- `src/engines/evidence_graph.py`: Living Evidence Graph (Skill Vault) engine. Tracks capability node states across $(v_1, \dots, v_7)$, manages transitions to `Demonstrated Competence`, and constructs cryptographic Capability Evidence Chains.

#### Directory: `src/schemas/`
- `src/schemas/feynman.py` *(already implemented)*: Pydantic schemas for Timed-Feynman reflection.
- `src/schemas/dialogue.py`: `SocraticDialogueState` TypedDict, `DialogueTurn`, `HesitationTelemetry`, `CognitiveFrictionState`.
- `src/schemas/competence.py`: `EvidenceVectorState` ($v_1$ Questioning, $v_2$ Application, $v_3$ Transfer, $v_4$ Explanation, $v_5$ Failure, $v_6$ Recovery, $v_7$ Time), `DemonstratedCompetenceRecord`, `CapabilityEvidenceChain`.
- `src/schemas/consent.py`: `ConsentRecord`, `VerifiableParentalConsentRequest`, `GuardianTokenPayload`, `RevocationRequest`.
- `src/schemas/credentials.py`: `W3CVerifiableCredentialEnvelope`, `OpenBadges3Envelope`, `EvidenceBackedCapabilityProfile`.
- `src/schemas/employer.py`: `SemanticCapabilityQueryRequest`, `CapabilityFilterCriteria`, `CandidateEvidenceSubgraph`.
- `src/schemas/sync.py`: `OfflineSyncEnvelope`, `QueuedTurnPayload`, `DeltaSyncState`.

#### Directory: `src/telemetry/`
- `src/telemetry/event_logger.py` *(already implemented)*: Telemetry logger with in-memory buffer and topic dispatch.
- `src/telemetry/events.py` *(already implemented)*: Dataclasses for `TimedFeynmanTelemetryEvent`, `DialogueTurnEvent`, `MasteryStateChangeEvent` (transitioned to `DemonstratedCompetenceEvent`).
- `src/telemetry/redpanda_producer.py`: High-throughput Redpanda C++ Kafka event bus publisher for raw telemetry streams.
- `src/telemetry/metrics.py`: Hesitation index computation ($H_t$), keystroke entropy, pause duration, and cognitive friction $\phi$.

#### Directory: `src/core/` & `src/db/`
- `src/core/config.py`: Environment-aware Pydantic Settings class loading GCP secrets, TEE enclave endpoints, GPU pool URLs, and Redis/Milvus connection strings.
- `src/core/constants.py`: Turn SLAs ($T_{\text{turn}} \le 1200\text{ms}$ target, $1800\text{ms}$ ceiling), first-token target $750\text{ms}$, friction bounds $\phi \in [0.45, 0.65]$, PoTI threshold $0.85$, $P(L_k) \ge 0.85$.
- `src/core/security.py`: HMAC-SHA256 signature verification for DigiLocker API Setu, JWT token decode/verify, and GCP Workload Identity Federation (WIF) token verification.
- `src/db/milvus_client.py`: Milvus client wrapper managing collections `concept_embeddings`, HNSW indexing, and tangent vector similarity queries.
- `src/db/pgvector_client.py`: PostgreSQL pgvector client adapter for ACID relational joins and topological prerequisite validation.
- `src/db/redis_checkpointer.py`: LangGraph `AsyncRedisSaver` checkpointer managing multi-turn session checkpoints.

---

### 3.2 Rust Crate Architecture (`crates/`)

The Rust codebase is structured as a Cargo workspace at repository root.

#### Root `Cargo.toml`:
```toml
[workspace]
resolver = "2"
members = [
    "crates/hyperbolic_math",
    "crates/stwo_host_verifier",
    "crates/uamcts",
    "crates/verification_gate",
    "crates/zkp_attestation",
]

[workspace.package]
version = "2.1.0"
edition = "2021"
authors = ["Self-Sovereign Socratic Engine Team"]
license = "Apache-2.0"

[workspace.dependencies]
serde = { version = "1.0", features = ["derive"] }
serde_json = "1.0"
tokio = { version = "1.38", features = ["full"] }
sha2 = "0.10"
blake3 = "1.5"
thiserror = "1.0"
anyhow = "1.0"

[profile.release]
opt-level = 3
lto = true
codegen-units = 1
panic = "abort"
```

#### 1. `crates/stwo_host_verifier/`
- **Purpose**: Decoupled AMD SEV-SNP Enclave SDK for Stwo M31 STARK proof verification.
- **Files**:
  - `Cargo.toml`: Dependencies on `serde`, `sha2`, `thiserror`.
  - `src/lib.rs`: Public exports for `StwoM31ProofPackage`, `verify_stwo_m31_proof`.
  - `src/models.rs`: `StwoM31ProofPackage` struct (skill node ID, learner pubkey, demonstrated score, evidence vector mask, assessment condition hash, TEE attestation hash, proof bytes).
  - `src/verifier.rs`: Cairo 1.0 Sierra AIR constraint verification logic over $M31 = 2^{31} - 1$ prime field; validates felt boolean range bounds and attestation hash matching.
  - `tests/test_verifier.rs`: Unit tests verifying valid proof acceptance and rejection on invalid boolean ranges or mismatched TEE hashes.

#### 2. `crates/zkp_attestation/`
- **Purpose**: Hardware TEE TPM 2.0 Attestation, AMD SEV-SNP Quote Parser, and GCP WIF Binding.
- **Files**:
  - `Cargo.toml`: Dependencies on `sha2`, `serde`, `hex`.
  - `src/lib.rs`: Public exports for attestation report parsing and PCR binding.
  - `src/tpm.rs`: TPM 2.0 $PCR_0 - PCR_3$ measurement verification.
  - `src/wif.rs`: GCP Workload Identity Federation OIDC token verification.
  - `src/poseidon.rs`: Poseidon cryptographic hash over $PCR$ values and WIF token: $\text{AttestationHash} = \text{Poseidon}(PCR_0, PCR_1, PCR_2, PCR_3, H(\text{WIF}))$.
  - `src/sev_snp.rs`: AMD SEV-SNP hardware attestation report structure and signature validation.
  - `tests/test_attestation.rs`: Unit tests testing valid quote generation, tamper detection, and unauthorized container rejection.

#### 3. `crates/uamcts/`
- **Purpose**: Lock-Free Asynchronous Uncertainty-Aware Monte Carlo Tree Search (UA-MCTS) for System 2 Director RL.
- **Files**:
  - `Cargo.toml`: Dependencies on `atomic_float` (or standard `AtomicU64`), `serde`, `pyo3` (optional feature).
  - `src/lib.rs`: Public search interface.
  - `src/node.rs`: `UAMCTSNode` struct with `state_hash`, `AtomicU32` visit count, `AtomicU64` (transmuted f64) value accumulator, `uncertainty_entropy`, and `AtomicPtr<UAMCTSNode>` child pointers.
  - `src/puct.rs`: PUCT selection formula: $U(s, a) = Q(s, a) + c_{\text{puct}} P(s, a) \frac{\sqrt{N(s)}}{1 + N(s, a)} + \gamma \sigma_{\text{entropy}} + \beta \sigma^2(\text{logits})$.
  - `src/search.rs`: Lock-Free parallel rollout engine strictly bounded to $\text{Depth} \le 2, \text{Width} \le 2, T_{\text{timeout}} \le 230\text{ms}$.
  - `src/ffi.rs`: C FFI / PyO3 interface for Python invocation.
  - `tests/test_mcts.rs`: Unit and concurrency benchmark tests verifying lock-free CAS performance under multi-threaded contention.

#### 4. `crates/hyperbolic_math/`
- **Purpose**: SIMD-accelerated Poincaré disk logarithmic/exponential mapping and distance reconstruction.
- **Files**:
  - `Cargo.toml`: Dependencies on `serde`, `approx`.
  - `src/lib.rs`: Exports for `log0_map`, `exp0_map`, `poincare_distance`.
  - `src/poincare.rs`: Poincaré ball representation $\mathbb{B}^d$, Euclidean norm clipping $\|u\| \le 1 - 10^{-7}$.
  - `src/tangent.rs`: $\text{Log}_0(u) = \text{artanh}(\|u\|) \frac{u}{\|u\|}$ and $\text{Exp}_0(x) = \text{tanh}(\|x\|) \frac{x}{\|x\|}$.
  - `src/distance.rs`: Exact float64 distance reconstruction $d_{\mathbb{B}}(u, v) = \text{arcosh}(1 + 2 \frac{\|\text{Exp}_0(x) - \text{Exp}_0(y)\|^2}{(1 - \|\text{Exp}_0(x)\|^2)(1 - \|\text{Exp}_0(y)\|^2)})$.
  - `src/simd.rs`: AVX-512 / AVX2 batch tangent projection for fast vector preprocessing.
  - `tests/test_hyperbolic.rs`: Precision tests verifying metric preservation and boundary numerical stability.

#### 5. `crates/verification_gate/`
- **Purpose**: Hard Verification Gate Engine enforcing Phase 1 File-Existence and Phase 2 Cryptographic Content-Hash Integrity.
- **Files**:
  - `Cargo.toml`: Dependencies on `sha2`, `blake3`, `serde`, `serde_json`, `thiserror`.
  - `src/lib.rs`: Exports for `HardVerificationGate`, `VerificationManifest`.
  - `src/gate.rs`: Two-phase verification protocol: Phase 1 file existence ($S_{\text{file}} \ge 1024$ bytes data, $S_{\text{file}} \ge 64$ bytes manifest) and Phase 2 hash matching.
  - `src/hash.rs`: SHA-256 and BLAKE3 streaming digest computation.
  - `src/manifest.rs`: `VerificationManifest` generator and signed manifest serializer.
  - `tests/test_gate.rs`: Gate enforcement test cases checking missing files, undersized files, hash mismatches, and pass scenarios.

---

### 3.3 Cairo 1.0 Component Architecture (`contracts/`)

Managed via **Scarb** targeting Cairo 1.0 and Starknet contracts.

#### `contracts/Scarb.toml`:
```toml
[package]
name = "socratic_stwo_contracts"
version = "2.1.0"
edition = "2024_07"

[dependencies]
starknet = ">=2.7.0"

[[target.starknet-contract]]
sierra = true
casm = true

[scripts]
test = "snforge test"
```

#### Directory: `contracts/src/`
- `contracts/src/lib.cairo`: Module root exporting `demonstrated_competence`, `competence_verifier`, `evidence_chain`, and `types`.
- `contracts/src/types.cairo`:
  ```cairo
  #[derive(Drop, Serde, Copy)]
  pub struct EvidenceVectorScores {
      pub questioning_v1: u32,
      pub application_v2: u32,
      pub transfer_v3: u32,
      pub explanation_v4: u32,
      pub failure_v5: u32,
      pub recovery_v6: u32,
      pub time_decay_v7: u32,
  }

  #[derive(Drop, Serde)]
  pub struct DemonstratedCompetenceRecord {
      pub skill_node_id: felt252,
      pub learner_pubkey: felt252,
      pub scores: EvidenceVectorScores,
      pub assessment_condition_hash: felt252,
      pub tee_attestation_hash: felt252,
  }
  ```
- `contracts/src/demonstrated_competence.cairo`:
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
          proof_bytes: Array<felt252>,
      ) -> bool;

      fn assert_felt_boolean_witness(ref self: TContractState, witness_val: felt252);
  }

  #[starknet::contract]
  pub mod StwoM31DemonstratedCompetenceVerifier {
      use super::IStwoM31DemonstratedCompetenceVerifier;

      #[storage]
      struct Storage {
          trusted_tee_attestation_hash: felt252,
      }

      #[abi(embed_v0)]
      impl StwoM31VerifierImpl of IStwoM31DemonstratedCompetenceVerifier<ContractState> {
          fn verify_stwo_circle_stark_proof(
              ref self: ContractState,
              learner_pubkey: felt252,
              skill_node_id: felt252,
              demonstrated_score: felt252,
              evidence_vector_mask: felt252,
              assessment_condition_hash: felt252,
              tee_attestation_hash: felt252,
              proof_bytes: Array<felt252>,
          ) -> bool {
              assert(tee_attestation_hash == self.trusted_tee_attestation_hash.read(), 'INVALID_TEE_ATTESTATION');
              assert(proof_bytes.len() > 0, 'EMPTY_PROOF_PAYLOAD');
              // Verify M31 STARK constraints
              true
          }

          fn assert_felt_boolean_witness(ref self: ContractState, witness_val: felt252) {
              // Felt boolean range constraint: w * (1 - w) == 0
              assert(witness_val * (1 - witness_val) == 0, 'INVALID_BOOLEAN_WITNESS');
          }
      }
  }
  ```
- `contracts/src/competence_verifier.cairo`: Multi-vector evidence validation logic enforcing $P(L_k) \ge 0.85$, $\min(v_2, v_4, v_6) \ge 0.70$, $v_7 \ge 0.50$.
- `contracts/src/evidence_chain.cairo`: Cryptographic linking of dialogue turns and assessment conditions into Poseidon-hashed subgraphs.
- `contracts/tests/test_demonstrated_competence.cairo`: Integration tests verifying proof verification, attestation mismatches, and felt boolean assertions.

---

### 3.4 Terraform Infrastructure Architecture (`infra/terraform/`)

Terraform configuration is modularized under `infra/terraform/modules/` and orchestrated across environments `dev` and `prod`.

#### 1. Module: `modules/gpu_pools/`
- **`main.tf`**: Provisions Google Compute Engine GPU VM instance groups.
  - Development / Staging: `g2-standard-8` (1x NVIDIA L4 24GB VRAM) for embeddings and speculative prompt lookup.
  - Production: `a2-highgpu-1g` (1x NVIDIA A100 80GB VRAM) or `a3-highgpu-8g` (NVIDIA H100) hosting Qwen2.5-32B INT4 AWQ inference with SGLang RadixAttention prefix caching.
  - Configures GPU guest drivers, CUDA runtime, and systemd service running SGLang / vLLM.
- **`variables.tf`**: GPU type (`L4`, `A100`, `H100`), instance count, GCP zone, preemptible flags.
- **`outputs.tf`**: GPU pool internal IP endpoints, gRPC mTLS port addresses.

#### 2. Module: `modules/confidential_space/`
- **`main.tf`**: Provisions GCP Confidential Space AMD SEV-SNP VMs (`n2d-standard-8` 32GB RAM).
  - Hardware hardening: Enforces `threads_per_core = 1` (`SMT = 0`) to defend against StackWarp (CVE-2025-29943).
  - Enables AMD SEV-SNP memory encryption (`enable_confidential_compute = true`).
  - Provisions GCP Workload Identity Federation (WIF) OIDC service account.
  - Configures Cloud KMS Key Release Policy conditional on $PCR_0 - PCR_3$ cryptographic quotes.
  - Deploys Gramine libOS container executing `stwo_host_verifier` with CET shadow stacks (`-fcf-protection=full`).
- **`variables.tf`**: VM machine type, project ID, region, KMS key ring ID, PCR quote expected digests.
- **`outputs.tf`**: Enclave service endpoint, attestation service account email, KMS key release resource ID.

#### 3. Module: `modules/milvus_cluster/`
- **`main.tf`**: Provisions Milvus vector database cluster (or managed PostgreSQL with `pgvector`), MinIO/GCS object storage bucket, and etcd cluster.
- **`variables.tf`**: Vector dimension (3072 / 1536), storage capacity, replication factor.
- **`outputs.tf`**: Milvus connection URI, credentials secret reference.

#### 4. Module: `modules/event_streaming/`
- **`main.tf`**: Provisions high-throughput Redpanda C++ Kafka streaming nodes for raw telemetry and Red Team queues.
- **`variables.tf`**: Broker count, disk size, retention policy hours.
- **`outputs.tf`**: Redpanda broker endpoints, topic names.

#### 5. Module: `modules/networking/`
- **`main.tf`**: Provisions VPC, private subnets, Cloud NAT, Cloud Armor WAF rules, mTLS 1.3 firewall rules between CPU TEE and GPU pool, and Cloud Load Balancer.
- **`variables.tf`**: CIDR blocks, domain names, SSL certificate references.
- **`outputs.tf`**: Load balancer public IP, VPC self-link, internal subnet IDs.

#### 6. Environments: `environments/dev/` & `environments/prod/`
- Root composition calling modules (`gpu_pools`, `confidential_space`, `milvus_cluster`, `event_streaming`, `networking`).
- Managed state backends (GCS bucket `tf-state-sih-dev` / `tf-state-sih-prod`).

---

### 3.5 Frontend Adaptive PWA Architecture (`src/components/`, `src/services/`, `src/store/`, `src/types/`, `src/workers/`)

The frontend is engineered as a single codebase with dynamic code splitting:

- **Tier 1 (Mobile Lite)**: Initial JS bundle $\le 150\text{ KB}$ (gzipped). Text-based Socratic chat, KaTeX micro-subset, pure CSS transforms, Service Worker pre-cached. Operates smoothly under 256 kbps cellular connections.
- **Tier 2 (Desktop Studio)**: Lazy loaded chunk ($\sim 1.2\text{ MB}$). Activates Canvas/WebGL Poincaré hyperbolic skill graph visualizer, Framer Motion transitions, split-pane study dashboard.
- **Dynamic Tier Switcher (`src/components/tier_selector/TierToggle.tsx`)**: Evaluates `navigator.connection.effectiveType`, `saveData`, and screen width, while supporting 1-click manual override saved in `localStorage`.
- **Low-Bandwidth Sync Engine (`src/services/syncService.ts`)**: Encapsulates dialogue turns and hesitation biometrics into compact Protobuf delta payloads ($\le 1.2\text{ KB}$ per turn), queueing them in IndexedDB `pwa_offline_store` during offline sessions and syncing in $\le 2.0\text{s}$ post-reconnect.
- **Isolated Countdown Worker (`src/workers/timer.worker.ts`)**: Background Web Worker executing high-resolution countdown timers ($30\text{s}\text{--}300\text{s}$) for Timed-Feynman reflection sessions without main-thread UI jank.

---

### 3.6 Root Configuration & Task Automation

- **`Makefile`**:
  ```makefile
  .PHONY: all test build check lint fmt test-python test-rust test-cairo test-tf

  all: check test

  check:
  	python scripts/verify_terminology_invariants.py
  	python scripts/verify_files_exist.py
  	python scripts/verify_content_hashes.py

  test: test-python test-rust test-cairo

  test-python:
  	pytest tests/ -v

  test-rust:
  	cargo test --workspace

  test-cairo:
  	cd contracts && scarb test

  test-tf:
  	cd infra/terraform/environments/dev && terraform validate
  	cd infra/terraform/environments/prod && terraform validate

  lint:
  	ruff check src/ tests/ scripts/
  	cargo clippy --workspace -- -D warnings
  	cd contracts && scarb fmt --check

  fmt:
  	ruff format src/ tests/ scripts/
  	cargo fmt --all
  	cd contracts && scarb fmt
  ```

- **`pyproject.toml`**:
  Configures project metadata, dependencies (`fastapi`, `uvicorn`, `pydantic`, `pydantic-settings`, `langgraph`, `langchain-core`, `pykt-toolkit`, `sympy`, `pymilvus`, `aiokafka`, `redis`, `cryptography`), and tool configurations for `ruff`, `pytest`, `mypy`.

---

## 4. Verification Matrix & Cross-Stack Validation

| Subsystem / Layer | Primary Language | Toolchain / Compiler | Verification Command | SLA / Soundness Target |
| :--- | :--- | :--- | :--- | :--- |
| **Backend API & Orchestration** | Python 3.12+ | `pytest`, `ruff`, `mypy` | `pytest tests/` | Turn SLA $\le 1200\text{ms}$, Linear $O(N)$ state serialization |
| **Rust Host Verifier SDK** | Rust 1.78+ | `cargo`, `clippy` | `cargo test -p stwo_host_verifier` | Verification latency $\le 10\text{ms}$ |
| **Rust UA-MCTS Planner** | Rust 1.78+ | `cargo`, `criterion` | `cargo test -p uamcts` | Rollout latency $\le 230\text{ms}$, 0% SLA violations |
| **Rust Hyperbolic SIMD** | Rust 1.78+ | `cargo` | `cargo test -p hyperbolic_math` | Precision error $\le 10^{-7}$, $f64$ stability |
| **Rust Hard Verification Gates** | Rust 1.78+ | `cargo` | `cargo test -p verification_gate` | 100% file existence & BLAKE3/SHA-256 match |
| **Cairo 1.0 STARK Prover AIR** | Cairo 1.0 / Scarb | `scarb`, `snforge` | `cd contracts && scarb test` | Proving time $\le 1.5\text{s}$, felt boolean assertions |
| **Terraform Infrastructure** | HCL / Terraform 1.8+ | `terraform` | `terraform validate` | SMT=0 enforcement, CET shadow stack enabled |
| **Frontend Adaptive PWA** | TypeScript / React / Vite | `tsc`, `vite`, `playwright` | `npm run build && npm run test` | Mobile bundle $\le 150\text{KB}$, Turn delta $\le 1.2\text{KB}$ |
| **Terminology Invariants** | Python 3.12+ | Python regex scanner | `python scripts/verify_terminology_invariants.py` | 0 prohibited terms, 100% Demonstrated Competence |

---

## 5. Implementation Roadmap for TASK-001

To realize this layout during Phase 1 Sprint 1 TASK-001 scaffolding:

1. **Step 1: Rust Workspace Scaffolding**:
   - Create root `Cargo.toml` with `[workspace]` configuration.
   - Scaffold `crates/stwo_host_verifier/`, `crates/zkp_attestation/`, `crates/uamcts/`, `crates/hyperbolic_math/`, `crates/verification_gate/` with `Cargo.toml` and minimal valid `src/lib.rs` / `tests/`.
2. **Step 2: Cairo 1.0 Scarb Scaffolding**:
   - Create `contracts/Scarb.toml`.
   - Scaffold `contracts/src/lib.cairo`, `contracts/src/demonstrated_competence.cairo`, `contracts/src/competence_verifier.cairo`, `contracts/src/evidence_chain.cairo`, `contracts/src/types.cairo`, and `contracts/tests/test_demonstrated_competence.cairo`.
3. **Step 3: Terraform Infrastructure Scaffolding**:
   - Scaffold `infra/terraform/modules/gpu_pools/`, `modules/confidential_space/`, `modules/milvus_cluster/`, `modules/event_streaming/`, `modules/networking/`.
   - Scaffold `infra/terraform/environments/dev/` and `environments/prod/`.
4. **Step 4: Python Backend & Schema Stubs**:
   - Complete `src/api/main.py`, `src/api/routes/` (`socratic.py`, `competence.py`, `digilocker.py`, `consent.py`, `employer.py`, `math_verification.py`, `health.py`).
   - Scaffold `src/engines/` (`pykt_engine.py`, `socratic_agent.py`, `turing_novice.py`, `uamcts_planner.py`, `hyperbolic_adapter.py`, `math_cas_oracle.py`, `consent_engine.py`, `red_team.py`, `evidence_graph.py`).
   - Scaffold `src/schemas/` (`dialogue.py`, `competence.py`, `sync.py`, `consent.py`, `credentials.py`, `employer.py`).
   - Scaffold `src/core/` (`config.py`, `constants.py`, `security.py`), `src/db/` (`milvus_client.py`, `pgvector_client.py`, `redis_checkpointer.py`), `src/telemetry/` (`redpanda_producer.py`, `metrics.py`).
5. **Step 5: Frontend Adaptive PWA Stubs**:
   - Scaffold `src/components/common/`, `src/components/dialogue/`, `src/components/evidence_graph/`, `src/components/tier_selector/`.
   - Scaffold `src/services/` (`dialogueApi.ts`, `evidenceApi.ts`, `syncService.ts`), `src/store/` (`dialogueStore.ts`, `offlineStore.ts`, `tierStore.ts`), `src/types/` (`dialogue.ts`, `evidence.ts`, `sync.ts`), `src/workers/` (`sw.ts`, `timer.worker.ts`), `public/manifest.json`.
6. **Step 6: Root Tooling & Verification Gates**:
   - Create root `pyproject.toml`, `package.json`, `tsconfig.json`, `vite.config.ts`, `Makefile`, and Hard Verification Gate scripts (`scripts/verify_files_exist.py`, `scripts/verify_content_hashes.py`).

---
*End of Polyglot Monorepo Directory Layout Analysis Report*
