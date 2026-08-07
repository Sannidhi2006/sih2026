# Project ToDo & Active Task Tracker

# Project Title: Self-Sovereign Socratic Engine & Human Capital Economic Protocol

**Document Version**: 1.7.0  
**Current Baseline**: v1.7.0 Spec Suite Upgrade & Independent Claim Validation Baseline  
**Date**: 2026-08-08  
**Status**: Ready for Phase 1 Software Implementation Kickoff (`src/`)  

---

## 1. Active Task Matrix & Phase Breakdown

| Phase | Milestone Name | Timeline | Total Tasks | Completed | In Progress | Pending | Status |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Phase 1** | Hardware Enclave, StackWarp Hardening, Stwo M31 & TEE-ORAM | Weeks 1–4 | 4 | 0 | 0 | 4 | ⏳ Pending Kickoff |
| **Phase 2** | Multi-Agent Engine, vLLM MTP / N-gram & Turing Novice | Weeks 5–8 | 4 | 0 | 0 | 4 | ⏳ Backlog |
| **Phase 3** | Hyperbolic Engine, Conformal RaBitQ & PDF DAG Parsing | Weeks 9–12 | 4 | 0 | 0 | 4 | ⏳ Backlog |
| **Phase 4** | Agentic BKT, NTKT Fusion, Lock-Free UA-MCTS & Hesitation | Weeks 13–16 | 4 | 0 | 0 | 4 | ⏳ Backlog |
| **Phase 5** | W3C VC / OB3.0, DigiLocker 700M+ & University ABC Adapters | Weeks 17–20 | 4 | 0 | 0 | 4 | ⏳ Backlog |
| **Phase 6** | Gensyn Verde RepOps, Cross-Chain Escrows & Subnet 59 | Weeks 21–24 | 4 | 0 | 0 | 4 | ⏳ Backlog |
| **Phase 7** | Learner Data DAO, Ambient UX, Privacy FL & 5-Tier Testing | Weeks 25–28 | 4 | 0 | 0 | 4 | ⏳ Backlog |

---

## 2. Phase 1: Core Hardware Enclave, StackWarp Hardening, Stwo M31 & TEE-ORAM (Weeks 1–4)

- [ ] **Task 1.1: GCP Confidential Space VM Provisioning & StackWarp Hardening (D1.1)**
  - [ ] Write Terraform automation scripts for launching GCP `n2d-standard-8` (32 GB) / `n2d-standard-16` (64 GB) Confidential VMs.
  - [ ] Configure AMD SEV-SNP guest hardware RAM encryption policy.
  - [ ] Enforce hardware SMT disablement (`threads_per_core = 1`) to mitigate StackWarp (CVE-2025-29943).
  - [ ] Compile minimal Gramine libOS / MirageOS unikernels with Intel/AMD CET Shadow Stacks enabled (`-fcf-protection=full`).
  - [ ] Generate cryptographic image digests for TPM $PCR_0 - PCR_3$ baseline.

- [ ] **Task 1.2: GCP WIF & KMS TEE PCR Attestation Binding Policy (D1.2)**
  - [ ] Setup GCP Workload Identity Federation (WIF) OIDC provider integration for confidential enclaves.
  - [ ] Configure Cloud KMS Key Release Policy with strict condition checking for $PCR_0, PCR_1, PCR_2, PCR_3$.
  - [ ] Implement enclave attestation quote verification binding $\text{AttestationHash} = \text{Poseidon}(PCR_0, PCR_1, PCR_2, PCR_3, H(\text{WIF Token}))$.
  - [ ] Unit test unauthorized container rejection and non-attested key access blocking.

- [ ] **Task 1.3: Unified Stwo M31 zk-STARK Prover Toolchain & Cairo 1.0 AIR (D1.3)**
  - [ ] Setup StarkWare Stwo prover repository and build toolchain targeting Mersenne 31 field ($p = 2^{31} - 1$).
  - [ ] Author Cairo 1.0 Algebraic Intermediate Representation (AIR) constraints for cognitive score verification.
  - [ ] Implement felt boolean range assertions: `assert witness.correct_i * (1 - witness.correct_i) == 0`.
  - [ ] Benchmark AVX-512 SIMD accelerated proof generation to ensure $\le 2.0\text{s}$ SLA ($\approx 0.8\text{--}1.2\text{s}$ target).
  - [ ] Ensure complete removal/deprecation of legacy Nexus zkVM v3.0 references in codebase.

