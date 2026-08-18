# Product Requirements Document (PRD) v2.0

# Project Title: Self-Sovereign Socratic Engine & Human Capital Verification System

**Document Version**: 2.0.0  
**Date**: 2026-08-08  
**Status**: Approved Production Specification (v2.0 Architecture)  
**Target Infrastructure**: Decoupled Compute Architecture — Standard Cloud GPU Cluster (NVIDIA L4 / A10G / A100 / H100) for V1 LLM Inference & Dedicated Hardware TEE (GCP Confidential Space / AMD SEV-SNP with Gramine Unikernels) for Capability Evidence Attestation and Credential Signing  
**Experimental Track**: NVIDIA H100 Confidential Computing (CC) Mode for Direct GPU Enclave Inference  
**Core Orchestration**: LangGraph Stateful Cyclic Framework (Standard Checkpointing & Channel Reducers) with Lock-Free Asynchronous UA-MCTS & Redpanda Event Streaming  
**Vector Indexing**: Milvus Vector Database + Hyperbolic Tangent Space Projection Layer ($\text{Log}_0$ Mapping)  
**Cognitive Knowledge Tracing**: pyKT Framework (BKT / DKT / AKT) for Primary Competence & Evidence Tracking across 7 Evidence Vectors + NTKT Scoped Narrowly for Sycophantic Drift Detection  
**Cryptographic Proving Substrate**: StarkWare Stwo M31 Circle STARK Prover ($p = 2^{31} - 1$) with Hardware TEE PCR0 Binding, W3C VC / Open Badges 3.0 Envelopes packaging Living Evidence Graph Subgraphs  
**Identity & Billing**: Standard OAuth 2.0 & DigiLocker DPI Federation; Stripe-Only Fiat Monetization (Zero Blockchain in V1 Core)  
**Client Delivery**: Offline-First Progressive Web App (PWA) under a strict 256 kbps Bandwidth Budget  

---

## 1. Executive Summary & Product Vision

### 1.1 Product Vision
The Platform is an **omnivorous, self-sovereign, lifelong Socratic engine and verification platform for human capability**. It transforms human learning from static credentialing (degrees, static certificates, passive video courses) into a dynamic, mathematically verifiable protocol of active cognitive friction, continuous evaluation, and un-gameable demonstrated competence across living capability evidence graphs.

We explicitly recognize that internal mental "knowledge" or "mastery" is fundamentally unobservable. Instead, the platform measures, attests, and surfaces empirical behavioral evidence accumulated across the **7 Evidence Vectors**: questioning ($v_1$), application ($v_2$), transfer ($v_3$), explanation ($v_4$), failure struggle ($v_5$), recovery ($v_6$), and temporal retention ($v_7$).

The system ingests arbitrary human knowledge—curricula, textbook PDFs, technical documentation, code repositories, research papers, and domain video transcripts—and maps them into a continuous vector space indexed via **Milvus** with a **Hyperbolic Tangent Space Projection Layer ($\text{Log}_0$ mapping)** alongside explicit graph dependencies. As a learner engages with the platform through turn-based Socratic sparring, the system calculates cognitive friction, evaluates internal logical consistency, and issues cryptographically sealed **Atomic Capability Evidence Records** generated inside **GCP Confidential Space** hardware TEE enclaves.

These capability evidence records are packaged into **W3C Verifiable Credentials (VC) / Open Badges 3.0 (OB3.0)** JSON-LD envelopes, prioritizing post-quantum cryptographic security, zero trusted setup ceremonies, felt boolean constraint safety, hardware TEE attestation binding, and sub-second proving performance. Learners retain absolute self-sovereign ownership over their private interaction telemetry while selectively unlocking verified **Evidence-Backed Capability Profiles** (subgraphs of their living evidence graph) to prospective recruiters, institutions, and national digital public infrastructure (**DigiLocker API Setu** for **700M+ registered users** with **Academic Bank of Credits [ABC]** credit adapters).

