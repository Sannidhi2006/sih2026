# Self-Sovereign Socratic Engine & Living Evidence Graph - ToDo & Task Registry v2.0

# Project Title: Self-Sovereign Socratic Engine & Living Evidence Graph of Human Capability

**Document Version**: 2.1.2  
**Current Baseline**: Version 2.1 Living Evidence Graph Baseline — Phase 1 Sprint 1 Active  
**Date**: 2026-08-18  
**Status**: Phase 1 Sprint 1 Implementation In Progress (`TASK-001`, `TASK-002`, `TASK-002b` Complete & Verified)  

---

## 1. Active Task Matrix & Phase Breakdown

| Phase | Milestone Name | Timeline | Total Tasks | Completed | In Progress | Pending | Status |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Phase 1** | Decoupled TEE/GPU Infra, Milvus + Hyperbolic Layer, Stwo M31 | Weeks 1–4 | 7 | 3 | 0 | 4 | 🔄 In Progress (Sprint 1 Active) |
| **Phase 2** | DPDP Consent Architecture & Learner Privacy Management | Weeks 5–7 | 3 | 0 | 0 | 3 | ⏳ Backlog |
| **Phase 3** | Multi-Agent LangGraph Engine, vLLM Speculative & Turing Novice | Weeks 8–11 | 4 | 0 | 0 | 4 | ⏳ Backlog |
| **Phase 4** | pyKT Competence Engine, 7 Evidence Vectors, Living Evidence Graph & Anti-Cheat | Weeks 12–15 | 5 | 0 | 0 | 5 | ⏳ Backlog |
| **Phase 5** | Symbolic Math Verification Engine & PDF Curriculum DAG | Weeks 16–19 | 3 | 0 | 0 | 3 | ⏳ Backlog |
| **Phase 6** | Single Adaptive PWA Dual-Tier & 256 kbps Low-Bandwidth Sync | Weeks 20–22 | 5 | 0 | 0 | 5 | ⏳ Backlog |
| **Phase 7** | Evidence-Backed Capability Profiles, Employer Semantic Query API & DigiLocker | Weeks 23–25 | 4 | 0 | 0 | 4 | ⏳ Backlog |
| **Phase 8** | Efficacy Study Execution, Hard Verification Gates & Auditing | Weeks 26–28 | 3 | 0 | 0 | 3 | ⏳ Backlog |
| **V2 Section**| Deferred Blockchain, Decentralized Compute & Smart Contracts | V2 Appendix | 4 | 0 | 0 | 4 | 🛑 Deferred V2 |

---

## 2. Phase 1: Decoupled TEE & GPU Infrastructure, Milvus Vector Store & Hyperbolic Projection Layer (Weeks 1–4)

- [x] **Task 1.0 / TASK-001: Polyglot Monorepo Scaffolding & Toolchain Configuration (Foundation)**
  - [x] Scaffold Python `src/` modular package tree (`api`, `components`, `engines`, `schemas`, `services`, `store`, `telemetry`, `types`, `hyperbolic`, `tracing`, `verification`, `consent`, `credentials`, `core`, `db`) with clean `__init__.py` markers.
  - [x] Configure Rust workspace root manifest `Cargo.toml` and native crate layout for CAS, UA-MCTS, and TEE modules (`crates/stwo_host_verifier`).
  - [x] Configure Cairo 1.0 package manifest `Scarb.toml` for Stwo M31 circle STARK capability attestation circuits (`contracts/`, `cairo/`).
  - [x] Scaffold Terraform cloud infrastructure directory (`infra/terraform/`) for GCP GPU pools and SEV-SNP Confidential Space VMs.
  - [x] Author and execute automated monorepo integrity verification runner (`scripts/verify_scaffold.py`) passing 100% assertions.