- [ ] **Task 1.4: TLSNotary MPC Provenance & TEE-ORAM Private RAG Server (D1.4)**
  - [ ] Deploy `tlsn-core` 3-party MPC engine for verifiable web transcript extraction without credential exposure.
  - [ ] Implement hardware-assisted Path-ORAM / Ring-ORAM engine inside AMD SEV-SNP enclave.
  - [ ] Benchmark access-pattern hidden vector chunk queries ($\le 100\text{ms}$ SLA, $\approx 10\text{--}50\text{ms}$ average).
  - [ ] Verify zero access-pattern and zero raw query vector leakage to cloud hypervisor.

---

## 3. Phase 2: Multi-Agent Engine, vLLM MTP / N-gram & Socratic Scaffolding (Weeks 5–8)

- [ ] **Task 2.1: LangGraph DeltaChannels State Engine (D2.1)**
  - [ ] Implement `TypedDict` state schemas utilizing DeltaChannels for differential state updates $\Delta S_t$.
  - [ ] Connect Redis checkpointers for cyclic multi-turn dialogue between Learner and System 1 Socratic Tutor.
  - [ ] Verify flat $O(N)$ serialization scaling across 50+ turn sessions.

- [ ] **Task 2.2: vLLM Speculative Decoding & Model Deployment (D2.2)**
  - [ ] Deploy Qwen2.5-32B INT4 AWQ model (~18.5–19.8 GB footprint) inside 32GB TEE (`n2d-standard-8`).
  - [ ] Configure vLLM native Multi-Token Prediction (MTP) and N-gram prompt lookup decoding (`--speculative-model ngram`).
  - [ ] Verify $t_{\text{first\_token}} \le 1.0\text{s}$, prompt lookup acceptance rate $\alpha \ge 0.75$, and $\ge 12\text{ GB}$ headroom for KV cache/OS.

- [ ] **Task 2.3: System 2 POMDP RL Director & Red Team Adversary (D2.3)**
  - [ ] Implement System 2 POMDP tracker monitoring error rates, hesitation, and Sycophantic Drift Score (SDS).
  - [ ] Build asynchronous Red Team adversary communicating over double-buffered Redis queues ($\le 300\text{ms}$ injections).

- [ ] **Task 2.4: Lobotomized Turing Novice Persona & Redpanda Event Logging (D2.4)**
  - [ ] Author flawed causal graphs and stubbornness parameter $\sigma \in [0.1, 0.9]$ for reverse-teaching Feynman Protocol.
  - [ ] Connect Redpanda C++ Kafka event bus for durable out-of-band telemetry stream logging.

---

## 4. Phase 3: Native Hyperbolic Geometry, Conformal RaBitQ & Curriculum Ingestion (Weeks 9–12)

- [ ] **Task 3.1: HyperspaceDB & HyEm Native Hyperbolic Engine (D3.1)**
  - [ ] Provision native Poincaré ball ($\mathbb{B}^n$) and Lorentz model ($\mathbb{L}^n$) indexer with boundary clipping $\|\mathbf{u}\| \le 1 - 10^{-7}$.
  - [ ] Implement `ArcSwap` lock-free concurrent reads and Neo4j Cypher metadata bridge.

- [ ] **Task 3.2: Conformal Scaling Adaptation Layer for RaBitQ Embeddings (D3.2)**
  - [ ] Implement tangent space logarithmic projection $\text{Log}_0(u) = \text{artanh}(\|u\|) \frac{u}{\|u\|}$.
  - [ ] Store 32-bit scalar norms alongside 3072-bit binary strings for RaBitQ distance preservation.
  - [ ] Benchmark $32\times$ RAM compression (384 bytes/vector) and query latency $\le 15\text{ms}$.

- [ ] **Task 3.3: Automated PDF Curriculum DAG Parsing Engine (D3.3)**
  - [ ] Build multimodal PDF ingestion pipeline using PyMuPDF and LayoutLMv3.
  - [ ] Implement Kahn's algorithm ($O(V + E)$) to enforce prerequisite graph topological acyclicity.

