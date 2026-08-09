# Self-Sovereign Socratic Engine - ToDo & Task Registry v2.0

# Project Title: Self-Sovereign Socratic Engine & Human Capital Economic Protocol

**Document Version**: 2.0.0  
**Current Baseline**: Version 2.0 Specification Baseline Complete  
**Date**: 2026-08-08  
**Status**: Ready for Phase 1 Software Implementation Kickoff (`src/`)  

---

## 1. Active Task Matrix & Phase Breakdown

| Phase | Milestone Name | Timeline | Total Tasks | Completed | In Progress | Pending | Status |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Phase 1** | Decoupled TEE/GPU Infra, Milvus + Hyperbolic Layer, Stwo M31 | Weeks 1–4 | 4 | 0 | 0 | 4 | ⏳ Pending Kickoff |
| **Phase 2** | DPDP Consent Architecture & Learner Privacy Management | Weeks 5–7 | 3 | 0 | 0 | 3 | ⏳ Backlog |
| **Phase 3** | Multi-Agent LangGraph Engine, vLLM Speculative & Turing Novice | Weeks 8–11 | 4 | 0 | 0 | 4 | ⏳ Backlog |
| **Phase 4** | pyKT Mastery Engine, ZPD Operationalization & Anti-Cheat Suite | Weeks 12–15 | 4 | 0 | 0 | 4 | ⏳ Backlog |
| **Phase 5** | Symbolic Math Verification Engine & PDF Curriculum DAG | Weeks 16–19 | 3 | 0 | 0 | 3 | ⏳ Backlog |
| **Phase 6** | Single Adaptive PWA Dual-Tier & 256 kbps Low-Bandwidth Sync | Weeks 20–22 | 5 | 0 | 0 | 5 | ⏳ Backlog |
| **Phase 7** | W3C VC / OB3.0 Envelopes, DigiLocker Setu & Stripe Fiat SaaS | Weeks 23–25 | 3 | 0 | 0 | 3 | ⏳ Backlog |
| **Phase 8** | Efficacy Study Execution, Hard Verification Gates & Auditing | Weeks 26–28 | 3 | 0 | 0 | 3 | ⏳ Backlog |
| **V2 Section**| Deferred Blockchain, Decentralized Compute & Smart Contracts | V2 Appendix | 4 | 0 | 0 | 4 | 🛑 Deferred V2 |

---

## 2. Phase 1: Decoupled TEE & GPU Infrastructure, Milvus Vector Store & Hyperbolic Projection Layer (Weeks 1–4)

- [ ] **Task 1.1: Decoupled GPU & Confidential TEE Provisioning (D1.1)**
  - [ ] Write Terraform automation scripts launching standard GCP GPU instances (80GB A100/H100 or multi-GPU 2x L4 24GB for Qwen2.5-32B vLLM inference; single `g2-standard-8` L4 24GB for embeddings/lightweight tasks).
  - [ ] Write Terraform scripts launching GCP Confidential Space `n2d-standard-8` (32 GB) AMD SEV-SNP Confidential VMs for ZK proof generation.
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
  - [ ] Author Cairo 1.0 Algebraic Intermediate Representation (AIR) constraints for cognitive score verification.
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
  - [ ] Develop REST API endpoints managing granular learner consent preferences (analytics, research, mastery tracking).
  - [ ] Implement automated data purge worker executing cascading deletion of user session telemetry upon consent withdrawal.
  - [ ] Verify data purge completes across all databases in $\le 5.0$ seconds.

- [ ] **Task 2.3: Cryptographic Audit Trail for Consent Events (D2.3)**
  - [ ] Construct append-only consent event ledger recording timestamped grants, modifications, and revocations.
  - [ ] Sign consent entries using platform identity key to prevent tamper or retro-active alteration.

---

## 4. Phase 3: Multi-Agent Engine, vLLM Speculative Inference & Socratic Scaffolding (Weeks 8–11)

