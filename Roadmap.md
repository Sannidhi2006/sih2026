# Project Implementation Roadmap

# Project Title: Self-Sovereign Socratic Engine & Human Capital Economic Protocol

**Document Version**: 1.7.0  
**Date**: 2026-08-07  
**Status**: Approved Production Implementation Roadmap (v1.7.0 Architectural Upgrade)  
**Target Environment**: GCP Confidential Space Hybrid Enclave Model (AMD SEV-SNP with Gramine/MirageOS Unikernels, SMT Disabled, Intel/AMD CET Shadow Stacks) & HyperspaceDB HyEm Native Hyperbolic Engine  
**Core Orchestration**: LangGraph Stateful Cyclic Framework (DeltaChannels $\ge 1.2$) with Lock-Free Asynchronous UA-MCTS & Redpanda Event Streaming  
**Cryptographic Proving Protocol**: Unified Proving Substrate (StarkWare / Cairo 1.0 Stwo Prover M31 Mersenne Prime Field $p = 2^{31} - 1$) with Hardware TEE PCR0 Binding, TLSNotary MPC Provenance & W3C VC / OB3.0 Envelope  

---

## Executive Summary & Phase Breakdown

The project implementation plan is organized into **7 sequential, milestone-driven phases** (spanning Weeks 1 – 28). Each phase specifies concrete deliverables (D1.1 through D7.4), core technical focus areas, timelines, and verifiable acceptance test criteria, incorporating all 25 architectural improvements in the v1.7.0 Spec Suite Upgrade Baseline.

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                       7-PHASE IMPLEMENTATION ROADMAP                                        │
├───────────────────┬───────────────────┬───────────────────┬───────────────────┬─────────┬─────────┬─────────┤
│     PHASE 1       │     PHASE 2       │     PHASE 3       │     PHASE 4       │ PHASE 5 │ PHASE 6 │ PHASE 7 │
│ Hardware Enclave, │ vLLM MTP / N-gram │ HyperspaceDB HyEm │ Agentic BKT & NTKT│ W3C VC/ │ Gensyn  │ Learner │
│ StackWarp Hardened│ Qwen2.5-32B INT4, │ Conformal RaBitQ, │ Lock-Free UA-MCTS,│ OB3.0,  │ RepOps, │ DataDAO,│
│ TLSNotary MPC,    │ Lobotomized Turing│ PDF Curriculum    │ Hesitation        │ DigiLckr│ Escrows,│ Ambient │
│ Stwo M31 Prover,  │ Novice Persona &  │ DAG Generator &   │ Telemetry & PoTI  │ 700M+   │ SKP 3%, │ FL & FHE│
│ TEE-ORAM Server   │ Redpanda Bus      │ Epistemic Defense │ Scoring Engine    │ ABC Adap│ SN59/42 │ Probing │
└───────────────────┴───────────────────┴───────────────────┴───────────────────┴─────────┴─────────┴─────────┘
```

---

## Phase 1: Core Hardware Enclave, StackWarp Hardening, Stwo M31 Substrate & TEE-ORAM (Weeks 1 – 4)

### 1.1 Objective
Establish the hardware-isolated compute boundary in **GCP Confidential Space (AMD SEV-SNP)** with memory-safe **Gramine libOS / MirageOS unikernels**, enforcing SMT disablement and Intel/AMD CET Shadow Stacks (`-fcf-protection=full`) to neutralize StackWarp CVE-2025-29943. Configure hardware root-of-trust attestation using GCP Workload Identity Federation (WIF) and KMS $PCR_0 - PCR_3$ binding, deploy the **Stwo M31 zk-STARK** prover toolchain ($p = 2^{31} - 1$) as the single unified proving substrate (completely deprecating Nexus zkVM v3.0), deploy **TLSNotary 3-party MPC web provenance**, and construct **TEE-ORAM (Path-ORAM / Ring-ORAM inside AMD SEV-SNP enclaves)** query servers replacing legacy homomorphic PIR.

### 1.2 Deliverables
- **D1.1 Confidential Unikernel VM Provisioning & StackWarp Hardening**: Automated Terraform scripts launching GCP `n2d-standard-8` (32 GB) or `n2d-standard-16` (64 GB) Confidential VMs featuring AMD SEV-SNP RAM encryption, SMT disabled (StackWarp CVE-2025-29943 defense), Intel/AMD CET Shadow Stacks enabled (`-fcf-protection=full`), running minimal memory-safe Gramine libOS / MirageOS unikernels with $PCR_0$ image digests.
- **D1.2 GCP WIF, KMS & TEE PCR Attestation Policy**: KMS Key Release Policy configured to release encryption keys only to verified OIDC JWT tokens bearing verified TPM 2.0 / SEV-SNP $PCR_0 - PCR_3$ measurements cryptographically bound to `tee_attestation_hash` ($\text{AttestationHash} = \text{Poseidon}(PCR_0, PCR_1, PCR_2, PCR_3, H(\text{WIF Token}))$).
- **D1.3 Unified Accelerated Stwo M31 zk-STARK Substrate**: Cairo 1.0 AIR contracts compiled over Stwo M31 prime field ($p = 2^{31} - 1$) with felt boolean assertions ($\text{assert witness.correct\_i} \cdot (1 - \text{witness.correct\_i}) == 0$), accelerated via AVX-512 SIMD 32-bit vectorization, achieving sub-second proof generation ($\le 2.0\text{s}$ ceiling, $\approx 0.8\text{--}1.2\text{s}$ target). Legacy Nexus zkVM is completely deprecated and removed.
- **D1.4 TLSNotary MPC Provenance & TEE-ORAM Private RAG Pipeline**: Deployment of 3-party MPC web notarization engine (`tlsn-core`) validating web transcripts without credential exposure, paired with hardware-assisted TEE-ORAM (Path-ORAM / Ring-ORAM inside AMD SEV-SNP) for access-pattern hidden RAG context retrieval ($\le 100\text{ms}$ SLA, $\approx 10\text{--}50\text{ms}$ average). Legacy SealPIR / OnionPIR homomorphic PIR is completely removed.

### 1.3 Phase 1 Acceptance Tests
1. **Unikernel Attestation & SMT Enforcement Test**: Attempt launching an unauthorized container image or enabling SMT on GCP Confidential Space. Confirm GCP KMS denies key release (HTTP 403) and $PCR_0$ validation fails.
2. **Accelerated Stwo M31 Prover SLA Benchmark**: Verify Stwo M31 STARK micro-proof generation inside TEE completes in $\le 2.0\text{s}$ hard SLA ceiling ($\approx 0.8\text{--}1.2\text{s}$ target benchmark) with verification latency $\le 12\text{ms}$.
3. **TLSNotary Handshake & TEE-ORAM Query SLA Verification**: Execute 3-party MPC session notarization ($\le 3.5\text{s}$) and TEE-ORAM vector chunk query ($\le 100\text{ms}$ per 1MB chunk) inside Confidential Space; confirm zero access-pattern leakage and zero raw query vector leakage.

---

## Phase 2: Multi-Agent Engine, Native vLLM MTP / N-gram & Socratic Scaffolding (Weeks 5 – 8)

### 2.1 Objective
Build and deploy the stateful tri-agent Socratic dialogue engine using **LangGraph Core with DeltaChannels ($\ge 1.2$)**, optimized with **Qwen2.5-32B INT4** inside 32GB TEEs (`n2d-standard-8`) leveraging **vLLM Native Multi-Token Prediction (MTP) & N-gram Prompt Lookup Decoding** (`--speculative-model ngram`), backed by a **Redpanda Event Bus** and Redis Async double-buffered critique channels, incorporating the **Lobotomized Turing Novice** reverse-teaching persona.

### 2.2 Deliverables
- **D2.1 LangGraph State Machine & DeltaChannels**: Implement typed state schemas (`TypedDict`) utilizing DeltaChannels for differential state updates $\Delta S_t$ and Redis checkpointers managing cyclic turns between Learner and System 1 Tutor, converting state serialization write overhead from $O(N^2)$ to flat $O(N)$ over 50+ turns.
- **D2.2 vLLM Native MTP / N-gram Decoding & Model Sizing**: System 1 Socratic Tutor powered by Qwen2.5-32B INT4 (~19 GB RAM footprint with ~12–13 GB headroom for KV cache and proof state in 32GB TEEs), executing vLLM native MTP or N-gram prompt lookup decoding (`--speculative-model ngram`), achieving $2.09\times$ speedup and sub-second first-token latency ($t_{\text{first\_token}} \le 1.0\text{s}$) while eliminating the 1B draft model RAM footprint.
- **D2.3 System 2 Director RL & Double-Buffered Red Team**: System 2 POMDP RL Director tracking error rates, latency, hesitation, and Sycophantic Drift Score (SDS), paired with an asynchronous Red Team Adversary operating over Redis double-buffered queues to inject stealth advisory payloads ($\le 300\text{ms}$).
- **D2.4 Lobotomized Turing Novice & Redpanda Logging**: Deploy reverse-teaching Lobotomized Turing Novice LLM persona with configurable stubbornness ($\sigma \in [0.1, 0.9]$) and flawed causal graphs under the Feynman Protocol, backed by Redpanda C++ Kafka event streaming for durable out-of-band telemetry logging.

### 2.3 Phase 2 Acceptance Tests
1. **vLLM MTP / N-gram Latency & Speedup Test**: Benchmark 100 turns of System 1 dialogue. Confirm first-token response latency $t_{\text{first\_token}} \le 1.0\text{s}$, prompt lookup acceptance rate $\alpha \ge 0.75$, and overall speculative speedup $S_{\text{spec}} \ge 2.0\times$.
2. **Qwen2.5-32B INT4 TEE Memory Headroom Test**: Load Qwen2.5-32B INT4 quantized model into 32GB TEE instance (`n2d-standard-8`). Confirm guest RAM weight footprint remains $\approx 19.0\text{ GB}$, preserving $\ge 12.0\text{ GB}$ headroom for KV cache and proof state allocations.
3. **Turing Novice Fallacy Simulation Test**: Engage Lobotomized Turing Novice with flawed mathematical premise. Confirm agent exhibits stubbornness $\sigma = 0.70$ and requires structured multi-step Socratic guidance to resolve misconceptions.

---

## Phase 3: Native Hyperbolic Geometry, Conformal RaBitQ & Curriculum Ingestion (Weeks 9 – 12)

### 3.1 Objective
Construct the continuous ontology store using **HyperspaceDB / HyEm Native Hyperbolic Engine**, construct 3072-bit **Hamming Binary Hyperbolic Embeddings** ($\mathbb{H}_b^n$) with a **Poincaré-to-Euclidean Conformal Scaling Adaptation Layer**, deploy the **Automated PDF-to-Curriculum DAG Parsing Engine**, and establish Epistemic RAG ground-truth citation bounds.

### 3.2 Deliverables
- **D3.1 HyperspaceDB / HyEm Native Hyperbolic Engine**: Provision native Poincaré ball ($\mathbb{B}^n$) and Lorentz model ($\mathbb{L}^n$) vector indexer featuring `ArcSwap` lock-free concurrent reads, Merkle Tree Delta Sync across TEE nodes, and Neo4j Cypher metadata bridge.
- **D3.2 Conformal Scaling Adaptation Layer for RaBitQ Embeddings ($\mathbb{H}_b^n$)**: Implement tangent space logarithmic mapping $\text{Log}_0(u) = \text{artanh}(\|u\|) \frac{u}{\|u\|}$ prior to RaBitQ bitwise quantization, storing 32-bit scalar norms $\|u\|$ alongside binary strings to preserve boundary hierarchy distances, achieving $32\times$ RAM compression (384 bytes/vector) and query latency $\le 15\text{ms}$.
- **D3.3 Automated PDF Curriculum DAG Parsing Engine**: Multimodal PDF parsing service using PyMuPDF and LayoutLMv3, extracting skill nodes, prerequisites, and enforcing topological DAG acyclicity via Kahn's algorithm ($O(V + E)$).
- **D3.4 Epistemic RAG Citation Defense Engine & ZKML STARK Context Integrity Verification**: Namespace-restricted retrieval pipeline enforcing $\ge 98.5\%$ factual grounding and rejecting ungrounded Red Team critique injections.

### 3.3 Phase 3 Acceptance Tests
1. **HyperspaceDB Query SLA & Conformal Recall Benchmark**: Execute 1,000 vector searches in HyperspaceDB $\mathbb{B}^n$ space using Conformal RaBitQ. Confirm average query latency $\le 15.0\text{ms}$ with zero boundary recall distortion relative to raw Float64 Poincaré space.
2. **Hamming Binary Distance Speedup Test**: Compare 3072-bit Hamming distance lookup against Float64 Euclidean distance. Verify $32\times$ memory reduction and $\ge 5.0\times$ speedup using SIMD popcount instructions.
3. **PDF DAG Ingestion & Acyclicity Test**: Process complex 300-page STEM textbook PDF. Verify parsing extracts $\ge 50$ skill nodes, constructs valid prerequisite edges, and passes Kahn acyclicity verification without cycles.

---

## Phase 4: Pedagogical NTKT Fusion, Lock-Free UA-MCTS & Telemetry (Weeks 13 – 16)

### 4.1 Objective
Deploy **Agentic BKT + NTKT Causal Perplexity Fusion**, implement **Lock-Free Asynchronous UA-MCTS Trajectory Search**, integrate **Biometric Hesitation Telemetry Tracking**, and deploy the **Proof of Teaching (PoTI)** evaluator node.

### 4.2 Deliverables
- **D4.1 Agentic BKT + NTKT Causal Perplexity Fusion**: Next Token Knowledge Tracing transformer head (Transcript-Level NTKT active production baseline; live residual stream linear probing DEFERRED to Phase 4/6 experimental optimization watchlist) fused with 3-Agent Verifier BKT (Detect-Verify-Escalate pipeline: procedural, conceptual, logic-graph) to update $\text{Beta}(\alpha, \beta)$ mastery and eliminate Correct Answer Trap (CAT) false alarms.
- **D4.2 Lock-Free Asynchronous UA-MCTS Engine**: Rust-based lock-free MCTS engine utilizing atomic Compare-And-Swap (`CAS`) operations, PUCT selection with token entropy and logit variance regularization ($U(s,a) = Q(s,a) + c_{\text{puct}} P(s,a) \frac{\sqrt{N}}{1+N} + \beta H(p_{\text{tokens}}) + \gamma \sigma^2(\text{logits})$), constrained to $\text{Depth} \le 2, \text{Width} \le 2, T_{\text{timeout}} \le 400\text{ms}$.
- **D4.3 Biometric Hesitation Telemetry Tracker**: Client-side telemetry engine monitoring keystroke dynamics, option hover delays ($t_{\text{hover}}$), and cursor trajectory entropy ($H_{\text{cursor}}$), feeding real-time cognitive friction ($\phi \in [0.45, 0.65]$).
- **D4.4 Proof of Teaching (PoTI) Evaluator Node**: Automated PoT evaluator calculating normalized index ($\text{PoTI} = 0.30 C_k + 0.35 R_k + 0.25 L_k - 0.40 S_k$), requiring $\text{PoTI} \ge 0.85$ for high-tier credential gating.

### 4.3 Phase 4 Acceptance Tests
1. **Agentic BKT CAT False Alarm Elimination Test**: Submit a Tier 2 response with valid mathematical logic but unconventional phrasing. Confirm 3-agent verifier prevents false CAT escalation and correctly updates $\text{Beta}(\alpha, \beta)$ mastery.
2. **Lock-Free UA-MCTS SLA & Threading Test**: Execute 50 concurrent MCTS trajectory searches under heavy load. Verify zero lock contention, execution timeout $\le 400\text{ms}$, and total turn SLA $\le 1.8\text{s}$.
3. **Hesitation Telemetry Friction Calibration Test**: Simulate user response with elevated hover delay ($t_{\text{hover}} > 2500\text{ms}$) and high cursor entropy. Confirm Director agent adjusts friction $\phi$ down to optimal zone ($0.45 - 0.65$).

---

## Phase 5: Credential Envelope, Identity Federation & DPI Webhook Integration (Weeks 17 – 20)

### 5.1 Objective
Deploy **W3C Verifiable Credentials / Open Badges 3.0** payload engine, integrate **Open Campus ID DID Federation**, launch **DigiLocker API Setu Gateway for 700M+ Users & University ABC Adapters**, and setup **Gitcoin / Human Passport Sybil Gateway**.

### 5.2 Deliverables
- **D5.1 W3C VC / Open Badges 3.0 Payload Engine**: JSON-LD payload generator wrapping Stwo M31 STARK proofs $\pi$, TEE `tee_attestation_hash`, and skill metadata into compliant W3C VC v2.0 / OB3.0 schemas.
- **D5.2 Open Campus ID DID Federation Gateway**: Cross-resolution identity bridge supporting `did:key`, `did:polygon`, and `did:ocid` for Web3 identity verification and wallet portability.
- **D5.3 DigiLocker API Setu Gateway (700M+ Users) & University ABC Adapters**: Microservice pushing verified W3C credentials to 12-digit student APAAR accounts across **700M+ registered DigiLocker users** via HMAC-SHA256 authenticated async webhook callbacks (`/api/v1/digilocker/callback`). B2B University Accreditation Adapters enable formal Academic Bank of Credits (ABC) credit conversion under UGC regulations.
- **D5.4 Human Passport Sybil Gateway & Employer Web2.5 API**: REST client enforcing Unique Humanity Score ($\text{Score} \ge 20.0$ with 24h Redis fallback caching) to sandbox bot trajectories, paired with recruiter Web2.5 fiat APIs and GraphQL endpoints ($t_{\text{query}} \le 150\text{ms}$).

### 5.3 Phase 5 Acceptance Tests
1. **W3C VC / OB3.0 JSON-LD Compliance Test**: Validate generated credential payload against official W3C JSON-LD schema validator. Confirm $100\%$ schema compliance and zero validation errors.
2. **DigiLocker Async Webhook Transmission Test**: Transmit credential request with 12-digit APAAR ID to API Setu test endpoint. Confirm immediate HTTP 202 receipt and HMAC-SHA256 authenticated callback processing within $\le 200\text{ms}$.
3. **Human Passport Sybil Isolation Test**: Submit interaction session from account with Passport score $= 14.2$ ($< 20.0$). Verify session completes in sandbox but updates are excluded from global RL policy gradients.

---

## Phase 6: Decentralized Compute (SN59/SN42), RepOps PoL, Escrows & Web2.5 Monetization (Weeks 21 – 24)

### 6.1 Objective
Deploy **Gensyn Verde RepOps Proof-of-Learning ($\text{PoL}$)** ($d_{\text{grad}} \le 10^{-5}$), implement **Cross-Chain Employer Escrows**, deploy **Skill Knowledge Provider (SKP) Tokenization** with automated $3.0\%$ buyback/burn, and launch **Bittensor Subnet 59 (Agent Arena)** and **Subnet 42 (Masa Web Scraping)** integrations.

### 6.2 Deliverables
- **D6.1 Gensyn Verde RepOps Proof-of-Learning ($\text{PoL}$) Verification**: Cryptographic gradient verification engine checking model updates against reference checkpoints using RepOps bitwise execution wrappers ($d_{\text{grad}} = \|\nabla \mathcal{L}_{\text{submitted}} - \nabla \mathcal{L}_{\text{verified}}\|_2 \le 10^{-5}$).
- **D6.2 Cross-Chain Employer Escrow Vaults**: Smart contract suite on EVM (`EmployerEscrowVault.sol` on Polygon/Ethereum), Solana (Anchor Rust), and Aptos (Move) holding job bounties that release funds automatically upon candidate W3C VC verification.
- **D6.3 Skill Knowledge Provider (SKP) Tokenization & Protocol Value Capture**: ERC-1155 / Solana NFT staking protocol allowing educators to tokenize curricula ($10,000\text{ TOKENS}$) and stream $3.0\%$ protocol micro-royalties ($\gamma_{\text{skp}} = 3.0\%$) on verified proof completions funded by Web2.5 fiat Stripe billing APIs.
- **D6.4 Bittensor Subnet 59 (Agent Arena) & Subnet 42 Integrations (NTKT Residual Stream Linear Probing DEFERRED to Phase 4/Phase 6 Watchlist)**: Decentralized worker integration routing competitive agent evaluation and RL policy evolution to Bittensor Subnet 59, and real-time web/social data scraping to Subnet 42. Live NTKT residual stream linear probing inside TEE remains DEFERRED to the Phase 4/Phase 6 experimental optimization watchlist (retaining transcript-level NTKT baseline in production).

### 6.3 Phase 6 Acceptance Tests
1. **Gensyn RepOps PoL Gradient Fraud Detection Test**: Submit tampered gradient update with $d_{\text{grad}} = 2.4 \cdot 10^{-4} > 10^{-5}$. Confirm RepOps PoL verifier rejects update and slashes worker node stake.
2. **Cross-Chain Escrow Settlement Test**: Trigger job bounty release on Polygon and Solana testnets using valid candidate W3C VC payload. Verify funds transfer to candidate wallet in $\le 5.0\text{s}$.
3. **SKP Micro-Royalty Streaming Test**: Complete Stwo M31 STARK proof for skill node linked to SKP curriculum. Confirm $3.0\%$ royalty automatically streams to creator contract address via Stripe fiat value capture.

---

## Phase 7: Learner Data DAO, Privacy Probing, Ambient UX & 5-Tier Testing (Weeks 25 – 28)

### 7.1 Objective
Launch **Learner Data DAO**, deploy **Ambient Browser UX Decay Extension**, execute **Federated Learning Misconception Clustering**, deploy **FHE Linear Probing Engine**, and finalize the **Dual-Track 5-Tier Testing Framework**.

### 7.2 Deliverables
- **D7.1 Learner Data DAO Telemetry Pooling & Dividends**: Decentralized data governance protocol where learners pool anonymized TEE interaction telemetry and receive data yield dividends funded by corporate API licensing.
- **D7.2 Ambient Browser Decay UX Extension**: Browser extension tracking memory decay curve $M(t) = M_0 \cdot \exp\left(-\left(\frac{\Delta t}{S \cdot D \cdot R}\right)^\alpha\right)$ and launching non-intrusive 15s Socratic pop-quiz micro-interventions when $M(t) < 0.50 \cdot M_0$.
- **D7.3 Federated Misconception FL with Differential Privacy**: Distributed FL pipeline using Secure Aggregation (SecAgg) and Differential Privacy $(\epsilon, \delta)$ to discover global misconception clusters across TEE enclaves without raw text exposure.
- **D7.4 FHE Linear Activation Probing & 5-Tier Testing Execution**: TFHE / Concrete framework executing homomorphic matrix dot products over encrypted hidden state vectors to extract confidence scores ($\le 150\text{ms}$), coupled with full execution of the Dual-Track 5-Tier Testing Framework (Tiers 1–4 Opaque-box requirements, Tier 5 White-box adversarial ZKP soundness, StackWarp SMT injection, and prompt injection).

### 7.3 Phase 7 Acceptance Tests
1. **Learner Data DAO Dividend Distribution Test**: Simulate 1,000 anonymized telemetry uploads to Data DAO. Verify corporate query fee is proportionally distributed to participant wallets.
2. **Ambient UX Micro-Intervention Trigger Test**: Set learner skill node decay to $M(t) = 0.48 \cdot M_0$. Confirm browser extension displays Socratic micro-quiz overlay within 5 seconds of active browsing.
3. **Dual-Track 5-Tier Test Suite Pass**: Execute 100% of test cases in Tiers 1–4 (unit, event bus, DPI sandbox, load) and Tier 5 (Stwo M31 felt range checks, StackWarp SMT injection, agent sycophancy). Confirm $100\%$ pass rate.

---
*End of Roadmap.md v1.7.0*