### 1.2 Core Pillars & Architectural Decisions (v2.0 Overhaul)
1. **Decoupled TEE / Standard GPU Architecture**: Standard cloud GPUs (NVIDIA L4 / A10G / A100 / H100) handle real-time V1 LLM inference (System 1 Socratic Tutor and System 2 UA-MCTS trajectory evaluation), delivering ultra-fast streaming responses ($t_{\text{first\_token}} \le 750\text{ms}$ streaming target, total turn SLA $\le 1200\text{ms}$ target / $1800\text{ms}$ ceiling). Hardware TEE enclaves (**GCP Confidential Space** running **Gramine / MirageOS Memory-Safe Unikernels** under AMD SEV-SNP) are decoupled and invoked asynchronously **only** for proof generation (Stwo M31 STARK prover) and credential signing. NVIDIA H100 Confidential Computing mode is documented as an experimental track for future unified enclave execution.
2. **Pure Web2 Enterprise Identity & Fiat Billing (V1 Core)**: V1 identity relies exclusively on **Standard OAuth 2.0** (Google, GitHub, Enterprise SSO) and national DPI federation (**DigiLocker API Setu** for 700M+ users). Monetization is strictly **Stripe-based fiat subscription and usage billing** (Free, Pro, Employer Semantic Capability Query API). All Web3, tokens, smart contracts, and decentralized protocol concepts are strictly segregated into the **V2 / Future Work Appendix**.
3. **Milvus + Hyperbolic Projection Layer**: Vector retrieval replaces proprietary storage engines with **Milvus**, augmented by a mathematical **Hyperbolic Tangent Space Projection Layer ($\text{Log}_0$ tangent space mapping)** and 32-bit scalar norm storage. This preserves tree-like hierarchical semantic distances while leveraging battle-tested, high-throughput Milvus vector indexing (HNSW / IVF_FLAT).
4. **pyKT Competence Signal & Multi-Vector Evidence Tracking**: Cognitive state estimation is anchored by **pyKT** (incorporating Bayesian Knowledge Tracing [BKT], Deep Knowledge Tracing [DKT], and Attentive Knowledge Tracing [AKT]) as the primary capability signal measuring evidence across the 7 Evidence Vectors, backed by established benchmark citations (ASSISTments, EdNet, Algebra2005). **Next Token Knowledge Tracing (NTKT)** is scoped narrowly to out-of-band evaluation of student dialogue perplexity to derive the **Sycophantic Drift Score ($\text{SDS}_t$)**.
5. **Stateful Multi-Agent Scaffolding & Lock-Free Async UA-MCTS**: Dialogue flow is governed by **LangGraph with Standard Checkpointing ($O(N)$ differential state serialization via channel reducers over 50+ turns)** and **Redpanda Event Streaming**, orchestrating an empathetic System 1 Socratic Tutor powered by **Qwen2.5-32B INT4 / 70B AWQ** on standard GPUs, a System 2 Reinforcement Learning Director with **Lock-Free Asynchronous UA-MCTS trajectory planning** ($\text{Depth} \le 2, \text{Width} \le 2, T \le 230\text{ms}$), and an out-of-band Red Team Adversary.
6. **Demonstrated Transfer via Feynman Protocol (Lobotomized Turing Novice)**: The ultimate credential gate requires learners to reverse-teach concepts to a simulated "Lobotomized Turing Novice" LLM persona under the **Feynman Protocol**, generating quantitative evidence for **Evidence Vector $v_4$ (Explanation)** and **Evidence Vector $v_3$ (Transfer)**. The node transitions to **Demonstrated Competence** when normalized **Proof of Teaching Insight ($\text{PoTI}$) $\ge 0.85$** and multi-vector thresholds are met, wrapped in standardized W3C VC / OB3.0 capability profiles. Additionally, learners can voluntarily initiate timed reflection sessions ($30\text{s}\text{--}300\text{s}$) to practice reverse-teaching and accelerate memory stability recalibration.
7. **Unified Quantum-Resistant Stwo M31 STARK Proving**: All zero-knowledge micro-proofs are generated using the **Stwo M31 STARK Prover** ($p = 2^{31} - 1$) running inside AMD SEV-SNP TEE enclaves for sub-second felt range proofs ($\le 1.5\text{s}$ target, $\le 2.0\text{s}$ ceiling), binding hardware TPM $PCR_0$ attestation directly into public inputs.
8. **Temporal Memory Decay & Dual-Tier Recalibration UX**: Demonstrated competence decays dynamically according to **Evidence Vector $v_7$ (Time)** via a modified Ebbinghaus curve $v_7(t) = \exp\left(-\left(\frac{\Delta t}{S \cdot D \cdot R}\right)^\alpha\right)$. The platform provides dual-tier recall interventions: (a) *Passive Ambient Pop-Quizzes* automatically triggered when $v_7(t) < 0.50$, and (b) *Explicit Timed-Feynman Reflection Sessions* voluntarily triggered by learners on-demand to reinforce decaying concepts under time constraints ($30\text{s}\text{--}300\text{s}$). Explicit sessions log distinct telemetry metrics (`source: "explicit_timed_feynman"`) and provide accelerated stability boosts ($S_{k+1}$), while prerequisite gating ($\theta_{\text{prereq}} = 0.30$) locks advanced pathways until refreshed.
9. **Single Adaptive PWA & Dual-Tier UX**: The front-end is engineered as a unified offline-first Progressive Web App (PWA) with dynamic code-splitting. It adaptively serves an ultra-lean Mobile Lite tier ($\le 150\text{ KB}$ initial JS) for 256 kbps low-bandwidth environments, while lazily loading a rich WebGL/Three.js Desktop Studio chunk ($\sim 1.2\text{ MB}$) for high-speed connections. Both tiers share a unified IndexedDB local DAG store and Protobuf delta synchronization engine.
10. **Symbolic Math Verification Engine**: STEM step evaluation is deterministically validated by external Computer Algebra System (CAS) Oracles (SymPy, Lean 4, Wolfram Engine) to score **Evidence Vector $v_2$ (Application)** and eliminate LLM arithmetic and algebraic step hallucinations ([`docs/math_verification.md`](docs/math_verification.md)).
11. **DPDP-Compliant Consent Architecture**: Statutory compliance with India's Digital Personal Data Protection (DPDP) Act 2023, enforcing Section 9 Verifiable Parental Consent (VPC) for minor learners ($<18$), 22 Scheduled Language notice engine, zero-targeting telemetry suppression, and 1-click revocation ([`docs/consent_architecture.md`](docs/consent_architecture.md)).
12. **Efficacy Study Protocol**: Small-N ($N=40$) randomized controlled trial (RCT) research framework adapted from SRI International to evaluate demonstrated competence gains, learning velocity, metacognitive calibration error, and multi-vector evidence growth ([`docs/efficacy_study_protocol.md`](docs/efficacy_study_protocol.md)).

---

## 2. Target User Personas & User Stories

### 2.1 Persona 1: The Lifelong Learner ("Alex")
- **Profile**: Mid-career software engineer or self-directed scholar seeking demonstrated competence in advanced distributed systems, quantum computing, and AI architecture.
- **Pain Points**: Traditional credentials are static and easily spoofed; online courses lack cognitive friction; automated platforms spam toxic gamification streaks; spotty mobile connections degrade interactive learning.
- **Goals**: Obtain un-gameable, cryptographically verifiable capability evidence chains exported as evidence-backed capability profiles; retain absolute privacy over raw learning history; maintain active recall through ambient micro-friction; operate seamlessly over low-bandwidth / offline connections.
- **Key Interactions**: Socratic dialogue sessions streaming under 750ms ($t_{\text{first\_token}} \le 750\text{ms}$) via standard GPUs, offline PWA study mode with background sync, Feynman reverse-teaching simulations against Lobotomized Turing Novices, managing W3C VC capability profile exports, linking DigiLocker account.

### 2.2 Persona 2: The Enterprise Recruiter / Technical Hiring Manager ("Elena")
- **Profile**: Technical Talent Partner or VP of Engineering hiring for mission-critical engineering roles.
- **Pain Points**: Resumes are fabricated; standard coding tests are easily gamed using LLMs; traditional degrees do not guarantee active ability.
- **Goals**: Execute semantic capability queries over candidate living evidence graphs; verify active un-decayed demonstrated competence across the 7 evidence vectors; inspect mathematically sound STARK attestations bound to hardware TEE attestation.
- **Key Interactions**: Submitting natural language capability queries, filtering by evidence vectors ($v_1..v_7$), inspecting attested capability subgraphs, validating W3C VC / OB3.0 JSON-LD payloads, managing Stripe subscription tier.