- [ ] **Task 3.1: LangGraph DeltaChannels State Engine (D3.1)**
  - [ ] Implement `TypedDict` state schemas utilizing DeltaChannels for differential state updates $\Delta S_t$.
  - [ ] Connect Redis checkpointers for cyclic multi-turn dialogue between Learner and System 1 Socratic Tutor.
  - [ ] Verify flat $O(N)$ state write complexity scaling across 50+ turn sessions.

- [ ] **Task 3.2: vLLM Speculative Decoding on GPU Pool (D3.2)**
  - [ ] Deploy Qwen2.5-32B INT4 AWQ model on standard GCP GPU pool (80GB A100/H100 or multi-GPU 2x L4 24GB).
  - [ ] Configure vLLM native Multi-Token Prediction (MTP) and N-gram prompt lookup decoding (`--speculative-model ngram`).
  - [ ] Verify $t_{\text{first\_token}} \le 1.0\text{s}$, prompt lookup acceptance rate $\alpha \ge 0.75$, and overall turn SLA $\le 1.8\text{s}$.

- [ ] **Task 3.3: Lobotomized Turing Novice & Socratic Deflection Engine (D3.3)**
  - [ ] Author flawed causal graphs and stubbornness parameter $\sigma \in [0.1, 0.9]$ for reverse-teaching Feynman Protocol.
  - [ ] Build logit bias tables suppressing helpfulness leakage in the Turing Novice persona.

- [ ] **Task 3.4: Redpanda Telemetry Logging & Double-Buffered Red Team Queue (D3.4)**
  - [ ] Connect Redpanda C++ Kafka event bus for durable out-of-band session telemetry logging.
  - [ ] Build asynchronous Red Team adversary communicating over double-buffered Redis queues ($\le 300\text{ms}$ critique injections).

---

## 5. Phase 4: Pedagogical Spec Validation, pyKT Mastery Engine & Anti-Cheat Suite (Weeks 12–15)

- [ ] **Task 4.1: pyKT Deep Knowledge Tracing Integration (D4.1)**
  - [ ] Integrate pyKT library (Deep Knowledge Tracing DKT / Attentive Knowledge Tracing AKT) as primary mastery signal.
  - [ ] Train pyKT models on standard benchmark datasets (EdNet, ASSISTments) to predict skill mastery probability $P(L_t)$.
  - [ ] Benchmark model accuracy ($\text{AUC} \ge 0.82$, accuracy $\ge 78.5\%$).

- [ ] **Task 4.2: Dialogue-Native NTKT & Sycophantic Drift Score (SDS) (D4.2)**
  - [ ] Implement NTKT causal perplexity transformer head evaluating student turn transcripts.
  - [ ] Compute real-time Sycophantic Drift Score $\text{SDS}_t \in [0, 1]$ to detect sycophancy and answer guessing.

- [ ] **Task 4.3: ZPD Operationalization & Failure-Mode Taxonomy Engine (D4.3)**
  - [ ] Implement System 2 Director policy keeping cognitive friction within optimal ZPD bounds ($\phi \in [0.45, 0.65]$).
  - [ ] Build automated classifier assigning learner errors into a 6-category misconception taxonomy.

- [ ] **Task 4.4: Anti-Cheat Prompt Evaluation Suite (~200 Prompts) (D4.4)**
  - [ ] Assemble comprehensive ~200 prompt adversarial anti-cheat evaluation benchmark across 8 attack categories.
  - [ ] Build automated test runner executing anti-cheat suite against Socratic Tutor and verifying $\ge 98.0\%$ deflection rate.

---

## 6. Phase 5: Symbolic Math Verification Engine & Curriculum DAG Generator (Weeks 16–19)

- [ ] **Task 5.1: Symbolic Computer Algebra System (CAS) Verification Pipeline (D5.1)**
  - [ ] Build SymPy CAS integration service parsing LaTeX learner math inputs and verifying expression equivalence.
  - [ ] Connect Lean 4 formal verification bindings for complex multi-step algebraic proof validation ($\le 500\text{ms}$ SLA).