- [x] **Task 1.0b / TASK-002: Next.js Frontend Core Scaffolding, Theming & Types (Frontend Foundation)**
  - [x] Scaffold Next.js 14.2.15 App Router in `frontend/` with React 18.3.1, TypeScript 5.4.5, Tailwind CSS v3.4.14, and PostCSS.
  - [x] Implement 4 curated, sophisticated design theme palettes in `src/app/globals.css` (Light Ivory, Dark Obsidian, Solarized Deep Teal, Tokyo Night).
  - [x] Define complete domain models for 7 Evidence Vectors ($v_1 \dots v_7$), Capability Nodes, Candidate Profiles, Dialectic Socratic Chat, and Decay Recalibration items in `src/types/index.ts`.
  - [x] Implement rich mock datasets in `src/data/mockData.ts` with 12 Capability Nodes, 3 Candidate Profiles, Dialectic Chat sequences, and Ebbinghaus Recall items.
  - [x] Implement `ThemeProvider.tsx`, `ThemeSwitcher.tsx`, `Navbar.tsx`, `DecayPopQuizDrawer.tsx`, and root `layout.tsx`.

- [x] **Task 1.0c / TASK-002b: Next.js Frontend Interactive Flows, Animated Components & Routes**
  - [x] Implement `ThinkingSkeleton.tsx` shimmer/pulse reasoning loader.
  - [x] Implement `WaveformVisualizer.tsx` 16-bar dynamic audio frequency visualizer with play/pause and speeds.
  - [x] Implement `FeynmanModeModal.tsx` reverse-teaching modal with 60s/120s timer, reflection prompt, PoTI scoring, and confetti.
  - [x] Implement `SocraticChat.tsx` interactive chat with streaming simulation, message input, preset inquiry chips, and Feynman trigger.
  - [x] Implement `NodeDetailModal.tsx` deep capability breakdown with 7 Evidence Vectors radar/bars, Stwo M31 STARK hash, and W3C VC export.
  - [x] Implement `SkillGraph.tsx` interactive SVG DAG with >=10 nodes, domain badges, prerequisite links, and node selection.
  - [x] Implement `CandidateCard.tsx` candidate result card with match score, capability badges, and 7-vector sparkline.
  - [x] Implement `CandidateDossierModal.tsx` candidate dossier with living evidence graph, assessment conditions, and TEE attestation seals.
  - [x] Implement `EmployerSearch.tsx` NLP search bar with query suggestions, filter presets, 7-vector threshold sliders, and candidate cards for Alice, Bob, Elena.
  - [x] Implement `DecayPopQuizDrawer.tsx` slide-over drawer with 20s active recall timer, instant feedback, and interactive Ebbinghaus rebound curve ($\Delta S = +0.35$).
  - [x] Implement page routes: `/` (Home & Socratic Hub), `/learner` (Learner Dialogue), `/graph` (Skill Graph), `/employer` (Employer Search).
  - [x] Wire global `PopQuizContext.tsx` across the app and verify `next build` passes with 0 errors.

- [ ] **Task 1.1: Decoupled GPU & Confidential TEE Provisioning (D1.1)**
  - [ ] Write Terraform automation scripts launching standard GCP GPU instances (80GB A100/H100 or multi-GPU 2x L4 24GB for Qwen2.5-32B vLLM inference; single `g2-standard-8` L4 24GB for embeddings/lightweight tasks).
  - [ ] Write Terraform scripts launching GCP Confidential Space `n2d-standard-8` (32 GB) AMD SEV-SNP Confidential VMs for ZK proof generation and capability attestation.
  - [ ] Enforce hardware SMT disablement (`threads_per_core = 1`) inside TEE enclaves.
  - [ ] Compile minimal Gramine libOS / MirageOS unikernels with Intel/AMD CET Shadow Stacks enabled (`-fcf-protection=full`).
  - [ ] Generate cryptographic image digests for TPM $PCR_0 - PCR_3$ baseline validation.

- [ ] **Task 1.2: Milvus Vector Database & Hyperbolic Projection Adapter (D1.2)**
  - [ ] Deploy Milvus vector database cluster instance (Docker / Kubernetes standalone setup).
  - [ ] Implement Rust/Python preprocessing module performing continuous-to-tangent Poincaré projection ($\text{Log}_0(u) = \text{artanh}(\|u\|) \frac{u}{\|u\|}$).
  - [ ] Implement 32-bit scalar norm extraction and storage alongside 3072-bit vector payloads for Milvus HNSW indexing.
  - [ ] Benchmark query latency ($\le 15.0\text{ms}$) and precision recall ($\ge 98.0\%$).

