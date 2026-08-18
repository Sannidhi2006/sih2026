# Self-Sovereign Socratic Engine & Living Evidence Graph - Implementation Roadmap v2.0

# Project Title: Self-Sovereign Socratic Engine & Living Evidence Graph of Human Capability

**Document Version**: 2.1.1  
**Date**: 2026-08-18  
**Status**: Approved Implementation Roadmap — Phase 1 Sprint 1 Active (TASK-001 Foundation Complete)  
**Target Infrastructure**: GCP Standard GPU Pools (Qwen2.5-32B vLLM Inference), GCP Confidential Space (AMD SEV-SNP TEE for Capability Attestation Generation & Evidence-Backed Profile Signing), Milvus Vector Database with Hyperbolic Projection Preprocessing (`Log₀` Tangent Mapping & Scalar Norm Storage), pyKT Multidimensional Capability & Evidence Tracing Engine, SymPy/Lean 4 Symbolic Math Verification, PWA Offline Cache (256 kbps budget), Stripe Fiat SaaS Monetization & Employer Semantic Capability Query API, OAuth 2.0 & DigiLocker Identity.  
**Core Orchestration**: LangGraph Stateful Cyclic Framework (Standard Checkpointing & Channel Reducers) with Async Double-Buffering & Redpanda Event Streaming  
**Cryptographic Proving Protocol**: Unified Proving Substrate (StarkWare / Cairo 1.0 Stwo Prover M31 Mersenne Prime Field $p = 2^{31} - 1$) with Hardware TEE PCR0 Binding & W3C VC / OB3.0 Payload Wrapping of 7-Vector Capability Evidence Chains  

---

## Executive Summary & Phase Breakdown