### 2.3 Persona 3: The System Educator / Content Curator ("Dr. Marcus")
- **Profile**: Academic professor or open-source domain expert authoring cutting-edge curricula.
- **Pain Points**: Manual syllabus updating is slow; educational materials become obsolete quickly; no automated way to index new content or map verified demonstrated competence to national credit frameworks (Academic Bank of Credits).
- **Goals**: Ingest raw textbook PDFs and course materials into the automated PDF-to-Curriculum DAG parsing engine; set ground-truth boundaries for RAG filtering; map verified capability nodes to official credit units via DigiLocker API Setu and university accreditation adapters.
- **Key Interactions**: Ingesting PDF/Markdown sources, reviewing domain node clustering in Milvus, defining APAAR credit mappings, inspecting misconception maps via pyKT analytics.

### 2.4 Persona 4: The Human Domain Expert / SME Evaluator ("Sophia")
- **Profile**: Verified Subject Matter Expert (SME) participating in dispute resolution and edge-case evaluation.
- **Pain Points**: AI evaluators can occasionally fail on subtle, bleeding-edge domain nuances or novel edge cases.
- **Goals**: Resolve escalated evaluation disputes between learners and the Red Team Agent on a secure SME board; review failure-mode alerts (reward hacking, sycophancy, Turing Novice drift); provide blinded, high-trust peer reviews.
- **Key Interactions**: Enterprise OAuth login, accessing the SME Dispute Board, reviewing anonymized interaction transcripts and frozen RAG context, casting consensus votes on dispute outcomes.

### 2.5 User Stories Matrix (v2.0)
| ID | User Persona | User Story | Acceptance Criteria |
| :--- | :--- | :--- | :--- |
| **US-01** | Alex (Learner) | As a learner, I want interactive Socratic responses to stream in under 750ms so that conversation feels natural. | Standard GPU inference achieves first-token latency $t_{\text{first\_token}} \le 750\text{ms}$ via vLLM execution over Qwen2.5-32B/70B INT4 AWQ. |
| **US-02** | Alex (Learner) | As a learner, I want my capability attestations generated securely in a TEE without slowing down my chat turns. | Proof generation executed asynchronously in decoupled AMD SEV-SNP TEE enclave using Stwo M31 STARKs without blocking GPU chat loop. |
| **US-03** | Alex (Learner) | As a learner, I want the PWA to work offline or on 256 kbps connections so that I can learn anywhere. | Service Worker caches state in IndexedDB; turn payloads compress to $\le 2\text{KB}$; delta sync executes upon reconnect. |
| **US-03b** | Alex (Learner) | As a learner on a slow connection, I want the system to gracefully degrade to Lite mode so I am not blocked by heavy animations. | NetworkInformation API automatically falls back to Lite tier ($\le 150\text{ KB}$) and disables WebGL/Framer Motion. |
| **US-04** | Alex (Learner) | As a learner, I want my verified capability profiles pushed directly to my national DigiLocker account. | DigiLocker API Setu HMAC-SHA256 async webhook pushes credential payload with 12-digit APAAR ID and STARK proof hash. |
| **US-05** | Elena (Recruiter) | As a recruiter, I want to execute semantic capability queries over candidate living evidence graphs via a Stripe-billed API without dealing with Web3 wallets. | Enterprise API executes natural language queries and vector filtering over candidate living evidence graph subgraphs and validates W3C VC JSON-LD payloads via standard REST/GraphQL endpoints backed by Stripe billing. |
| **US-06** | Dr. Marcus (Curator)| As an educator, I want to upload a textbook PDF and automatically generate a skill DAG in Milvus. | PDF parser extracts concepts, builds acyclic DAG via Kahn's algorithm, and indexes vectors into Milvus via $\text{Log}_0$ hyperbolic projection. |
| **US-07** | Alex (Learner) | As a learner, I want my capability state and demonstrated competence tracked accurately using established knowledge tracing models. | pyKT engine computes BKT/DKT/AKT competence probability distributions from turn telemetry across the 7 Evidence Vectors. |
| **US-08** | Sophia (SME) | As an SME, I want to review dialogue turns flagged for sycophancy or model drift. | Red Team flags turns where Sycophantic Drift Score $\text{SDS}_t > 0.65$; audit interface displays anonymized RAG context for SME review. |

---

## 3. System SLAs & Non-Functional Requirements (v2.0 Decoupled Specs)

### 3.1 Service Level Agreements (SLAs)
| SLA ID | Subsystem Component | Target SLA / Metric | Hard Ceiling / Invalidation Condition |
| :--- | :--- | :--- | :--- |
| **SLA-01** | **Standard GPU LLM Streaming Latency** | $t_{\text{first\_token}} \le 750\text{ms}$ streaming target (NVIDIA L4 / A10G / A100 / H100) | $> 1160 \text{ milliseconds}$ |
| **SLA-02** | **Overall Dialogue Turn SLA** | $\le 1200\text{ms}$ total turn duration (GPU + LangGraph state update) | $> 1800 \text{ milliseconds}$ |
| **SLA-03** | **Decoupled TEE Proof Generation** | $\le 1.5 \text{ seconds}$ async proving (Stwo M31 inside SEV-SNP) | $> 3.0 \text{ seconds}$ (asynchronous background task) |
| **SLA-04** | **Stwo M31 Verification Latency** | $\le 10.0 \text{ milliseconds}$ | $> 25.0 \text{ milliseconds}$ |
| **SLA-05** | **Milvus Vector Query SLA** | $\le 15.0 \text{ milliseconds}$ per query ($\text{Log}_0$ projection + HNSW index) | $> 45.0 \text{ milliseconds}$ |
| **SLA-06** | **pyKT Knowledge Tracing Update** | $\le 20.0 \text{ milliseconds}$ per turn state update | $> 50.0 \text{ milliseconds}$ |
| **SLA-07** | **NTKT Sycophantic Drift Evaluation**| $\le 100.0 \text{ milliseconds}$ (out-of-band async worker) | $> 300.0 \text{ milliseconds}$ |
| **SLA-08** | **Asymmetric PWA Asset Budget** | Mobile shell $\le 150\text{ KB}$ (gzip); Desktop Studio lazy-chunk $\le 1.2\text{ MB}$; Turn payload $\le 1.2\text{ KB}$ (Protobuf). | $> 300\text{ KB}$ initial Mobile bundle size. |
| **SLA-09** | **PWA Offline Sync Resolution** | $\le 2.0 \text{ seconds}$ post-reconnect batch sync | $> 5.0 \text{ seconds}$ |
| **SLA-10** | **DigiLocker API Setu Webhook SLA** | Async Webhook Receipt $\le 200\text{ms}$ (HTTP 202 acknowledgment) | $> 1000.0 \text{ milliseconds}$ |
| **SLA-11** | **UA-MCTS Trajectory Execution** | $\le 230.0 \text{ milliseconds}$ execution timeout ($\text{Depth} \le 2, \text{Width} \le 2$) | $> 500.0 \text{ milliseconds}$ |
| **SLA-12** | **W3C VC Payload Validation** | $\le 5.0 \text{ milliseconds}$ | $> 15.0 \text{ milliseconds}$ |