- [ ] **Task 1.3: Unified Stwo M31 zk-STARK Prover Toolchain & Cairo 1.0 AIR (D1.3)**
  - [ ] Setup StarkWare Stwo prover repository and build toolchain targeting Mersenne 31 field ($p = 2^{31} - 1$).
  - [ ] Author Cairo 1.0 Algebraic Intermediate Representation (AIR) constraints for Capability Evidence Chain attestation and competence verification.
  - [ ] Implement felt boolean range assertions: `assert witness.correct_i * (1 - witness.correct_i) == 0`.
  - [ ] Benchmark AVX-512 SIMD accelerated proof generation to ensure $\le 2.0\text{s}$ SLA ($\approx 0.8\text{--}1.2\text{s}$ target).

- [ ] **Task 1.4: GCP WIF & KMS TEE PCR Attestation Binding Policy (D1.4)**
  - [ ] Setup GCP Workload Identity Federation (WIF) OIDC provider integration for confidential enclaves.
  - [ ] Configure Cloud KMS Key Release Policy with strict condition checking for $PCR_0, PCR_1, PCR_2, PCR_3$.
  - [ ] Implement enclave attestation quote verification binding $\text{AttestationHash} = \text{Poseidon}(PCR_0, PCR_1, PCR_2, PCR_3, H(\text{WIF Token}))$.
  - [ ] Unit test unauthorized container rejection and non-attested key access blocking.

---

## 3. Phase 2: DPDP Consent Architecture & Learner Privacy Management (Weeks 5–7)

- [ ] **Task 2.1: Verifiable Parental Consent (VPC) & Minor Telemetry Engine (D2.1)**
  - [ ] Implement dual-auth consent verification flow for under-18 learners compliant with DPDP Act 2023.
  - [ ] Connect DigiLocker / Aadhaar OTP verification handler for parent/guardian authorization.
  - [ ] Build under-18 telemetry minimization module adding differential privacy noise ($\epsilon = 0.5, \delta = 10^{-6}$) to interaction metrics.

- [ ] **Task 2.2: Purpose-Bound Consent Ledger & Data Revocation Service (D2.2)**
  - [ ] Develop REST API endpoints managing granular learner consent preferences (analytics, research, capability tracking across the 7 evidence vectors).
  - [ ] Implement automated data purge worker executing cascading deletion of user session telemetry upon consent withdrawal.
  - [ ] Verify data purge completes across all databases in $\le 5.0$ seconds.

- [ ] **Task 2.3: Cryptographic Audit Trail for Consent Events (D2.3)**
  - [ ] Construct append-only consent event ledger recording timestamped grants, modifications, and revocations.
  - [ ] Sign consent entries using platform identity key to prevent tamper or retro-active alteration.

---

## 4. Phase 3: Multi-Agent Engine, vLLM Speculative Inference & Socratic Scaffolding (Weeks 8–11)

- [ ] **Task 3.1: LangGraph Standard Checkpointing & State Engine (D3.1)**
  - [ ] Implement `TypedDict` state schemas utilizing standard LangGraph channel reducers for differential state updates $\Delta S_t$, capturing inquiry depth for **Vector 1 (Questioning)**.
  - [ ] Connect Redis checkpointers for cyclic multi-turn dialogue between Learner and System 1 Socratic Tutor.
  - [ ] Verify flat $O(N)$ state write complexity scaling across 50+ turn sessions.

- [ ] **Task 3.2: vLLM Speculative Decoding on GPU Pool (D3.2)**
  - [ ] Deploy Qwen2.5-32B INT4 AWQ model on standard GCP GPU pool (80GB A100/H100 or multi-GPU 2x L4 24GB).
  - [ ] Configure vLLM native Multi-Token Prediction (MTP) and N-gram prompt lookup decoding (`--speculative-model ngram`).
  - [ ] Verify $t_{\text{first\_token}} \le 1.0\text{s}$, prompt lookup acceptance rate $\alpha \ge 0.75$, and overall turn SLA $\le 1.8\text{s}$.

- [ ] **Task 3.3: Lobotomized Turing Novice & Timed-Feynman Reflection Engine (D3.3)**
  - [ ] Author flawed causal graphs and stubbornness parameter $\sigma \in [0.1, 0.9]$ for reverse-teaching Feynman Protocol, operationalizing **Vector 4 (Explanation)** and **Vector 6 (Recovery)**.
  - [ ] Build logit bias tables suppressing helpfulness leakage in the Turing Novice persona.
  - [ ] Implement timed-reflection session state machine with configurable timer ($30\text{s}\text{--}300\text{s}$).
  - [ ] Implement PoTI scoring rubric evaluation ($0.30 C_k + 0.35 R_k + 0.25 L_k - 0.40 S_k$) for timed explanations.