- [ ] **Task 3.4: Epistemic RAG Defense & ZKML Context Integrity (D3.4)**
  - [ ] Build namespace-restricted citation engine enforcing $\ge 98.5\%$ ground-truth verification.
  - [ ] Implement ZKML STARK proofs verifying vector distance bounds and nearest-neighbor validity.

---

## 5. Phase 4: Pedagogical NTKT Fusion, Lock-Free UA-MCTS & Telemetry (Weeks 13–16)

- [ ] **Task 4.1: Agentic BKT + Transcript-Level NTKT Causal Perplexity Fusion (D4.1)**
  - [ ] Implement 3-Agent Verifier BKT pipeline (Detect-Verify-Escalate) to eliminate Correct Answer Trap (CAT) false alarms.
  - [ ] Fuse NTKT transformer perplexity head to compute real-time $\text{Beta}(\alpha, \beta)$ skill mastery updates.
  - [ ] (Maintain NTKT residual stream linear activation probing on Phase 4/6 experimental optimization watchlist).

- [ ] **Task 4.2: Lock-Free Asynchronous UA-MCTS Engine (D4.2)**
  - [ ] Implement Rust atomic Compare-And-Swap (`CAS`) node pointer updates.
  - [ ] Configure PUCT search with token entropy and logit variance penalties ($U(s,a)$ formulation).
  - [ ] Enforce strict execution constraints: $\text{Depth} \le 2, \text{Width} \le 2, T_{\text{timeout}} \le 400\text{ms}$.

- [ ] **Task 4.3: Biometric Hesitation Telemetry Tracking (D4.3)**
  - [ ] Implement client-side tracker for keystroke dynamics, option hover delay ($t_{\text{hover}}$), and cursor entropy.
  - [ ] Calibrate dynamic cognitive friction index $\phi \in [0.45, 0.65]$.

- [ ] **Task 4.4: Proof of Teaching (PoTI) Evaluator Node (D4.4)**
  - [ ] Implement automated composite index: $\text{PoTI} = 0.30 C_k + 0.35 R_k + 0.25 L_k - 0.40 S_k$.
  - [ ] Enforce $\text{PoTI} \ge 0.85$ gating threshold for Level 3 Master Instructor credentialing.

---

## 6. Phase 5: Credential Envelope, Identity Federation & DPI Integration (Weeks 17–20)

- [ ] **Task 5.1: W3C VC v2.0 / Open Badges 3.0 Payload Engine (D5.1)**
  - [ ] Build JSON-LD generator wrapping Stwo M31 STARK proofs $\pi$, TEE `tee_attestation_hash`, and skill metadata.
  - [ ] Verify 100% compliance with official W3C JSON-LD schema validator.

- [ ] **Task 5.2: Open Campus ID DID Federation Bridge (D5.2)**
  - [ ] Implement cross-chain DID resolution supporting `did:key`, `did:polygon`, and `did:ocid`.

- [ ] **Task 5.3: DigiLocker API Setu Gateway (700M+ Users) & University ABC Adapters (D5.3)**
  - [ ] Implement async HMAC-SHA256 authenticated webhook receiver (`/api/v1/digilocker/callback`).
  - [ ] Connect with 12-digit student APAAR registry on DigiLocker API Setu.
  - [ ] Build B2B University Accreditation Adapter smart contract (`IUniversityAccreditationAdapter.sol`) for UGC-compliant ABC credit conversions.

- [ ] **Task 5.4: Human Passport Sybil Gateway & Employer Web2.5 API (D5.4)**
  - [ ] Implement REST client for Unique Humanity Score ($\text{Score} \ge 20.0$ with 24h Redis fallback caching).
  - [ ] Deploy recruiter Web2.5 fiat SaaS endpoints ($t_{\text{query}} \le 150\text{ms}$).

---

## 7. Phase 6: Decentralized Compute (SN59/SN42), RepOps PoL, Escrows & Web2.5 Monetization (Weeks 21–24)

- [ ] **Task 6.1: Gensyn Verde RepOps Proof-of-Learning (PoL) (D6.1)**
  - [ ] Implement RepOps deterministic execution wrappers for heterogeneous GPUs.
  - [ ] Configure gradient divergence verification: $d_{\text{grad}} = \|\nabla \mathcal{L}_{\text{submitted}} - \nabla \mathcal{L}_{\text{verified}}\|_2 \le 10^{-5}$.