### 3.2 Security, Privacy & Reliability Requirements
1. **Decoupled Confidential Proving**: Raw cognitive telemetry evaluated for official credential issuance MUST be cryptographically proved inside the hardware-isolated AMD SEV-SNP TEE enclave using Stwo M31 STARKs. Raw dialogue streams on standard GPUs operate over encrypted TLS channels without persistent telemetry logging.
2. **StackWarp Security Hardening**: TEE enclaves enforce SMT disablement (`SMT = 0`), Intel/AMD CET Shadow Stacks (`-fcf-protection=full`), and TPM $PCR_0$ attestation quote verification to neutralize speculative execution vulnerabilities (CVE-2025-29943).
3. **Felt Boolean Constraint Safety**: Cairo 1.0 STARK circuits must assert $100\%$ felt boolean range bounds ($\text{assert witness.correct\_i} \cdot (1 - \text{witness.correct\_i}) == 0$) to eliminate unconstrained witness exploits.
4. **Model Independence & Non-Self-Grading**: System 1 (Socratic Dialogue) and System 2 / pyKT evaluation models MUST execute on isolated model weights to prevent self-grading bias.
5. **Stripe Billing Security & Data Protection**: Payment card details are handled strictly via Stripe Elements / SDKs (PCI-DSS Level 1 compliant). User account credentials and PII comply with GDPR and DPDP Act 2023.

---

## 4. Feature Requirements (F1 – F19)

### Feature 1 (F1): Decoupled TEE / Standard GPU Architecture & Stwo M31 Proving
- **F1.1 Standard GPU Inference Pool**: System 1 Socratic Tutor and System 2 UA-MCTS trajectory evaluation execute on standard cloud GPU instances (NVIDIA L4 / A10G / A100 / H100), delivering ultra-fast streaming responses ($t_{\text{first\_token}} \le 200\text{ms}\text{--}500\text{ms}$).
- **F1.2 Decoupled AMD SEV-SNP Proving Enclave**: Hardware TEE enclaves (**GCP Confidential Space** `n2d-standard-8` AMD SEV-SNP instances) running **Gramine libOS / MirageOS Memory-Safe Unikernels** are invoked asynchronously *only* when a learner reaches a proof generation threshold (e.g. pyKT competence probability $P(L_k) \ge 0.85$ and multi-vector evidence thresholds satisfied or Feynman protocol completion). SMT is disabled (`SMT = 0`) and CET Shadow Stacks are enabled (`-fcf-protection=full`).
- **F1.3 Unified Cairo 1.0 Stwo M31 STARK Prover**: All micro-proofs are generated using the **StarkWare Stwo Prover over Mersenne 31 ($p = 2^{31} - 1$)**. The Cairo circuit explicitly asserts felt boolean range bounds ($\text{assert witness.correct\_i} \cdot (1 - \text{witness.correct\_i}) == 0$) and binds `tee_attestation_hash` ($\text{Poseidon}(PCR_0, PCR_1, PCR_2, PCR_3, H(\text{WIF}))$) as a public input.
- **F1.4 Experimental Track: NVIDIA H100 Confidential Computing**: Documented as an experimental track for future iterations. When H100 CC driver stability and APM enclave tooling mature, System 1 LLM inference will optionally migrate into H100 GPU TEE enclaves.

### Feature 2 (F2): Multi-Agent Socratic Engine & LangGraph State Management
- **F2.1 LangGraph State Machine & Checkpointing**: Dialogue flow is managed by a stateful cyclic LangGraph structure utilizing standard LangGraph channel reducers (`typing.Annotated[Sequence[BaseMessage], add_messages]`) and AsyncRedisSaver checkpointers for differential state updates $\Delta S_t$, maintaining typed state schemas (`TypedDict`) and Redis checkpointers to bound state serialization to $O(N)$ over 50+ turns.
- **F2.2 System 1 Socratic Tutor**: Empathetic LLM agent enforcing cognitive friction ($\phi \in [0.45, 0.65]$). Operates on standard GPUs with vLLM speculative execution over Qwen2.5-32B INT4 or 70B AWQ models.
- **F2.3 System 2 Director RL Agent & POMDP Tracking**: POMDP policy engine evaluating a composite state vector ($S_t = [\mathbf{v}_{\text{competence}}, \mathbf{e}_{\text{vector\_state}}, \mathbf{v}_{\text{misconception}}, \text{ErrorRate}_t, \text{Latency}_t, \text{Hesitation}_t, \text{Calibration}_t, \mathbf{v}_{\text{motivation}}]$) with **Lock-Free Asynchronous UA-MCTS** rollout planning ($\text{Depth} \le 2, \text{Width} \le 2, T \le 230\text{ms}$, empirically verified at $10.59\text{ms}$ mean latency and 100% SLA compliance in `docs/research/mcts_benchmark_report.md`).
- **F2.4 Asynchronous Red Team Adversary**: Background critic running out-of-band over **Redpanda Event Bus** and async Redis channels, utilizing a double-buffered queue in LangGraph. Red Team critiques from turn $t-1$ constrain turn $t$ without blocking System 1 streaming SLA ($\le 500\text{ms}$).

### Feature 3 (F3): Milvus Vector Database & Hyperbolic Tangent Space Projection Layer
- **F3.1 Milvus Vector Database Integration**: Knowledge base vector storage and retrieval are managed by **Milvus**, providing enterprise-grade vector indexing (HNSW, IVF_FLAT) with sub-15ms query execution.
- **F3.2 Hyperbolic Tangent Space Projection Layer ($\text{Log}_0$ Mapping)**: Concept embeddings residing in Poincaré ball space $\mathbb{B}^n$ are projected into tangent Euclidean space using logarithmic mapping prior to Milvus ingestion:  
  $$\text{Log}_0(\mathbf{u}) = \text{artanh}(\|\mathbf{u}\|) \frac{\mathbf{u}}{\|\mathbf{u}\|}, \quad \|\mathbf{u}\| < 1$$  
  The 32-bit scalar norm $\|\mathbf{u}\|$ is stored as a separate scalar field in Milvus.