- [ ] **Task 3.4: Redpanda Telemetry Logging & Distinct Metric Tracking (D3.4)**
  - [ ] Connect Redpanda C++ Kafka event bus for durable out-of-band session telemetry logging.
  - [ ] Implement distinct telemetry schemas segregating `explicit_timed_feynman` events from `ambient_decay_popquiz` events.
  - [ ] Build asynchronous Red Team adversary communicating over double-buffered Redis queues ($\le 300\text{ms}$ critique injections).
  - [ ] Build automated unit test suite `tests/test_timed_feynman_telemetry_gate.py`.

---

## 5. Phase 4: Pedagogical Spec Validation, pyKT Competence Engine, 7 Evidence Vectors & Anti-Cheat Suite (Weeks 12–15)

- [ ] **Task 4.1: pyKT Capability Tracing & 7-Vector Evidence Integration (D4.1)**
  - [ ] Integrate pyKT library (Deep Knowledge Tracing DKT / Attentive Knowledge Tracing AKT) as primary capability and competence signal across the 7 evidence vectors.
  - [ ] Train pyKT models on standard benchmark datasets (EdNet, ASSISTments) to predict probability of Demonstrated Competence $P(L_t)$ and continuous capability scores.
  - [ ] Benchmark model accuracy ($\text{AUC} \ge 0.82$, accuracy $\ge 78.5\%$).

- [ ] **Task 4.2: Dialogue-Native NTKT & Sycophantic Drift Score (SDS) (D4.2)**
  - [ ] Implement NTKT causal perplexity transformer head evaluating student turn transcripts.
  - [ ] Compute real-time Sycophantic Drift Score $\text{SDS}_t \in [0, 1]$ to detect sycophancy and answer guessing.

- [ ] **Task 4.3: ZPD Operationalization, Failure & Recovery Vectors (D4.3)**
  - [ ] Implement System 2 Director policy keeping cognitive friction within optimal ZPD bounds ($\phi \in [0.45, 0.65]$).
  - [ ] Build automated classifier assigning learner errors into a 6-category misconception taxonomy, operationalizing **Vector 5 (Failure)** and **Vector 6 (Recovery)**.

- [ ] **Task 4.4: Anti-Cheat Prompt Evaluation Suite (~200 Prompts) (D4.4)**
  - [ ] Assemble comprehensive ~200 prompt adversarial anti-cheat evaluation benchmark across 8 attack categories.
  - [ ] Build automated test runner executing anti-cheat suite against Socratic Tutor and verifying $\ge 98.0\%$ deflection rate.

- [ ] **Task 4.5: Living Evidence Graph Engine & Terminal State Manager (D4.5)**
  - [ ] Implement graph data structures in Milvus/PostgreSQL tracking learner capability nodes across $(v_1, \dots, v_7)$.
  - [ ] Implement terminal node state transition from in-progress to `Demonstrated Competence` (*Evidence that learner successfully demonstrated defined capabilities under stated assessment conditions*), universally replacing obsolete `MASTERED` enums.
  - [ ] Implement Capability Evidence Chain linking graph nodes to cryptographically attested interaction transcripts.

---

## 6. Phase 5: Symbolic Math Verification Engine & Curriculum DAG Generator (Weeks 16–19)

- [ ] **Task 5.1: Symbolic Computer Algebra System (CAS) Verification Pipeline (Vector 2: Application) (D5.1)**
  - [ ] Build SymPy CAS integration service parsing LaTeX learner math inputs and verifying expression equivalence ($\le 500\text{ms}$ SLA).
  - [ ] Connect Lean 4 formal verification bindings for complex multi-step algebraic proof validation.

- [ ] **Task 5.2: Multimodal PDF Curriculum DAG Generator (Vector 3: Transfer) (D5.2)**
  - [ ] Build multimodal PDF ingestion pipeline using PyMuPDF and LayoutLMv3, extracting concept entities and cross-domain bridges.
  - [ ] Implement Kahn's algorithm ($O(V + E)$) to enforce prerequisite graph topological acyclicity.