- [ ] **Task 6.2: Cross-Chain Employer Escrow Vaults (D6.2)**
  - [ ] Deploy `EmployerEscrowVault.sol` on Polygon/Ethereum.
  - [ ] Deploy Anchor Rust escrow program on Solana and Move module on Aptos.
  - [ ] Implement automated bounty release upon candidate W3C VC verification.

- [ ] **Task 6.3: Skill Knowledge Provider (SKP) Tokenization & Protocol Value Capture (D6.3)**
  - [ ] Implement ERC-1155 / Solana NFT curriculum staking contract ($10,000\text{ TOKENS}$).
  - [ ] Setup Stripe fiat billing integration streaming $3.0\%$ protocol royalties ($\gamma_{\text{skp}} = 3.0\%$) to creator wallets.

- [ ] **Task 6.4: Bittensor Subnet 59 (Agent Arena) & Subnet 42 Integrations (D6.4)**
  - [ ] Connect agent evaluation pipeline to Bittensor Subnet 59 ("The Agent Arena").
  - [ ] Connect web/social telemetry ingestion to Subnet 42 ("Masa Data Subnet").

---

## 8. Phase 7: Learner Data DAO, Privacy Probing, Ambient UX & 5-Tier Testing (Weeks 25–28)

- [ ] **Task 7.1: Learner Data DAO Telemetry Pooling & Dividend Distribution (D7.1)**
  - [ ] Implement privacy-preserving telemetry pooling smart contract.
  - [ ] Build dividend payout distribution mechanism funded by enterprise API licensing.

- [ ] **Task 7.2: Ambient Browser Decay UX Extension (D7.2)**
  - [ ] Build Chrome/Firefox WebExtension tracking retention stability $M(t)$.
  - [ ] Trigger 15s Socratic pop-quiz micro-interventions when $M(t) < 0.50 \cdot M_0$.

- [ ] **Task 7.3: Federated Misconception FL with Differential Privacy (D7.3)**
  - [ ] Implement Secure Aggregation (SecAgg) protocol for cross-enclave misconception clustering.
  - [ ] Enforce $(\epsilon, \delta)$ differential privacy bounds to prevent text inversion attacks.

- [ ] **Task 7.4: FHE Linear Activation Probing & Dual-Track 5-Tier Testing (D7.4)**
  - [ ] Build TFHE / Concrete homomorphic matrix multiplication engine over encrypted hidden states ($\le 150\text{ms}$).
  - [ ] Execute Dual-Track 5-Tier Test Suite (Tiers 1–4 Opaque-box requirements, Tier 5 White-box ZKP soundness, StackWarp SMT injection, and prompt injection attacks).

---

## 9. Immediate Sprint Backlog (Sprint 1: Weeks 1–2 Kickoff)

| Priority | Task ID | Description | Target Deliverable | Lead Component |
| :---: | :---: | :--- | :---: | :--- |
| 🔴 P0 | `TASK-001` | Scaffold `src/` directory layout with Rust, Cairo 1.0, and Python packages | Foundation | Core Repo Structure |
| 🔴 P0 | `TASK-002` | Author Terraform modules for GCP Confidential Space (`n2d-standard-8` / `n2d-standard-16`) | D1.1 | Enclave Infrastructure |
| 🔴 P0 | `TASK-003` | Configure AMD SEV-SNP SMT disablement & CET Shadow Stack compilation flags | D1.1 | Unikernel Security |
| 🔴 P0 | `TASK-004` | Setup StarkWare Stwo M31 CLI and build test Cairo 1.0 AIR felt boolean circuit | D1.3 | ZK-STARK Substrate |
| 🟡 P1 | `TASK-005` | Implement GCP KMS PCR attestation binding and WIF token validation adapter | D1.2 | Attestation Engine |
| 🟡 P1 | `TASK-006` | Prototype Path-ORAM / Ring-ORAM memory layout for TEE enclave context retrieval | D1.4 | Private Retrieval |
| 🟡 P1 | `TASK-007` | Setup GitHub Actions CI/CD with Cairo compiler, Rust `cargo test`, and Python `pytest` | Tooling | Quality Automation |

---
*End of ToDo.md v1.7.0*