- **F3.3 Hierarchical Vector Retrieval**: Nearest-neighbor search computes tangent distance in Milvus and reconstructs hyperbolic distance via stored norms, maintaining strict tree-like domain hierarchy without requiring proprietary hyperbolic vector engines in V1.

### Feature 4 (F4): pyKT Capability & Evidence Engine & Scoped NTKT
- **F4.1 pyKT Capability & Evidence Engine (Primary Signal)**: Primary student competence tracking is powered by **pyKT**, implementing Bayesian Knowledge Tracing (BKT), Deep Knowledge Tracing (DKT), and Attentive Knowledge Tracing (AKT) to estimate competence probabilities $P(L_k)$ across the 7 Evidence Vectors. Benchmark citations:
  - *ASSISTments2009*: AKT achieves AUC $0.831$ (vs DKT $0.738$, BKT $0.672$).
  - *ASSISTments2015*: AKT achieves AUC $0.792$ (vs DKT $0.725$).
  - *Algebra2005*: AKT achieves AUC $0.844$.
  - *EdNet KT1*: AKT achieves AUC $0.771$.
- **F4.2 Narrowly Scoped NTKT for Sycophantic Drift**: Next Token Knowledge Tracing (NTKT) is scoped exclusively to out-of-band evaluation of student dialogue perplexity $\text{PPL}(\mathbf{T})$. Derived perplexity signals feed into the **Sycophantic Drift Score ($\text{SDS}_t$)**:  
  $$\text{SDS}_t = \sigma\left( w_1 \cdot (\text{PPL}(\mathbf{T}_t) - \text{PPL}_{\text{baseline}}) + w_2 \cdot \Delta \text{Agreement}_t - w_3 \cdot \phi_t \right)$$  
  When $\text{SDS}_t > 0.65$, System 2 steps back Socratic difficulty to prevent sycophantic convergence.

### Feature 5 (F5): Socratic Deflection & Lobotomized Turing Novice
- **F5.1 Socratic Deflection Engine**: Constructs a Directed Acyclic Graph ($\mathcal{G}_{\text{learner}}$) of user assertions, testing internal logical consistency rather than external empirical truth.
- **F5.2 Lobotomized Turing Novice Simulation**: Socratic Feynman adversary persona configured with specific cognitive fallacies and logit bias tables suppressing helpfulness leakage. Reasoning depth constrained to $\le 2$ with stubbornness $\sigma \in [0.1, 0.9]$.
- **F5.3 Proof of Teaching Insight ($\text{PoTI}$)**: Evaluator nodes score **Evidence Vector $v_4$ (Explanation)** and **Evidence Vector $v_3$ (Transfer)** across diagnostic clarity ($C_k$), conceptual repair ($R_k$), logical consistency ($L_k$), and sycophancy penalty ($S_k$):  
  $$\text{PoTI} = \text{clip}\left( 0.30 C_k + 0.35 R_k + 0.25 L_k - 0.40 S_k, 0, 1 \right)$$  
  When normalized $\text{PoTI} \ge 0.85$ and multi-vector criteria are met, an attested Stwo M31 STARK capability record is triggered inside the TEE enclave.

### Feature 6 (F6): Cryptographic Half-Life & Temporal Memory Decay
- **F6.1 Parametric Ebbinghaus Decay Function**: Demonstrated competence decays dynamically over elapsed time $\Delta t$ according to **Evidence Vector $v_7$ (Time)**:  
  $$v_7(t) = \exp\left( -\left( \frac{\Delta t}{S \cdot D \cdot R} \right)^\alpha \right)$$
- **F6.2 Dual-Track Intervention & Recalibration Engine**:
  - *Passive Recalibration*: Warning card rendered at $v_7(t) < 0.75$; 15-second ambient pop-quiz triggered at $v_7(t) < 0.50$; prerequisite nodes locked at $v_7(t) < 0.30$.
  - *Explicit Timed-Feynman Mode*: Learner-initiated timed reflection ($30\text{s}\text{--}300\text{s}$, default $120\text{s}$) allowing voluntary reverse-teaching of any active or decaying concept. Emits distinct telemetry payload `telemetry_source: "explicit_timed_feynman"` and yields exponential stability recalibration upon $\text{PoTI} \ge 0.85$.

### Feature 7 (F7): Feynman Protocol & Demonstrated Competence Gate Execution
- **F7.1 Asynchronous Reverse-Teaching**: Learners demonstrate conceptual competence and cross-domain transfer by guiding the Lobotomized Turing Novice to conceptual epiphany without falling into sycophantic traps.
- **F7.2 Demonstrated Competence Gate Execution**: Achieving normalized $\text{PoTI} \ge 0.85$, $P(L_k) \ge 0.85$, and $\min(v_2, v_4, v_6) \ge 0.70$ transitions the node state to **Demonstrated Competence** (*Evidence that the learner successfully demonstrated defined capabilities under the stated assessment conditions*) and triggers Stwo M31 STARK proving inside the decoupled TEE enclave.

### Feature 8 (F8): Open Badges 3.0 & W3C Verifiable Credentials
- **F8.1 Standardized Payload Wrapping**: Public Stwo M31 STARK proofs ($\pi$), $PCR_0$ `tee_attestation_hash`, 7 Evidence Vector scores $(v_1, \dots, v_7)$, and assessment condition metadata are packaged into W3C Verifiable Credentials v2.0 and Open Badges 3.0 JSON-LD schemas representing **Evidence-Backed Capability Profiles**.

### Feature 9 (F9): Stripe-Only Fiat Monetization & Employer Semantic Capability Query API
- **F9.1 Tiered Subscription Billing & Enterprise API**: Native Stripe Integration for subscription management:
  - *Learner Free Tier*: Access to basic Socratic dialogue (50 turns/day), standard pyKT capability tracking.
  - *Learner Pro Tier ($19/mo or ₹1,499/mo)*: Unlimited Socratic dialogue, TEE Stwo M31 capability attestation, W3C VC exports, DigiLocker sync.
  - *Employer Semantic Capability Query API ($499/mo base + per-verification usage)*: Programmatic GraphQL / REST API access for recruiters to execute natural language queries over candidate living evidence graphs, filter candidates by evidence vectors $(v_1..v_7)$, inspect longitudinal consistency, and verify STARK attestations without handling Web3 wallets.
- **F9.2 Zero Blockchain Footprint**: All V1 billing is processed strictly in fiat currency (USD / INR) via Stripe SDKs and webhooks.