- [ ] **Task 5.3: Epistemic RAG Citation & Factuality Defense (D5.3)**
  - [ ] Build namespace-restricted citation engine enforcing $\ge 98.5\%$ ground-truth verification.
  - [ ] Verify non-cited or hallucinated context chunks are rejected before LLM prompt assembly.

---

## 7. Phase 6: Single Adaptive PWA Dual-Tier Support & Low-Bandwidth Infrastructure (Weeks 20–22)

- [ ] **Task 6.1: Service Worker & IndexedDB Client Storage (Living Evidence Graph Caching) (D6.1)**
  - [ ] Develop unified Workbox Service Worker caching DAG nodes and dialogue state.
  - [ ] Integrate IndexedDB client database for offline capability graph and interaction storage.
  - [ ] Implement Web Worker isolated countdown timer ($30\text{s}\text{--}300\text{s}$) and local `timed_reflection_events` IndexedDB queuing.

- [ ] **Task 6.2: Low-Bandwidth Transport Engine (256 kbps Budget) (D6.2)**
  - [ ] Build Protobuf serialization constraining turn payload size to $\le 1.2 \text{ KB}$.
  - [ ] Test communication SLA under simulated 256 kbps cellular network throttling.

- [ ] **Task 6.3: Resilient Offline Re-Synchronization Protocol (D6.3)**
  - [ ] Implement offline interaction queue manager executing background sync in $\le 2.0\text{s}$.

- [ ] **Task 6.4: Dynamic Tier Detection Engine (D6.4)**
  - [ ] Implement `NetworkInformation` API, Data Saver, and screen width evaluation hooks.
  - [ ] Implement 1-click user override toggle syncing preference to `localStorage`.
  - [ ] Configure Vite dynamic imports separating Mobile Lite ($\le 150\text{ KB}$) from Desktop Studio ($\sim 1.2\text{ MB}$).

- [ ] **Task 6.5: Dual-Track CI Performance Gates (D6.5)**
  - [ ] Setup Playwright & Lighthouse CI for Profile A (Mobile 256 kbps, JS payload assertion).
  - [ ] Setup Playwright & Lighthouse CI for Profile B (Desktop WebGL 60FPS render test).

---

## 8. Phase 7: Evidence-Backed Capability Profiles, Employer Semantic Query API & DigiLocker Setu Gateway (Weeks 23–25)

- [ ] **Task 7.1: Evidence-Backed Capability Profile & Open Badges 3.0 Engine (D7.1)**
  - [ ] Build JSON-LD payload generator wrapping Stwo M31 STARK proofs $\pi$, TEE attestation digest, and 7-vector Capability Evidence Chains into Evidence-Backed Capability Profiles (W3C VC v2.0 / Open Badges 3.0), universally eliminating static certificates.
  - [ ] Verify 100% compliance with official W3C JSON-LD schema validator.

- [ ] **Task 7.2: DigiLocker API Setu Gateway (700M+ Student APAAR IDs) (D7.2)**
  - [ ] Implement async HMAC-SHA256 authenticated webhook receiver (`/api/v1/digilocker/callback`) pushing verified Evidence-Backed Capability Profiles.
  - [ ] Connect with 12-digit student APAAR registry on DigiLocker API Setu.

- [ ] **Task 7.3: Stripe Fiat SaaS Monetization Gateway (D7.3)**
  - [ ] Integrate Stripe checkout & billing API for enterprise subscriptions and Employer Semantic Query API access.

- [ ] **Task 7.4: Employer Semantic Capability Query API Engine (D7.4)**
  - [ ] Build natural language semantic capability query API (GraphQL/REST) querying the Living Evidence Graph.
  - [ ] Implement multi-vector filtering (e.g. 7-vector depth, cross-domain transfer, longitudinal consistency, Feynman explanation depth, failure recovery).
  - [ ] Benchmark query latency to guarantee $t_{\text{query}} \le 150\text{ms}$ SLA over large-scale graph subgraphs.

---

## 9. Phase 8: Efficacy Study Execution, Hard Verification Gates & Auditing (Weeks 26–28)

- [ ] **Task 8.1: SRI-Style Efficacy Study Protocol Harness (D8.1)**
  - [ ] Build evaluation harness tracking pre/post test scores across the 7 Evidence Vectors for a 30–50 student cohort.
  - [ ] Implement automated calculation of normalized gain scores ($g \ge 0.35$) and Cohen's $d$ effect size.