- [ ] **Task 5.2: Multimodal PDF Curriculum DAG Generator (D5.2)**
  - [ ] Build multimodal PDF ingestion pipeline using PyMuPDF and LayoutLMv3.
  - [ ] Implement Kahn's algorithm ($O(V + E)$) to enforce prerequisite graph topological acyclicity.

- [ ] **Task 5.3: Epistemic RAG Citation & Factuality Defense (D5.3)**
  - [ ] Build namespace-restricted citation engine enforcing $\ge 98.5\%$ ground-truth verification.
  - [ ] Verify non-cited or hallucinated context chunks are rejected before LLM prompt assembly.

---

## 7. Phase 6: Single Adaptive PWA Dual-Tier Support & Low-Bandwidth Infrastructure (Weeks 20–22)

- [ ] **Task 6.1: Service Worker & IndexedDB Client Storage (D6.1)**
  - [ ] Develop unified Workbox Service Worker caching DAG nodes and dialogue state.
  - [ ] Integrate IndexedDB client database for offline interaction storage.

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

## 8. Phase 7: Credential Envelope, Identity Federation & DigiLocker Setu Gateway (Weeks 23–25)

- [ ] **Task 7.1: W3C VC v2.0 / Open Badges 3.0 Payload Engine (D7.1)**
  - [ ] Build JSON-LD payload generator wrapping Stwo M31 STARK proofs $\pi$, TEE `tee_attestation_hash`, and skill metadata.
  - [ ] Verify 100% compliance with official W3C JSON-LD schema validator.

- [ ] **Task 7.2: DigiLocker API Setu Gateway (700M+ Student APAAR IDs) (D7.2)**
  - [ ] Implement async HMAC-SHA256 authenticated webhook receiver (`/api/v1/digilocker/callback`).
  - [ ] Connect with 12-digit student APAAR registry on DigiLocker API Setu.

- [ ] **Task 7.3: Stripe Fiat SaaS Monetization Gateway (D7.3)**
  - [ ] Integrate Stripe checkout & billing API for recruiter subscription management.
  - [ ] Deploy Web2.5 recruiter GraphQL evaluation query endpoints ($t_{\text{query}} \le 150\text{ms}$).

---

## 9. Phase 8: Efficacy Study Execution, Hard Verification Gates & Auditing (Weeks 26–28)

- [ ] **Task 8.1: SRI-Style Efficacy Study Protocol Harness (D8.1)**
  - [ ] Build evaluation harness tracking pre/post test scores for a 30–50 student cohort.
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

| Priority | Task ID | Description | Target Deliverable | Lead Component |
| :---: | :---: | :--- | :---: | :--- |
| 🔴 P0 | `TASK-001` | Scaffold `src/` directory layout with Rust, Cairo 1.0, and Python package stubs | Foundation | Core Repo Structure |
| 🔴 P0 | `TASK-002` | Author Terraform modules for GPU pools (80GB A100/H100 & 24GB L4/A10G) & GCP Confidential Space (`n2d-standard-8`) | D1.1 | Decoupled Compute Infra |
| 🔴 P0 | `TASK-003` | Deploy Milvus vector database Docker container & author Python `Log₀` tangent mapping adapter | D1.2 | Milvus Vector Store |
| 🔴 P0 | `TASK-004` | Setup StarkWare Stwo M31 CLI and build test Cairo 1.0 AIR felt boolean circuit | D1.3 | ZK-STARK Substrate |
| 🟡 P1 | `TASK-005` | Implement GCP KMS PCR attestation binding and WIF token validation adapter | D1.4 | Attestation Engine |
| 🟡 P1 | `TASK-006` | Implement initial DPDP consent schema and parental verification data model | D2.1 | Consent Architecture |
| 🟡 P1 | `TASK-007` | Setup GitHub Actions CI/CD with Cairo compiler, Rust `cargo test`, and Python `pytest` | Tooling | Quality Automation |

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