### Feature 10 (F10): DigiLocker API Setu Gateway & UGC ABC Integration
- **F10.1 National DPI Integration (700M+ Registered Users)**: Transmits W3C VC evidence envelopes representing capability profiles directly to learner DigiLocker accounts linked to 12-digit student **APAAR IDs** via API Setu **HMAC-SHA256 authenticated async webhook callbacks** (`/api/v1/digilocker/callback`).
- **F10.2 Academic Bank of Credits (ABC) Adapters**: Formal credit conversion is gated behind chartered university empanelment adapters hosted on B2B University White-Label Portals to comply with UGC regulations.

### Feature 11 (F11): Production Next.js 14 Frontend & UI/UX Architecture

- **F11.1 Next.js 14 App Router Framework**: Production frontend built with **Next.js 14.2 (App Router)**, React 18, TypeScript 5, and Tailwind CSS v3 with class-based theming and CSS custom properties. Server-rendered layouts combine with interactive client components (`'use client'`) for optimal hydration performance.
- **F11.2 The 3 Core Interactive Flows**:
  1. **Learner Socratic Dialectic Hub (`/` & `/learner`)**:
     - Turn-based dialectic interface enforcing Socratic friction without revealing direct solutions.
     - `ThinkingSkeleton`: Animated shimmer skeleton displaying real-time cognitive stages (*Epistemic Bounds Checking*, *Deflection DAG Traversal*, *CAS Symbolic Verification*).
     - `WaveformVisualizer`: 16-bar dynamic audio visualizer simulating neural voice synthesis with playback speed control (0.75x–1.5x) and reactive animation.
     - Live CAS Symbolic Math badges displaying verified equation equivalents and Lean 4 proof verification latencies.
     - Quick inquiry chips for instant question formulation and direct Feynman Challenge triggers.
  2. **Capability Evidence Skill Graph (`/graph`)**:
     - Interactive SVG-based Directed Acyclic Graph (DAG) visualizing 10+ curriculum nodes across 6 domain categories (Foundations, Cryptography, Cognitive Systems, Software Eng, Machine Learning, Mathematics).
     - Visual edge connections featuring animated gradient pulses for demonstrated competence pathways and dashed lines for unverified prerequisites.
     - `NodeDetailModal`: Deep capability breakdown modal displaying the 7 Evidence Vectors ($v_1 \dots v_7$) progress bars, pyKT mastery probability, Stwo M31 Circle STARK proof hash, AMD SEV-SNP $PCR_0$ measurement, and 1-click W3C Verifiable Credential JSON-LD export.
     - Category filtering, real-time node search, and interactive zoom/pan controls.
  3. **Employer Semantic Capability Search (`/employer`)**:
     - Natural Language Processing (NLP) search bar with query suggestions for talent discovery (e.g., Distributed Consensus, ZK Verification, AI-Assisted SWE, Graph Reasoning).
     - Multi-Vector Threshold Filter Sliders allowing recruiters to filter candidate pools by minimum match score, PoTI score ($v_4$), application score ($v_2$), questioning score ($v_1$), and CAS formal verification requirements ($\ge 30$ proof trails).
     - `CandidateCard` featuring match score percentages, 95% confidence intervals, 7-vector sparkline distribution, and verified capability badges.
     - `CandidateDossierModal`: Comprehensive capability dossier with blinded struggle & recovery transcripts, assessment condition logs, TEE attestation envelopes, and W3C VC export.
- **F11.3 4 Curated Design Theme Palettes**:
  - Global class-based theming powered by `next-themes` and CSS variable tokens across 4 curated palettes:
    1. **Slate Light**: Clean editorial paper with crisp slate borders (`--bg-primary: #f8fafc`, `--text-primary: #0f172a`, `--accent-primary: #2563eb`).
    2. **Obsidian Dark**: Deep midnight space with electric cyan accents (`--bg-primary: #0a0d14`, `--text-primary: #f1f5f9`, `--accent-primary: #38bdf8`).
    3. **Solarized Teal**: Ethan Schoonover solarized dark teal palette (`--bg-primary: #002b36`, `--text-primary: #fdf6e3`, `--accent-primary: #268bd2`).
    4. **Tokyo Night**: Folke Tokyo storm dusk palette (`--bg-primary: #1a1b26`, `--text-primary: #c0caf5`, `--accent-primary: #7aa2f7`).
  - Persistent theme switching with instant dropdown preview and automatic system preference support.
- **F11.4 Framer Motion Micro-Interactions & Spring Physics**:
  - Fluid spring physics animations (`stiffness: 280-300`, `damping: 24-26`) across page transitions, modals, slide-overs, and hover states.
  - Confetti burst effects (`canvas-confetti`) triggered upon achieving Demonstrated Competence ($\text{PoTI} \ge 0.85$).
- **F11.5 Decay Pop-Quiz Drawer (`PopQuizContext`)**:
  - Global `PopQuizContext` accessible from any screen via a persistent navbar action or concept decay alert.
  - Spring-animated slide-over drawer with `backdrop-blur-md bg-background/80`, 20-second active recall timer, multiple-choice questions, and instant feedback.
  - Interactive SVG Ebbinghaus retention rebound curve visualization demonstrating memory stability restoration ($S = 2.4\text{d} \rightarrow 7.8\text{d}$, $\Delta S = +0.35$).
- **F11.6 Evidence-Backed Capability Representations**:
  - Universally supersedes static diplomas and certificate scans with dynamic, cryptographically sealed Capability Evidence Chains.
  - Every capability representation includes immutable assessment conditions, blinded struggle/recovery transcripts, multi-vector distributions ($v_1 \dots v_7$), and hardware TEE attestation measurements ($PCR_0$).
- **F11.7 Asymmetric PWA Low-Bandwidth Delivery**:
  - Unified codebase serving an ultra-lean Mobile Lite core shell ($\le 150\text{ KB}$) and lazily loading richer Desktop Studio chunks ($\sim 1.2\text{ MB}$).
  - Multi-signal detection evaluating `navigator.connection.effectiveType`, `navigator.connection.saveData`, screen width, and 1-click user override.
  - Unified IndexedDB store (`pwa_offline_store`) and Protobuf delta synchronization ($\le 1.2\text{ KB}$ per turn) ensuring full 256 kbps bandwidth compliance.

### Feature 12 (F12): Automated PDF Curriculum DAG Generator
- **F12.1 Layout & Entity Parsing**: Ingests textbook PDFs using PyMuPDF and LayoutLMv3, extracting concept entities, Bloom's cognitive taxonomy levels, and prerequisite relationships. Kahn's algorithm validates topological acyclicity.
- **F12.2 Milvus Tangent Space Seeding**: Concept embeddings are generated, projected via $\text{Log}_0$, and bulk-ingested into Milvus collections.