- [ ] **Task 8.2: Hard Verification Gates Subsystem (D8.2)**
  - [ ] Implement `verify_files_exist.py` script checking presence of all mandatory specification and code files.
  - [ ] Implement `verify_content_hashes.py` script checking SHA-256 digests against master checksum registry.
  - [ ] Integrate verification gates as mandatory blocking steps in CI/CD pipeline.

- [ ] **Task 8.3: Dual-Track 5-Tier Final System Integration Audit (D8.3)**
  - [ ] Run complete 5-Tier test suite (Tiers 1–4 Opaque-box requirements, Tier 5 White-box ZKP soundness, StackWarp SMT injection, prompt injection).
  - [ ] Confirm $100\%$ pass rate across all test tiers.

---

## 10. Immediate Sprint Backlog (Sprint 1: Weeks 1–2 Kickoff)

| Priority | Task ID | Description | Target Deliverable | Lead Component | Status |
| :---: | :---: | :--- | :---: | :--- | :---: |
| 🟢 P0 | `TASK-001` | Scaffold `src/` directory layout with Rust, Cairo 1.0, and Python package stubs | Foundation | Core Repo Structure | **`COMPLETED`** |
| 🔴 P0 | `TASK-002` | Author Terraform modules for GPU pools (80GB A100/H100 & 24GB L4/A10G) & GCP Confidential Space (`n2d-standard-8`) | D1.1 | Decoupled Compute Infra | `READY` |
| 🔴 P0 | `TASK-003` | Deploy Milvus vector database Docker container & author Python `Log₀` tangent mapping adapter | D1.2 | Milvus Vector Store | `READY` |
| 🔴 P0 | `TASK-004` | Setup StarkWare Stwo M31 CLI and build test Cairo 1.0 AIR felt boolean circuit | D1.3 | ZK-STARK Substrate | `READY` |
| 🟡 P1 | `TASK-005` | Implement GCP KMS PCR attestation binding and WIF token validation adapter | D1.4 | Attestation Engine | `READY` |
| 🟡 P1 | `TASK-006` | Implement initial DPDP consent schema and parental verification data model | D2.1 | Consent Architecture | `READY` |
| 🟡 P1 | `TASK-007` | Setup GitHub Actions CI/CD with Cairo compiler, Rust `cargo test`, and Python `pytest` | Tooling | Quality Automation | `READY` |

---

## 11. Appendix V2: Deferred Blockchain, Decentralized Compute & Smart Contract Backlog

The following tasks are deferred to the Version 2.0 Appendix and are excluded from the Version 1.0 production delivery scope.

- [ ] **Task V2.1: SKP NFT Tokenization & Protocol Royalty Contracts (D-V2.1)**
  - [ ] Develop `ISkillKnowledgeProviderNFT.sol` and `ISKPTokenomics.sol` ERC-1155 smart contracts.
  - [ ] Build automated $3.0\%$ buyback/burn protocol fee routing mechanism ($\gamma_{\text{skp}} = 3.0\%$).

- [ ] **Task V2.2: Cross-Chain Employer Escrow Vaults (D-V2.2)**
  - [ ] Deploy `EmployerEscrowVault.sol` on Polygon/Ethereum EVM networks.
  - [ ] Deploy Solana Anchor Rust escrow program (`employer_escrow.rs`) and Aptos Move escrow module.

- [ ] **Task V2.3: Gensyn Verde RepOps & Bittensor Subnet Integrations (D-V2.3)**
  - [ ] Implement Gensyn RepOps gradient divergence verifier ($d_{\text{grad}} \le 10^{-5}$).
  - [ ] Connect agent trajectory evolution to Bittensor Subnet 59 ("The Agent Arena") and web scraping to Subnet 42 ("Masa Data Subnet").

- [ ] **Task V2.4: Learner Data DAO, Open Campus ID & FHE Probing (D-V2.4)**
  - [ ] Build Learner Data DAO telemetry pooling and dividend distribution smart contract.
  - [ ] Implement Open Campus ID DID resolution (`did:key`, `did:polygon`, `did:ocid`).
  - [ ] Build TFHE / Concrete homomorphic matrix probing engine over encrypted model hidden states.

---
*End of ToDo.md v2.0*