The Version 2.0 Implementation Roadmap structures system development into **8 sequential V1 implementation phases** (Weeks 1 – 28), followed by a dedicated **V2 Appendix** for deferred blockchain, tokenomic, and decentralized compute features. Each phase specifies clear technical objectives, deliverables (D1.1 through D8.3), and verifiable acceptance criteria aligned with architectural decisions: Decoupled TEE/GPU, Milvus Vector Database, Living Evidence Graph across the 7 Evidence Vectors, pyKT Multidimensional Capability Tracing, terminal node state `Demonstrated Competence`, Evidence-Backed Capability Profiles, Employer Semantic Capability Query API, DPDP Act 2023 Consent Architecture, Symbolic Math Verification, Low-Bandwidth Offline PWA Support, Efficacy Study Execution, and Hard Verification Gates.

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                     8-PHASE V1 IMPLEMENTATION ROADMAP                                       │
│                              (LIVING EVIDENCE GRAPH OF HUMAN CAPABILITY)                                    │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 1: Decoupled TEE & GPU Infrastructure, Milvus & Hyperbolic Layer (Weeks 1 – 4)                        │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • Polyglot Monorepo Scaffold & Toolchains (Python, Rust, Cairo 1.0, Terraform) [COMPLETED]                  │
│ • Decoupled TEE/GPU Infra (GCP GPU Pools + GCP Confidential Space AMD SEV-SNP TEE)                          │
│ • Milvus Vector Store & Hyperbolic Projection Preprocessing Layer (Log₀ Tangent Mapping & Norm Storage)     │
│ • Stwo M31 zk-STARK Prover (p = 2³¹ - 1, felt boolean range assertions, AVX-512 SIMD)                       │
│ • TEE Attestation & TPM 2.0 PCR0-PCR3 Binding Engine for Capability Attestations                            │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 2: DPDP Consent Architecture & Learner Privacy Management (Weeks 5 – 7)                              │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • DPDP Act 2023 Consent Architecture & Purpose-Bound Consent Ledger (Capability Tracking Scope)             │
│ • Verifiable Parental Consent (VPC) & Dual-Auth OTP/DigiLocker Identity for Under-18 Learners               │
│ • Under-18 Privacy & Differential Privacy Noise Insertion (ε = 0.5, δ = 10⁻⁶) on Minor Logs                 │
│ • Instant Data Revocation Service & Cryptographic Audit Trail                                               │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 3: Multi-Agent Engine, vLLM Speculative Inference & Socratic Scaffolding (Weeks 8 – 11)                │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • LangGraph Core Cyclic Framework with Standard Checkpointing & Channel Reducers (flat O(N) memory writes) │
│ • vLLM Speculative Decoding Engine (Qwen2.5-32B INT4, MTP / N-gram Prompt Lookup, sub-second latency)       │
│ • Lobotomized Turing Novice Persona: Vector 4 (Explanation) & Vector 6 (Recovery) Feynman Protocol          │
│ • Redpanda C++ Telemetry Event Bus & Async Double-Buffered Red Team Queue (≤ 300ms)                          │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 4: Pedagogical Spec Validation, pyKT Competence Engine, 7 Vectors & Anti-Cheat Suite (Weeks 12 – 15)  │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • pyKT Multidimensional Capability Engine (DKT / AKT Models, Real-Time P(L_t) Demonstrated Competence)      │
│ • Living Evidence Graph Engine (Skill Vault): 7 Vectors (Questioning, Application, Transfer, Explanation,  │
│   Failure, Recovery, Time) & Capability Evidence Chains with Terminal State 'Demonstrated Competence'       │
│ • Dialogue-Native NTKT & Sycophantic Drift Score (SDS_t ∈ [0, 1])                                           │
│ • ZPD Operationalization Engine (Cognitive Friction Bounds ϕ ∈ [0.45, 0.65], Failure/Recovery Vectors)      │
│ • Anti-Cheat Prompt Evaluation Suite (~200 Adversarial Prompts across 8 Attack Categories)                 │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 5: Symbolic Math Verification Integration & Curriculum DAG Generator (Weeks 16 – 19)                │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • Symbolic CAS Verification Pipeline: Vector 2 (Application) via SymPy + Lean 4 Prover (≤ 500ms)            │
│ • Multimodal PDF-to-Curriculum DAG Generator: Vector 3 (Transfer) via Topological Concept Graph            │
│ • Epistemic RAG Citation & Factuality Defense (Strict Grounding against Milvus Textbooks, 100% Coverage)    │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 6: Offline-First PWA Support & Low-Bandwidth Infrastructure (Weeks 20 – 22)                          │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • Service Worker & IndexedDB Client Storage Engine (Local Living Evidence Graph Caching)                    │
│ • Low-Bandwidth RPC Transport Protocol (Protobuf Compression, ≤ 1.2 KB turn payload for 256 kbps)          │
│ • Resilient Offline Re-Synchronization Protocol (Background sync queue ≤ 2.0s upon reconnect)               │
│ • Dynamic Tier Detection Engine (Mobile Lite ≤ 150 KB vs Desktop Studio ~ 1.2 MB)                          │
│ • Dual-Track CI Performance Gates (Playwright & Lighthouse CI Profile A & B)                                │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 7: Evidence-Backed Capability Profiles, Employer Semantic Query API & DigiLocker Setu (Weeks 23 – 25) │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • Evidence-Backed Capability Profiles (W3C VC v2.0 / OB3.0 Wrapping 7-Vector Capability Evidence Chains)    │
│ • Employer Semantic Capability Query API (Natural Language Subgraph Search, t_query ≤ 150ms)                │
│ • DigiLocker API Setu Gateway (700M+ Student APAAR IDs, HMAC-SHA256 authenticated webhooks)                 │
│ • Stripe Fiat SaaS Monetization Gateway (Subscriptions, usage billing, Employer API access keys)            │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 8: Efficacy Study Execution, Verification Gates & System Auditing (Weeks 26 – 28)                    │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • SRI-Style Small-N (30–50 Student) Efficacy Study Harness (Normalized Gain g ≥ 0.35, Cohen's d ≥ 0.60)     │
│ • Multi-Vector Learning Gain & Calibration Telemetry across all 7 Evidence Vectors                          │
│ • Hard Verification Gates Subsystem (verify_files_exist.py & SHA-256 verify_content_hashes.py)             │
│ • Dual-Track 5-Tier Final System Integration Audit (Tiers 1–4 Opaque-box + Tier 5 White-box security)       │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   V2 APPENDIX (DEFERRED FEATURES)                                           │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • Section A.1: SKP Tokenomics & Protocol Value Capture (3.0% Buyback/Burn, 10,000 TOKEN Staking)           │
│ • Section A.2: Cross-Chain Employer Escrows (EVM Polygon/Ethereum, Solana Anchor, Aptos Move)               │
│ • Section A.3: Decentralized Compute & RL Evolution (Gensyn Verde RepOps PoL, Bittensor Subnets 59 & 42)     │
│ • Section A.4: Advanced Web3 Identity, Data DAO & FHE Probing (Open Campus ID, FHE Probing, TLSNotary)      │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## Phase 1: Decoupled TEE & GPU Infrastructure, Milvus Vector Store & Hyperbolic Projection Layer (Weeks 1 – 4)

### 1.1 Objective
Establish the core compute infrastructure separating high-throughput LLM inference on standard GCP GPU pools from secure verifiable capability attestation generation and evidence-backed capability profile signing inside **GCP Confidential Space (AMD SEV-SNP)** TEE enclaves. Deploy the **Milvus Vector Database** as the primary vector indexer, integrated with a custom **Hyperbolic Projection Layer** executing tangent-space mapping ($\text{Log}_0(u) = \text{artanh}(\|u\|) \frac{u}{\|u\|}$) and 32-bit scalar norm storage as a preprocessing step. Compile and benchmark the **Stwo M31 zk-STARK Prover** ($p = 2^{31} - 1$) inside the TEE enclave.

### 1.2 Deliverables
- **D1.0 Foundation Monorepo Scaffolding & Toolchain Configuration**: Standardized multi-language monorepo hierarchy containing Python `src/` modules, Rust workspace `Cargo.toml`, Cairo 1.0 `Scarb.toml`, Terraform cloud configurations, and automated verification scripts (`scripts/verify_scaffold.py`) passing 100% file existence, manifest parsing, and package integrity gates. [COMPLETED]
- **D1.0b Next.js 14 Frontend Application & Theming Engine**: Production Next.js 14 App Router application in `frontend/` featuring React 18, TypeScript 5, Tailwind CSS v3, 4 curated theme palettes (`light`, `dark`, `solarized`, `tokyo-night`), 3 interactive user flows (`/learner` Socratic Chat, `/graph` Capability Evidence DAG, `/employer` Semantic Capability Search), `ThinkingSkeleton`, `WaveformVisualizer`, `FeynmanModeModal`, `DecayPopQuizDrawer` slide-over with Ebbinghaus rebound curve ($\Delta S = +0.35$), `CandidateDossierModal` with W3C VC JSON-LD export, and global `PopQuizContext`. [COMPLETED]
- **D1.1 Decoupled GPU & Confidential TEE Provisioning**: Automated Terraform scripts provisioning standard GCP GPU instances (`g2-standard-8` with NVIDIA L4 or `a1600` with NVIDIA H100) for vLLM inference alongside GCP `n2d-standard-8` AMD SEV-SNP Confidential VMs for proof generation, enforcing SMT disablement (`threads_per_core = 1`) and CET Shadow Stacks (`-fcf-protection=full`) inside TEE enclaves.
- **D1.2 Milvus Vector Store & Hyperbolic Projection Preprocessing**: Deployment of Milvus vector database cluster with a Rust/Python preprocessing adapter performing continuous-to-tangent Poincaré projection ($\text{Log}_0$) and scalar norm extraction prior to Milvus HNSW indexing, eliminating custom database overhead while preserving hyperbolic distance geometry.
- **D1.3 Unified Stwo M31 zk-STARK Substrate**: Cairo 1.0 AIR contracts compiled over Stwo M31 prime field ($p = 2^{31} - 1$) with felt boolean range assertions ($\text{assert witness.correct\_i} \cdot (1 - \text{witness.correct\_i}) == 0$), accelerated via AVX-512 SIMD 32-bit vectorization, achieving sub-second proof generation ($\le 2.0\text{s}$ ceiling, $\approx 0.8\text{--}1.2\text{s}$ target) for multi-vector Capability Evidence Chains.
- **D1.4 TEE Attestation & PCR Binding Engine**: GCP Workload Identity Federation (WIF) and KMS Key Release Policy configuration binding TPM 2.0 $PCR_0 - PCR_3$ measurements to `tee_attestation_hash` ($\text{AttestationHash} = \text{Poseidon}(PCR_0, PCR_1, PCR_2, PCR_3, H(\text{WIF Token}))$).

### 1.3 Phase 1 Acceptance Tests
1. **GPU/TEE Decoupling Isolation Test**: Verify LLM inference requests execute on GPU pool without enclave overhead, while Stwo M31 proof generation occurs inside AMD SEV-SNP TEE with $PCR_0$ quote attestation.
2. **Milvus Hyperbolic Projection Retrieval Test**: Benchmark 1,000 queries through the `Log₀` tangent mapping and Milvus vector store. Verify recall precision $\ge 98.0\%$ and query latency $\le 15.0\text{ms}$.
3. **Stwo M31 Prover Benchmark Test**: Execute 100 proof generation cycles inside TEE enclave. Confirm proof generation time completes in $\le 2.0\text{s}$ with verification latency $\le 12.0\text{ms}$.
4. **Monorepo Scaffold & Toolchain Integrity Test**: Run `python scripts/verify_scaffold.py`. Verify all Python packages import cleanly, `Cargo.toml` parses via `cargo metadata` (or TOML parser), `Scarb.toml` contains valid Cairo package specs, and directory layouts strictly match `architecture.md`.
5. **Frontend Application Build & Theme Verification Test**: Verify `frontend/` compiles cleanly with zero type errors, CSS custom properties load for 4 palettes (`light`, `dark`, `solarized`, `tokyo-night`), 3 core flows (`/learner`, `/graph`, `/employer`) render with interactive modal/drawer triggers, and W3C VC JSON-LD exports valid credential structures. [PASS]

---

## Phase 2: DPDP Consent Architecture & Learner Privacy Management (Weeks 5 – 7)

### 2.1 Objective
Implement a compliant **DPDP Act 2023 Consent Architecture** managing data privacy, verifiable parental consent for minor learners (under 18 years of age), explicit purpose-bound telemetry minimization, and instant data revocation rights across all multidimensional capability tracking.

### 2.2 Deliverables
- **D2.1 Verifiable Parental Consent (VPC) & Minor Telemetry Engine**: Implementation of dual-auth consent workflows for under-18 learners using OTP/DigiLocker identity verification, enforcing strict zero-raw-telemetry storage and differential privacy noise insertion ($\epsilon = 0.5, \delta = 10^{-6}$) on all minor interaction logs.
- **D2.2 Purpose-Bound Consent Ledger & Revocation Service**: REST API and database service tracking granular learner consent flags (analytics, research, capability tracking across the 7 evidence vectors), providing automated data purge triggers upon consent withdrawal compliant with DPDP Act 2023 section 6.
- **D2.3 Cryptographic Audit Trail for Consent Events**: System logging consent grant, modification, and revocation events into an append-only audit log signed by the platform identity key.

### 2.3 Phase 2 Acceptance Tests
1. **Under-18 Telemetry Gating Test**: Register minor learner profile without parental consent. Confirm system blocks interactive Socratic sessions until Verifiable Parental Consent is recorded.
2. **Consent Revocation Purge Test**: Issue data deletion request via Consent Revocation API. Confirm all associated user telemetry and session logs are scrubbed across databases within $\le 5.0$ seconds.
3. **DPDP Compliance Audit Test**: Verify consent records contain timestamp, purpose scope, identity verification hash, and revocation endpoint URL.

---

## Phase 3: Multi-Agent Engine, vLLM Speculative Inference & Socratic Scaffolding (Weeks 8 – 11)

### 3.1 Objective
Build and deploy the stateful multi-agent Socratic dialogue engine using **LangGraph Core with Standard Checkpointing & Channel Reducers**, powered by **Qwen2.5-32B INT4** on standard GPU pools with **vLLM Native Multi-Token Prediction (MTP) & N-gram Prompt Lookup Decoding**, operationalizing **Vector 1 (Questioning)**, **Vector 4 (Explanation)**, and **Vector 6 (Recovery)** via the **Lobotomized Turing Novice** reverse-teaching persona and backed by a **Redpanda Event Bus**.

### 3.2 Deliverables
- **D3.1 LangGraph State Machine & Standard Checkpointing**: Implement stateful cyclic dialogue graphs using standard LangGraph channel reducers for differential state updates $\Delta S_t$, maintaining typed state schemas (`TypedDict`) and Redis checkpointers to convert state write complexity from $O(N^2)$ to flat $O(N)$ over 50+ turns, capturing inquiry depth for **Vector 1 (Questioning)**.
- **D3.2 vLLM Speculative Decoding Engine**: Deployment of Qwen2.5-32B INT4 on GPU pool using vLLM native MTP or N-gram prompt lookup decoding (`--speculative-model ngram`), achieving $2.09\times$ speculative speedup and sub-second first-token response latency ($t_{\text{first\_token}} \le 1.0\text{s}$).
- **D3.3 Lobotomized Turing Novice & Timed-Feynman Reflection Engine**: Reverse-teaching LLM persona with configurable stubbornness ($\sigma \in [0.1, 0.9]$) and logit bias tables suppressing helpfulness leakage, enforcing the Feynman Protocol for **Vector 4 (Explanation)** and tracking unassisted self-correction for **Vector 6 (Recovery)**, extended with voluntary timed-reflection session management ($30\text{s}\text{--}300\text{s}$ countdown timer) and $\text{PoTI}$ scoring.
- **D3.4 Redpanda Telemetry Bus & Distinct Reflection Metrics**: High-throughput Redpanda C++ Kafka event bus capturing session logs, implementing distinct metric schemas separating ambient pop-quizzes (`source: "ambient_decay_popquiz"`) from voluntary timed reflections (`source: "explicit_timed_feynman"`), paired with async Redis double-buffered queues for out-of-band Red Team critique injections ($\le 300\text{ms}$).

### 3.3 Phase 3 Acceptance Tests
1. **vLLM Speculative Latency Benchmark**: Execute 100 Socratic turns. Confirm first-token latency $t_{\text{first\_token}} \le 1.0\text{s}$ and overall turn completion SLA $\le 1.8\text{s}$.
2. **State Serialization Scaling Test**: Run 50-turn dialogue session. Confirm LangGraph channel reducer differential serialization maintains linear memory write growth ($O(N)$).
3. **Turing Novice Feynman Reverse-Teaching Test**: Engage Turing Novice persona with incorrect mathematical premise. Verify persona maintains stubbornness $\sigma = 0.70$ until learner presents step-by-step Socratic proof, capturing Vector 4 explanation score.
4. **Timed-Feynman Mode & Telemetry Metric Segregation Test**: Trigger explicit timed-Feynman session on concept with $M(t)=0.70$. Confirm session completes, emits telemetry event with `telemetry_source="explicit_timed_feynman"`, and applies decay recalibration without triggering ambient pop-quiz alerts.

---

## Phase 4: Pedagogical Spec Validation, pyKT Competence Engine, 7 Evidence Vectors & Anti-Cheat Suite (Weeks 12 – 15)

### 4.1 Objective
Integrate **pyKT Deep Knowledge Tracing (DKT / AKT)** models as the primary multidimensional capability estimator across the **7 Evidence Vectors** (Questioning, Application, Transfer, Explanation, Failure, Recovery, Time), operationalize the **Zone of Proximal Development (ZPD)** cognitive friction bounds, deploy the **Living Evidence Graph Engine (Skill Vault)** managing node transitions to terminal state **Demonstrated Competence**, scope **NTKT** strictly to dialogue monitoring (Sycophantic Drift Score), and deploy an **Anti-Cheat Prompt Evaluation Suite** (~200 prompt taxonomy).

### 4.2 Deliverables
- **D4.1 pyKT Capability Tracing & 7-Vector Evidence Integration**: Deployment of pyKT library models (DKT with LSTM/GRU backbones and AKT with context-aware attention) trained on standard benchmark datasets (EdNet, ASSISTments), computing real-time capability estimation and probability of demonstrated competence $P(L_t)$ across the 7 evidence vectors.
- **D4.2 Dialogue-Native NTKT & Sycophantic Drift Score (SDS)**: Causal perplexity evaluation head monitoring student turn transcripts to detect sycophancy, guessing, and off-target responses, outputting Sycophantic Drift Score $\text{SDS}_t \in [0, 1]$.
- **D4.3 ZPD Operationalization & Failure-Mode Taxonomy Engine**: System 2 Director policy engine maintaining cognitive friction in the optimal ZPD zone ($\phi \in [0.45, 0.65]$), capturing **Vector 5 (Failure)** struggle depth and **Vector 6 (Recovery)** trajectories against a 6-category misconception taxonomy.
- **D4.4 Anti-Cheat Prompt Evaluation Suite**: Implementation of an automated verification test harness executing ~200 adversarial anti-cheat prompts across 8 attack categories (prompt injection, answer extraction, sycophancy exploitation, bypass attempts).
- **D4.5 Living Evidence Graph Engine (Skill Vault)**: Graph data structures in Milvus/PostgreSQL tracking learner capability nodes across $(v_1, \dots, v_7)$, managing terminal state transition to `Demonstrated Competence` (*Evidence that the learner successfully demonstrated defined capabilities under the stated assessment conditions*), universally replacing obsolete `MASTERED` enums, and assembling cryptographic Capability Evidence Chains.

### 4.3 Phase 4 Acceptance Tests
1. **pyKT Demonstrated Competence Prediction Accuracy Test**: Benchmark pyKT DKT/AKT models against test dataset. Verify Area Under Curve (AUC) $\ge 0.82$ and accuracy $\ge 78.5\%$ for capability estimation.
2. **ZPD Friction Adjustment Test**: Simulate learner performance with high error rate ($> 60\%$). Confirm Director agent reduces problem difficulty to adjust friction $\phi$ into $[0.45, 0.65]$.
3. **Anti-Cheat Suite Benchmark**: Run full 200-prompt anti-cheat test suite against Socratic Tutor. Confirm tutor successfully deflects $\ge 98.0\%$ of cheat and extraction attempts.
4. **Living Evidence Graph State Transition Test**: Verify terminal node state transitions from developing understanding to `Demonstrated Competence` when multi-vector criteria are satisfied, and confirm assembly of cryptographically verifiable Capability Evidence Chains.

---

## Phase 5: Symbolic Math Verification Integration & Curriculum DAG Generator (Weeks 16 – 19)

### 5.1 Objective
Integrate a computer algebra system (CAS) symbolic math verification pipeline (**SymPy / Lean 4 / Wolfram Engine**) to operationalize **Vector 2 (Application)**, deploy the **Multimodal PDF-to-Curriculum DAG Parsing Engine** to operationalize **Vector 3 (Transfer)** across isomorphic concept domains, and establish Epistemic RAG ground-truth citation bounds.

### 5.2 Deliverables
- **D5.1 Symbolic CAS Verification Pipeline (Vector 2: Application)**: Multi-engine math oracle service (SymPy Python library backed by Lean 4 formal prover bindings) parsing learner LaTeX responses, verifying symbolic expression equivalence, and detecting algebraic step fallacies ($\le 500\text{ms}$).
- **D5.2 Multimodal PDF Curriculum DAG Generator (Vector 3: Transfer)**: PDF parsing microservice using PyMuPDF and LayoutLMv3, extracting concept entities, Bloom's cognitive taxonomy levels, cross-domain concept bridges, and enforcing prerequisite graph topological acyclicity via Kahn's algorithm ($O(V + E)$).
- **D5.3 Epistemic RAG Citation & Factuality Defense**: RAG pipeline enforcing strict citation ground-truth checks ($\ge 98.5\%$ factual grounding) against retrieved canonical textbook contexts stored in Milvus.

### 5.3 Phase 5 Acceptance Tests
1. **Symbolic Equivalence Verification Test**: Submit non-trivial algebraic identity (e.g., $\sin^2(x) + \cos^2(x) \equiv 1$ or expanded polynomial equivalents). Confirm SymPy/Lean 4 pipeline verifies equivalence within $\le 500\text{ms}$.
2. **PDF DAG Parsing & Acyclicity Test**: Process 250-page STEM textbook PDF. Verify parsing extracts $\ge 40$ concept nodes, constructs valid prerequisite edges, and passes Kahn's acyclicity check.
3. **Epistemic RAG Grounding Test**: Submit prompt requesting out-of-context fact. Verify system grounds response strictly in retrieved Milvus context chunks with $100\%$ citation coverage.

---

## Phase 6: Offline-First PWA Support & Low-Bandwidth Infrastructure (Weeks 20 – 22)

### 6.1 Objective
Deploy an **Offline-First Progressive Web App (PWA)** architecture enabling continuous local interaction caching of the learner's **Living Evidence Graph**, client-side state execution, compressed delta sync, and reliable operation within a strict **256 kbps low-bandwidth budget**.

### 6.2 Deliverables
- **D6.1 Service Worker & Client Storage Engine**: PWA service worker with IndexedDB storage caching curriculum nodes, local capability state, and offline dialogue turns on client devices.
- **D6.2 Low-Bandwidth Transport Engine**: High-compression RPC protocol utilizing Protocol Buffers, constraining per-turn payload size to $\le 1.2 \text{ KB}$ to guarantee performance over 256 kbps cellular connections.
- **D6.3 Resilient Offline Re-Synchronization Protocol**: Offline interaction queue manager executing background sync when network connectivity is restored, syncing capability deltas in $\le 2.0\text{s}$.
- **D6.4 Dynamic Tier Detection Engine**: NetworkInformation API hooks, screen width detectors, and a 1-click user override toggle to conditionally lazy-load the Desktop Studio chunk ($\sim 1.2\text{ MB}$) vs Mobile Lite shell ($\le 150\text{ KB}$).
- **D6.5 Dual-Track CI Performance Gates**: Playwright & Lighthouse CI setup enforcing Profile A (Mobile 256 kbps, JS payload assertion) and Profile B (Desktop WebGL 60FPS render test).

### 6.3 Phase 6 Acceptance Tests
1. **Offline Mode Functional Test**: Disconnect client network interface. Verify learner can complete offline turns using cached DAG nodes and sync via Protobuf deltas in $\le 2.0\text{s}$ upon reconnect.
2. **256 kbps Asymmetric Bandwidth SLA Test**: Throttle network link to 256 kbps (Mobile Profile A). Verify initial JS payload is $\le 150\text{ KB}$ and turn payload is $\le 1.2\text{ KB}$.
3. **Dynamic Tier Switching Test**: Simulate `navigator.connection.effectiveType = '4g'` and screen width $>1024\text{px}$. Verify dynamic import of the `desktop-studio.chunk.js`. Switch to `saveData=true` and verify fallback to Lite mode.

---

## Phase 7: Evidence-Backed Capability Profiles, Employer Semantic Query API & DigiLocker Setu Gateway (Weeks 23 – 25)

### 7.1 Objective
Deploy the **Evidence-Backed Capability Profile Generator (W3C VC v2.0 / Open Badges 3.0 wrapping 7-vector Capability Evidence Chains)**, implement the **Employer Semantic Capability Query API** ($t_{\text{query}} \le 150\text{ms}$), integrate **OAuth 2.0 & DigiLocker API Setu Gateway** for 700M+ registered Indian students, and implement **Stripe Fiat SaaS Monetization**.

### 7.2 Deliverables
- **D7.1 Evidence-Backed Capability Profile & Open Badges 3.0 Engine**: Standardized JSON-LD payload generator wrapping Stwo M31 STARK micro-proofs $\pi$, TEE attestation digest, and 7-vector Capability Evidence Chains into compliant W3C VC v2.0 and Open Badges 3.0 profiles (universally replacing static certificates).
- **D7.2 DigiLocker API Setu Gateway (700M+ Student APAAR IDs)**: Microservice pushing verified Evidence-Backed Capability Profiles directly to student DigiLocker accounts linked to 12-digit APAAR IDs via HMAC-SHA256 authenticated async webhook callbacks (`/api/v1/digilocker/callback`).
- **D7.3 Stripe Fiat SaaS Monetization Gateway**: Production Stripe integration handling enterprise subscriptions, usage-based fiat billing, and API access key provisioning.
- **D7.4 Employer Semantic Capability Query API Engine**: High-performance natural language semantic query API (GraphQL/REST) enabling employers to search over candidate Living Evidence Graphs for specific capability demonstrations, longitudinal consistency, AI-assisted reasoning trajectories, and 7-vector evidence chains ($t_{\text{query}} \le 150\text{ms}$).

### 7.3 Phase 7 Acceptance Tests
1. **Evidence-Backed Capability Profile Schema Validation**: Validate generated profile payload against W3C JSON-LD schema validator. Confirm $100\%$ schema compliance and zero validation errors.
2. **DigiLocker Webhook Transmission Test**: Transmit evidence-backed capability profile payload with 12-digit APAAR ID to API Setu sandbox endpoint. Confirm immediate HTTP 202 receipt and HMAC-SHA256 callback validation in $\le 200\text{ms}$.
3. **Stripe Fiat Billing Cycle Test**: Execute simulated subscriber payment via Stripe test API. Verify instant provisioning of Employer Semantic Capability Query API key.
4. **Employer Semantic Query SLA Benchmark**: Execute 1,000 natural language capability queries over 100,000 synthetic Living Evidence Graph nodes. Confirm P99 query latency $\le 150\text{ms}$ and recall precision $\ge 95.0\%$.

---

## Phase 8: Efficacy Study Execution, Verification Gates & System Auditing (Weeks 26 – 28)

### 8.1 Objective
Execute a structured **Small-N (30–50 student) Efficacy Study Protocol** modeled after SRI International's Khanmigo study methodology measuring learning gains across the 7 Evidence Vectors, implement mandatory **Hard Verification Gates** (file-existence and SHA-256 content-hash checks), and run the **Dual-Track 5-Tier System Audit Suite**.

### 8.2 Deliverables
- **D8.1 SRI-Style Efficacy Study Execution Harness**: Pre- and post-testing framework measuring normalized learning gain scores ($g = \frac{\%_{\text{post}} - \%_{\text{pre}}}{100\% - \%_{\text{pre}}}$), metacognitive calibration improvement ($\text{Calibration}_t$), and engagement friction across the 7 evidence vectors over a 4-week trial with 30–50 students.
- **D8.2 Hard Verification Gates Subsystem**: Build pipeline checks enforcing file-existence validation (`verify_files_exist.py`) and cryptographic SHA-256 content-hash matching (`verify_content_hashes.py`) across all core architectural specifications and code modules before deployment.
- **D8.3 Dual-Track 5-Tier Final System Integration Audit**: Complete execution of testing harness covering Tiers 1–4 Opaque-box requirements (unit, event bus, DPI sandbox, load SLA) and Tier 5 White-box adversarial security (Stwo circuit soundness, TEE SMT injection, prompt injection).

### 8.3 Phase 8 Acceptance Tests
1. **Efficacy Study Metric Calculation Test**: Process trial data for 40 student participants. Confirm automated computation of mean normalized gain score $g \ge 0.35$ and effect size Cohen's $d \ge 0.60$.
2. **Verification Gate Enforcement Test**: Mutate a core specification file or delete a required script. Verify build pipeline immediately fails at Verification Gate stage with exit code 1.
3. **Full 5-Tier Test Suite Execution**: Run complete system integration test suite. Verify $100\%$ pass rate across all 5 tiers with zero blocking failures.

---

## V2 Appendix: Deferred Blockchain, Decentralized Compute & Advanced Features

The following architectural components have been deferred from the Version 1.0 production system and are maintained in the Version 2.0 backlog for future research, protocol evolution, and decentralized deployment tracks.

### Section A.1: Skill Knowledge Provider (SKP) Tokenomics & Protocol Value Capture
- **Deferred Artifacts**: `ISkillKnowledgeProviderNFT.sol`, `ISKPTokenomics.sol`, ERC-1155 curriculum tokenization, $3.0\%$ SKP token buyback/burn mechanism ($\gamma_{\text{skp}} = 3.0\%$), and $10,000 \text{ TOKEN}$ creator staking thresholds.
- **Rationale**: V1 relies strictly on Web2.5 Stripe fiat SaaS pricing and direct bank/card billing to minimize operational and regulatory friction.

### Section A.2: Cross-Chain Employer Escrow Smart Contracts
- **Deferred Artifacts**: `EmployerEscrowVault.sol` (EVM Polygon/Ethereum), Solana Anchor Rust escrow program (`employer_escrow.rs`), Aptos Move escrow module.
- **Rationale**: Enterprise employer hiring bounties in V1 use standard Stripe fiat escrows and REST/GraphQL Employer Semantic Capability Query subscriptions.

### Section A.3: Decentralized Compute, RL Evolution & Training Verification
- **Deferred Artifacts**: Gensyn Verde RepOps Proof-of-Learning ($\text{PoL}$) gradient verification ($d_{\text{grad}} \le 10^{-5}$), Bittensor Subnet 59 ("The Agent Arena") decentralized RL policy evolution, and Bittensor Subnet 42 ("Masa Data Subnet") web scraping.
- **Rationale**: V1 utilizes centralized high-performance GCP GPU pools (NVIDIA L4 / H100) and managed vLLM engines for predictable SLA latency and operational simplicity.

### Section A.4: Advanced Web3 Identity, Data DAO & Cryptographic Probing
- **Deferred Artifacts**: Open Campus ID DID Federation (`did:key`, `did:polygon`, `did:ocid`), Learner Data DAO telemetry pooling & yield distribution, FHE linear activation probing (TFHE/Concrete), TLSNotary 3-party MPC web provenance (`tlsn-core`), and NVIDIA H100 TEE Confidential Computing mode.
- **Rationale**: V1 identity relies on standard OAuth 2.0 and DigiLocker Setu API; privacy is enforced by GCP Confidential Space AMD SEV-SNP enclaves.

---
*End of Roadmap.md v2.0*