### Feature 13 (F13): Redpanda Event Streaming Architecture
- **F13.1 High-Throughput Ingestion Log**: Append-only **Redpanda Event Bus** capturing interaction telemetry, biometrics, hesitation metrics, and System 2 state rollouts for out-of-band processing.

### Feature 14 (F14): Ambient PWA Recalibration UX
- **F14.1 Non-Disruptive Ambient & Explicit Interventions**:
  - Client PWA monitors memory decay $v_7(t)$, displaying non-disruptive ambient pop-quiz cards when $v_7(t) < 0.50$, while providing a persistent "Start Feynman Reflection" action on concept cards for voluntary timed recalibration.

### Feature 15 (F15): Standard OAuth 2.0 Identity Resolution
- **F15.1 Enterprise & Social OAuth**: Support for Google OAuth 2.0, GitHub OAuth, and SAML 2.0 / OIDC for enterprise deployments. Authenticated user sessions issue short-lived JWTs.

### Feature 16 (F16): Hesitation Telemetry & Biometric Friction Tracking
- **F16.1 Biometric Telemetry & Metacognitive Metric Tracking**: Client PWA tracks hesitation index $H_t$ (pause duration before response start, option hover latency, typing velocity, edit cycles) to calculate cognitive friction $\phi \in [0.45, 0.65]$ and segregates ambient pop-quiz telemetry from explicit timed-Feynman reflection metrics (`source: "explicit_timed_feynman"`, `duration_seconds`, `elaboration_depth_score`, `poti_score`, `decay_mitigation_delta`).

### Feature 17 (F17): Symbolic Math Verification Engine
- **F17.1 Tool-Verified Math Checking**: External Computer Algebra System (CAS) Oracles (SymPy, Lean 4, Wolfram Engine) deterministically check algebraic equivalence, step-by-step calculus derivations, and formal logic proofs to evaluate **Evidence Vector $v_2$ (Application)** and eliminate LLM arithmetic hallucinations ([`docs/math_verification.md`](docs/math_verification.md)).

### Feature 18 (F18): DPDP-Compliant Consent Architecture
- **F18.1 Verifiable Parental Consent (VPC) & Notice Engine**: Age-gated registration flow routing minor learners ($<18$) to OTP-verified guardian consent workflows under DPDP Act 2023 §9, backed by a 22 Scheduled Language notice engine, zero-targeting telemetry, and 1-click revocation ([`docs/consent_architecture.md`](docs/consent_architecture.md)).

### Feature 19 (F19): Efficacy Study Protocol
- **F19.1 Small-N (N=40) RCT Experimental Framework**: Standardized research methodology adapted from SRI International's AI tutor evaluation model, conducting 4-week randomized controlled trials ($N=40$ Grade 9-10 math students) to measure demonstrated competence gains, velocity, metacognitive calibration error reduction, and multi-vector evidence growth ([`docs/efficacy_study_protocol.md`](docs/efficacy_study_protocol.md)).

---

## 5. Architectural Topology & Component Interfaces

```
+-----------------------------------------------------------------------------------+
|                                 CLIENT LAYER                                      |
|  +-----------------------------------------------------------------------------+  |
|  |  Offline-First PWA (Service Worker + IndexedDB Local Store, 256 kbps Budget)  |  |
|  +-----------------------------------------------------------------------------+  |
+------------------------------------------|----------------------------------------+
                                           | HTTPS / WSS (Compressed JSON Deltas)
                                           v
+-----------------------------------------------------------------------------------+
|                            API & INGRESS GATEWAY                                  |
|  +---------------------------+  +--------------------------+  +----------------+  |
|  | Standard OAuth 2.0 / OIDC |  | Stripe Billing Webhooks  |  | DigiLocker Setu|  |
|  +---------------------------+  +--------------------------+  +----------------+  |
|  +-----------------------------------------------------------------------------+  |
|  | Employer Semantic Capability Query API Gateway (NL Queries + Vector Filters)|  |
|  +-----------------------------------------------------------------------------+  |
|  +-----------------------------------------------------------------------------+  |
|  | DPDP Parental Consent & Multi-Lingual Notice Gateway (docs/consent_arch.md)  |  |
|  +-----------------------------------------------------------------------------+  |
+------------------------------------------|----------------------------------------+
                                           | Internal gRPC / RPC
                                           v
+-----------------------------------------------------------------------------------+
|                            ORCHESTRATION & STORAGE                                |
|  +-------------------------------------+  +------------------------------------+  |
|  | LangGraph Orchestrator (Reducers)   |  | Redpanda Event Streaming Bus       |  |
|  +-------------------------------------+  +------------------------------------+  |
|  +-------------------------------------+  +------------------------------------+  |
|  | Milvus Vector DB (Log₀ Projection)  |  | pyKT Competence Tracing Engine     |  |
|  +-------------------------------------+  +------------------------------------+  |
|  +-------------------------------------+  +------------------------------------+  |
|  | Symbolic Math CAS Verification Engine|  | Efficacy Study RCT Metric Tracker  |  |
|  | (docs/math_verification.md)         |  | (docs/efficacy_study_protocol.md)  |  |
|  +-------------------------------------+  +------------------------------------+  |
+------------------------------------------|----------------------------------------+
                                           |
           +-------------------------------+-------------------------------+
           | (Fast Streaming Turn Loop)                                    | (Async Proof Trigger)
           v                                                               v
+--------------------------------------+       +------------------------------------+
|  STANDARD GPU INFERENCE CLUSTER      |       |  DECOUPLED AMD SEV-SNP TEE ENCLAVE |
|  (NVIDIA L4 / A100 / H100)           |       |  (GCP Confidential Space)          |
|  - vLLM Qwen2.5-32B/70B INT4 AWQ     |       |  - Gramine Unikernel (SMT=0, CET)  |
|  - System 1 Socratic Tutor Streaming |       |  - Stwo M31 Cairo STARK Prover     |
|  - System 2 Async UA-MCTS            |       |  - W3C VC / OB3.0 Credential Signer|
+--------------------------------------+       +------------------------------------+
           |                                                               |
           +------------------------------->-------------------------------+
                                 [Experimental Track]
                         NVIDIA H100 Confidential Computing
```

---

## 6. Storage & Database Specification (v2.0)

### 6.1 Milvus Vector Collection Schema (`concept_embeddings`)
- **Primary Key**: `concept_id` (VARCHAR 64)
- **Vector Field**: `tangent_vector` (FLOAT_VECTOR, Dim = 3072 or 1024) — Output of $\text{Log}_0$ tangent space projection mapping
- **Scalar Field**: `scalar_norm` (FLOAT32) — Poincaré norm $\|\mathbf{u}\|$ prior to projection
- **Metadata Fields**: `curriculum_id` (VARCHAR 64), `bloom_level` (INT32), `prerequisite_ids` (ARRAY_VARCHAR), `title` (VARCHAR 256)
- **Index Type**: `HNSW` (`M = 16`, `efConstruction = 200`) or `IVF_FLAT` (`nlist = 1024`) with `COSINE` metric over tangent space vectors.

### 6.2 Relational Store (Postgres 16 / Cloud SQL)
- User accounts, OAuth profiles, Stripe customer IDs, subscription status, W3C VC issuance records, DigiLocker mapping tables.

### 6.3 Redis Caching Layer (Redis Cluster)
- LangGraph state checkpointer, active session tokens, pyKT capability state cache, PWA sync locks.

---

## 7. Security, Privacy & Compliance

1. **Decoupled Telemetry Privacy**: User dialogue streams on standard GPUs run over TLS 1.3 encryption. Official capability evidence attestations are generated strictly inside AMD SEV-SNP TEE enclaves without persistent storage of raw text logs.
2. **Attestation Verification**: TEE enclaves generate hardware attestation reports ($PCR_0\text{--}PCR_3$) verified via GCP Workload Identity Federation (WIF) before issuing cryptographic proof signatures.
3. **Data Protection Compliance**: Full compliance with India's Digital Personal Data Protection (DPDP) Act 2023 and EU GDPR. Right to erasure and data portability built into account management APIs.

---

## 8. Offline-First PWA & Low-Bandwidth Specification (256 kbps)

1. **Bandwidth Budgeting**:
   - Total network transfer during active dialogue bounded to $\le 2\text{KB}$ per turn using compressed JSON deltas (Brotli / gzip).
   - Static assets cached via Service Worker pre-fetching ($\le 1.5\text{MB}$ initial PWA bundle size).
2. **IndexedDB Offline Schema**:
   - `offline_turns`: Queued turn telemetry, timestamps, hesitation metrics.
   - `cached_curriculum`: Local concept nodes and prerequisite trees.
   - `local_competence_state`: Cached pyKT capability vector $\mathbf{v}_{\text{competence}}$.
3. **Synchronization Protocol**:
   - Background Sync API triggers upon network reconnection.
   - Idempotent payload submission using monotonic client turn IDs to prevent duplicate evaluations.

---

## 9. Success Metrics & Key Performance Indicators (KPIs)

1. **System Latency**: $P_{95}$ First-Token Latency $t_{\text{first\_token}} \le 350\text{ms}$ on standard GPU streaming.
2. **Proving Efficiency**: $P_{95}$ Stwo M31 proof generation time inside decoupled TEE $\le 1.5\text{s}$.
3. **Knowledge Tracing Accuracy**: pyKT model AUC $\ge 0.82$ across benchmark evaluation sets.
4. **PWA Performance**: 100% functionality on 256 kbps throttled connections; offline turn queueing zero data loss.
5. **Distribution Impact**: 100,000+ verified capability profiles issued and synced to DigiLocker accounts within 12 months.

---

## 10. Section 10: V2 / Future Work Appendix

### 10.1 Web3 Tokenomics & SKP Protocol Specifications
- **Skill Knowledge Provider (SKP) Token (`ISKPTokenomics.sol`)**: ERC-20 protocol utility token powering decentralized curriculum staking, node governance, and value capture.
- **SKP NFT Curricula (`ISkillKnowledgeProviderNFT.sol`)**: ERC-721 tokenization of open-source curricula allowing content creators to earn an automated $3.0\%$ protocol royalty stream ($\gamma_{\text{skp}} = 3.0\%$) on verified capability demonstrations.
- **Employer Escrow Vaults (`EmployerEscrowVault.sol`)**: Smart contract escrow vaults deployed on EVM networks (Polygon, Arbitrum) and SVM (Solana) that automatically release hiring bounties to candidates upon cryptographic verification of required capability evidence thresholds ($S(t) \ge \tau_{\text{required}}$).

### 10.2 Decentralized Compute & RL Infrastructure
- **Bittensor Subnet 59 (Agent Arena)**: Decentralized RL subnet for competitive policy search and evaluation of System 2 Socratic Director agents.
- **Bittensor Subnet 42 (Masa Data Subnet)**: Decentralized web-scraping subnet feeding real-time technical documentation and code repository updates into curriculum ingestion pipelines.
- **Gensyn Verde RepOps & Proof-of-Learning ($\text{PoL}$)**: Deterministic execution wrappers verifying GPU gradient steps ($d_{\text{grad}} \le 10^{-5}$) for decentralized model fine-tuning.
- **Learner Data DAO**: Decentralized data pooling mechanism allowing learners to pool differentially private anonymized TEE telemetry ($\epsilon = 0.5, \delta = 10^{-6}$) to earn corporate AI model licensing dividends.

### 10.3 Decentralized Identity & Sybil Resistance
- **Open Campus ID Federation (`IOpenCampusDIDRegistry.sol`)**: Decentralized identity resolution federating learner credentials across `did:key`, `did:polygon`, and `did:ocid`.
- **Gitcoin / Human Passport Sybil Resistance**: Unique Humanity Score gating ($\text{Score} \ge 20.0$) preventing bot farm manipulation of global RL reward updates.

### 10.4 Proprietary Hyperbolic Infrastructure (HyperspaceDB / HyEm)
- **HyperspaceDB / HyEm Native Engine**: Future migration from Milvus to a custom native hyperbolic database operating directly in Poincaré ball $\mathbb{B}^n$ and Lorentz hyperboloid $\mathbb{L}^n$ vector spaces with native RaBitQ 3072-bit binary quantization ($\mathbb{H}_b^n$) and SIMD `_mm256_popcnt_u64` acceleration.

### 10.5 Multi-Language & Vernacular Localization
- **Indian Vernacular Language Models**: Future integration of Indic LLM models (e.g. IndicTrans2, Bhashini API, Sarvam AI) delivering Socratic dialogue in Hindi, Tamil, Telugu, Kannada, Marathi, Bengali, and Gujarati under low-latency streaming SLAs.
