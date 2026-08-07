# Product Requirements Document (PRD)

# Project Title: Self-Sovereign Socratic Engine & Human Capital Economic Protocol

**Document Version**: 1.7.0  
**Date**: 2026-08-07  
**Status**: Approved Production Baseline (v1.7.0 Architectural Upgrade)  
**Target Cloud Infrastructure**: GCP Confidential Space Hybrid Enclave Model (AMD SEV-SNP TEE with Gramine/MirageOS Unikernels, SMT Disabled, Intel/AMD CET Shadow Stacks) & HyperspaceDB/HyEm Native Hyperbolic Engine  
**Core Orchestration**: LangGraph Stateful Cyclic Framework (DeltaChannels $\ge 1.2$) with Lock-Free Asynchronous UA-MCTS & Redpanda Event Streaming  
**Cryptographic Proving Substrate**: Consolidated Single-Prover Architecture (StarkWare / Cairo 1.0 Stwo Prover M31 Mersenne Prime Field $p = 2^{31} - 1$) with Hardware TEE PCR0 Binding, TLSNotary Provenance & W3C VC / Open Badges 3.0 Wrapping  

---

## 1. Executive Summary & Product Vision

### 1.1 Product Vision
The Platform is an **omnivorous, self-sovereign, lifelong Socratic engine and economic protocol for human capital**. It transforms human learning from a static, passive consumption model (degrees, certificates, video courses) into a dynamic, mathematically verifiable protocol of active cognitive friction, continuous evaluation, and un-gameable mastery.

The system ingests arbitrary human knowledge—curricula, textbook PDFs, technical documentation, code repositories, research papers, and domain video transcripts—and maps them into a continuous geometric embedding space backed by explicit graph dependencies in **HyperspaceDB / HyEm** and **Neo4j Enterprise**, utilizing a Poincaré-to-Euclidean Conformal Scaling Adaptation Layer for hyperbolic RaBitQ vector quantization. As a learner engages with the platform through turn-based Socratic sparring, the system calculates cognitive friction, evaluates internal logical consistency, and issues cryptographically sealed **Atomic Micro-Proofs** generated inside **GCP Confidential Space** hardware TEE enclaves.

These micro-proofs are published to a public, permissioned **Skill Vault** using **zk-STARKs (StarkWare / Cairo 1.0 Stwo Prover over Mersenne 31 prime field $p = 2^{31} - 1$)** wrapped in **W3C Verifiable Credentials (VC) / Open Badges 3.0 (OB3.0)** JSON-LD envelopes, prioritizing post-quantum cryptographic security, zero trusted setup ceremonies, felt boolean constraint safety, hardware TEE attestation binding, and sub-second proving performance. Learners retain absolute self-sovereign ownership over their private interaction telemetry while selectively unlocking verified "Living Transcripts" to prospective recruiters, institutions, national digital public infrastructure (**DigiLocker API Setu** for **700M+ registered users** and university accreditation adapters for **Academic Bank of Credits (ABC)**), cross-chain employer escrows, or peer networks.

### 1.2 Core Pillars
1. **Self-Sovereign Privacy & StackWarp-Hardened Unikernel Enclave Binding**: Raw cognitive telemetry, biometric response times, keystroke dynamics, and dialogue logs never leave hardware-isolated cloud enclaves (**GCP Confidential Space** running **Gramine / MirageOS Memory-Safe Unikernels** under AMD SEV-SNP with Simultaneous Multithreading disabled to neutralize StackWarp CVE-2025-29943, Intel/AMD CET Shadow Stacks `-fcf-protection=full`, and Hybrid Enclave Model compute offloading). Hardware attestation measurements ($PCR_0, PCR_1, PCR_2, PCR_3$, WIF tokens) are cryptographically bound directly into zk-STARK public inputs ($\text{AttestationHash} = \text{Poseidon}(PCR_0, PCR_1, PCR_2, PCR_3, H(\text{WIF}))$.
2. **Stateful Multi-Agent Scaffolding & Lock-Free Async UA-MCTS**: Dialogue flow is governed by **LangGraph with DeltaChannels ($\ge 1.2$)** ($O(N)$ state diff serialization over 50+ turns) and **Redpanda Event Streaming**, orchestrating an empathetic System 1 Socratic Tutor powered by **Qwen2.5-32B INT4** inside 32GB TEEs (`n2d-standard-8`) or 64GB TEE instances (`n2d-standard-16` / `n2d-highmem-8`) with **vLLM native Multi-Token Prediction (MTP) and N-gram prompt lookup decoding**, a System 2 Reinforcement Learning Director with **Lock-Free Asynchronous UA-MCTS trajectory planning** ($\text{Depth} \le 2, \text{Width} \le 2, T \le 400\text{ms}$), and an out-of-band Red Team Adversary operating via a stateful sliding-window double-buffered queue to guarantee interactive latency SLAs ($t_{\text{first\_token}} \le 1.0\text{s}$, turn SLA $\le 1.8\text{s}$).
3. **Anti-Fragile Evaluation, Agentic BKT & NTKT Fusion**: Monolithic grades are replaced by cryptographically verified atomic micro-proofs with felt boolean range constraints ($\text{assert witness.correct\_i} \cdot (1 - \text{witness.correct\_i}) == 0$), bounded by an **Epistemic Defense Triad**, a **Next Token Knowledge Tracing (NTKT)** causal perplexity head, and an **Agentic BKT CAT Defense** pipeline (Detect-Verify-Escalate 3-agent verifier).
4. **Continuous Native Hyperbolic Ontology & Conformal RaBitQ Embeddings**: Human knowledge is modeled without rigid taxonomies using **HyperspaceDB / HyEm** (Poincaré ball $\mathbb{B}^n$ and Lorentz model $\mathbb{L}^n$ with norm clipping $\|\mathbf{u}\| \le 1 - 10^{-7}$) alongside 3072-bit **Hamming Binary Hyperbolic Embeddings ($\mathbb{H}_b^n$)** with a **Conformal Scaling Adaptation Layer** (logarithmic tangent mapping $\text{Log}_0(u)$ and 32-bit scalar norm storage) reducing RAM overhead by $32\times$ for high-throughput candidate retrieval inside TEE enclaves.
5. **Demonstrated Transfer via Proof of Teaching (PoTI & Lobotomized Turing Novice)**: The ultimate credential gate requires learners to reverse-teach concepts to a simulated "Lobotomized Turing Novice" LLM persona under the **Feynman Protocol**, issuing credentials when normalized $\text{PoTI} \ge 0.85$ (on a scale of $0.0 - 1.0$) wrapped in standardized W3C VC / OB3.0 payloads.
6. **Unified Quantum-Resistant Stwo M31 STARK Proving Substrate**: All zero-knowledge micro-proofs are generated using the **Stwo M31 STARK Prover** ($p = 2^{31} - 1$) for sub-second felt range proofs ($\le 2.0\text{s}$ ceiling, $\approx 0.8\text{--}1.2\text{s}$ average), completely replacing and deprecating legacy Nexus zkVM v3.0 to simplify the cryptographic toolchain.
7. **Temporal Memory Decay & Ambient UX Intervention**: Competence is non-static; credentials decay according to a modified Ebbinghaus curve $M(t) = M_0 \cdot \exp\left(-\left(\frac{\Delta t}{S \cdot D \cdot R}\right)^\alpha\right)$. When decay drops into the critical intervention zone ($M(t) < 0.50 \cdot M_0$), the **Ambient Browser UX Extension** and push notifications deliver micro-friction Socratic pop-quizzes to restore stability, while prerequisite node gating ($\theta_{\text{prereq}} = 0.30 \cdot M_0$) locks advanced pathways until prerequisites are re-verified.
8. **DPI Federation, Decentralized Compute & Web2.5 Economic Architecture**: Cognitive progress is backed by **Gitcoin / Human Passport Sybil Resistance** (Unique Humanity Score $\ge 20.0$ with 24h Redis caching), integrated with Indian National DPI (**DigiLocker API Setu Gateway** for **700M+ registered users** with HMAC-SHA256 async webhooks and **B2B University Accreditation Adapters** for UGC ABC credit conversion) and **Open Campus ID DID Federation** (`did:key`, `did:polygon`), powered by **Bittensor Subnet 59 (Agent Arena)** for competitive RL evolution, **Bittensor Subnet 42 (Masa Data Subnet)** for real-time web scraping, **Gensyn Verde RepOps Proof-of-Learning ($\text{PoL}$)** ($d_{\text{grad}} \le 10^{-5}$), **Web2.5 Fiat SaaS Monetization** (Stripe USD/INR pricing with automated $3.0\%$ SKP token buyback/burn), **Learner Data DAO** dividends, and **Cross-Chain Employer Escrows**.

---

## 2. Target User Personas & User Stories

### 2.1 Persona 1: The Lifelong Learner ("Alex")
- **Profile**: Mid-career software engineer or self-directed scholar seeking mastery in advanced distributed systems, quantum computing, and AI architecture.
- **Pain Points**: Traditional credentials are static, expensive, easily spoofed, and don't reflect current active competence; online courses lack rigor and cognitive friction; automated platforms spam toxic streak notifications.
- **Goals**: Obtain un-gameable, cryptographically verifiable proofs of competence stored in a W3C VC compatible self-sovereign wallet; retain 100% privacy over raw learning history and mistakes via hardware TEE enclaves; maintain active recall through ambient micro-friction without toxic streak notifications; build calibrated metacognition ($\text{Calibration}_t$).
- **Key Interactions**: Socratic dialogue sessions with sub-second response times, Tier 1 Retrieval-Teaching micro-loops, ambient pop-quiz micro-refreshers on mobile/browser, Feynman reverse-teaching simulations against Lobotomized Turing Novices, managing W3C VC credential exports, authorizing employer access to Skill Vault transcripts.

### 2.2 Persona 2: The Employer / Institutional Recruiter ("Elena")
- **Profile**: Technical Talent Partner or VP of Engineering hiring for mission-critical engineering roles.
- **Pain Points**: Resumes are fabricated; algorithmic screening tools rely on keyword matching; standard coding tests are easily gamed using LLMs; traditional degrees do not guarantee current ability or un-decayed mastery.
- **Goals**: Query candidates' verified competence using Web2.5 fiat verification APIs (Stripe billing) or custom weighted GraphQL queries supporting W3C VC payload verification; verify that candidate skills are active (not decayed); inspect mathematically sound STARK micro-proofs with bound TEE attestation; lock job bounties in Cross-Chain Escrow Vaults (`EmployerEscrowVault.sol` on Polygon, Solana, Aptos) that automatically settle upon credential verification.
- **Key Interactions**: Submitting GraphQL candidate evaluation queries, validating W3C VC / OB3.0 JSON-LD payloads, configuring custom skill-weighting profiles, inspecting cryptographic attestation roots, funding smart contract escrow vaults.

### 2.3 Persona 3: The System Educator / Content Curator ("Dr. Marcus")
- **Profile**: Academic professor or open-source domain expert authoring cutting-edge curricula.
- **Pain Points**: Manual syllabus updating is slow; educational materials become obsolete quickly; no automated way to index new content or map verified mastery to national credit frameworks (APAAR / Academic Bank of Credits); lack of monetization for high-quality open-source curricula.
- **Goals**: Ingest raw textbook PDFs and course materials into the automated PDF-to-Curriculum DAG parsing engine with instant Poincaré cold-start skill seeding; set canonical ground-truth boundaries for Epistemic RAG filtering; map verified skill nodes to official APAAR / ABC credit units via DigiLocker API Setu and partner university accreditation adapters; earn protocol micro-royalties by tokenizing curricula as Skill Knowledge Provider (SKP) NFTs ($3.0\%$ buyback/burn revenue routing).
- **Key Interactions**: Ingesting PDF/Markdown sources, reviewing domain node clustering in HyperspaceDB, defining APAAR credit mappings, inspecting misconception maps, managing SKP tokenization contracts.

### 2.4 Persona 4: The Human Oracle Expert ("Sophia")
- **Profile**: Verified Subject Matter Expert (SME) participating in the platform's decentralized governance and dispute resolution layer.
- **Pain Points**: AI evaluators can occasionally fail on subtle, bleeding-edge domain nuances or novel edge cases, and bot networks could attempt to spam dispute boards.
- **Goals**: Resolve escalated evaluation disputes between learners and the Red Team Agent on a Sybil-resistant dispute board (gated by Human Passport Unique Humanity Score $\ge 20.0$ with 24h Redis caching); review failure-mode alerts (reward hacking, sycophancy, Turing Novice drift); earn protocol bounties and reputation by providing blinded, high-trust peer reviews.
- **Key Interactions**: Authenticating via Human Passport, accessing the SME Dispute Board, reviewing anonymized interaction transcripts and frozen RAG context, casting consensus votes on dispute outcomes.

### 2.5 User Stories Matrix
| ID | User Persona | User Story | Acceptance Criteria |
| :--- | :--- | :--- | :--- |
| **US-01** | Alex (Learner) | As a learner, I want my interactive Socratic dialogue responses to stream within 1 second so that learning feels natural and engaging. | System 1 first-token latency $t_{\text{first\_token}} \le 1.0\text{s}$ using vLLM native MTP / N-gram prompt lookup decoding over Qwen2.5-32B INT4. |
| **US-02** | Alex (Learner) | As a learner, I want my evaluation proofs to be cryptographically sealed without exposing my raw conversation text to public cloud servers. | Proof generated inside StackWarp-hardened GCP Confidential Space TEE using Stwo M31 Circle STARKs binding $PCR_0$ attestation hash. |
| **US-03** | Alex (Learner) | As a learner, I want to be notified when my skill mastery decays so that I can refresh key concepts before prerequisites lock. | Push notification triggered when $M(t) < 0.50 \cdot M_0$; prerequisite node locks when $M(t) < 0.30 \cdot M_0$. |
| **US-04** | Elena (Recruiter) | As a recruiter, I want to query candidate skills via fiat billing APIs and automatically release escrow funds upon verification. | Web2.5 fiat API verifies W3C VC JSON-LD envelope via Stripe webhook; Cross-Chain Escrow releases funds if $S(t) \ge \tau_{\text{required}}$. |
| **US-05** | Dr. Marcus (Curator)| As an educator, I want to upload a textbook PDF and automatically generate a topological prerequisite skill DAG. | PDF parser extracts nodes and edges, verifies acyclicity via Kahn's algorithm, and ingests graph into HyperspaceDB. |
| **US-06** | Dr. Marcus (Curator)| As an educator, I want to earn royalties when learners master concepts derived from my uploaded curriculum. | SKP smart contract automatically distributes $3.0\%$ micro-royalties to SKP token holders upon proof verification. |
| **US-07** | Alex (Learner) | As an Indian student, I want my verified micro-credentials pushed directly to my DigiLocker account linked to my APAAR ID. | DigiLocker API Setu HMAC-SHA256 async webhook pushes credential payload containing 12-digit APAAR ID and STARK proof hash to 700M+ user infrastructure. |
| **US-08** | Sophia (Oracle) | As an SME, I want to vote on escalated evaluation disputes only after verifying my unique humanity score. | Access to dispute board gated by Human Passport Unique Humanity Score $\ge 20.0$ with 24h Redis fallback caching. |

---

## 3. System SLAs & Non-Functional Requirements

### 3.1 Service Level Agreements (SLAs)
| SLA ID | Subsystem Component | Target SLA / Metric | Hard Ceiling / Invalidation Condition |
| :--- | :--- | :--- | :--- |
| **SLA-01** | **GCP Enclave Attestation Boot** | $\le 25.0 \text{ seconds}$ | $> 45.0 \text{ seconds}$ or $PCR_0$ mismatch / SMT enabled |
| **SLA-02** | **System 1 Dialogue Response Latency** | $\le 1.0 \text{ seconds}$ ($t_{\text{first\_token}}$ via vLLM MTP / N-gram decoding) | $> 2.5 \text{ seconds}$ |
| **SLA-03** | **Overall Turn Latency Budget** | $\le 1.8 \text{ seconds}$ (System 1 + System 2 UA-MCTS + Red Team double-buffering) | $> 3.5 \text{ seconds}$ |
| **SLA-04** | **zk-STARK Proof Generation (Stwo M31)** | $\le 2.0 \text{ seconds}$ hard SLA ceiling ($\le 1.8\text{s}$ target benchmark inside enclave) | $> 5.0 \text{ seconds}$ |
| **SLA-05** | **zk-STARK Verification Latency** | $\le 12.0 \text{ milliseconds}$ | $> 35.0 \text{ milliseconds}$ |
| **SLA-06** | **TEE-ORAM Private RAG Retrieval SLA** | $\le 100.0 \text{ milliseconds}$ per 1MB chunk (Path-ORAM / Ring-ORAM in SEV-SNP) | $> 250.0 \text{ milliseconds}$ |
| **SLA-07** | **W3C VC Payload Validation Latency** | $\le 5.0 \text{ milliseconds}$ | $> 15.0 \text{ milliseconds}$ |
| **SLA-08** | **Human Passport Verification Latency** | $\le 200.0 \text{ milliseconds}$ (with 24h Redis caching) | $> 500.0 \text{ milliseconds}$ |
| **SLA-09** | **DigiLocker API Setu Transmission SLA** | Async Webhook Receipt $\le 200\text{ms}$ (HTTP 202) | $> 1000.0 \text{ milliseconds}$ |
| **SLA-10** | **UA-MCTS Trajectory Rendering Time** | $\le 400.0 \text{ milliseconds}$ execution timeout ($\text{Depth} \le 2, \text{Width} \le 2$) | $> 800.0 \text{ milliseconds}$ |
| **SLA-11** | **HyperspaceDB Hyperbolic Query Latency** | $\le 15.0 \text{ milliseconds}$ (native logarithmic search in $\mathbb{B}^n$) | $> 50.0 \text{ milliseconds}$ |
| **SLA-12** | **TLSNotary MPC Handshake SLA** | $\le 3.5 \text{ seconds}$ total session proof generation | $> 10.0 \text{ seconds}$ |
| **SLA-13** | **Epistemic RAG Ground-Truth Precision**| $\ge 98.5\%$ factual grounding to retrieved canonical context | $< 95.0\%$ grounding or uncited critique |
| **SLA-14** | **Gensyn Verde PoL Gradient Distance** | $d_{\text{grad}} \le 10^{-5}$ L2 norm difference | $> 10^{-5}$ (slash node stake) |

### 3.2 Security, Privacy & Reliability Requirements
1. **Zero Raw Telemetry Leakage**: Raw dialogue text, keystroke dynamics, hover latencies, and user identity credentials MUST NEVER leave the GCP Confidential Space memory-safe TEE enclave in plaintext.
2. **StackWarp Hardening Stack**: TEE enclaves must enforce SMT disablement, Intel/AMD CET Shadow Stacks (`-fcf-protection=full`), and TPM $PCR_0$ attestation quote verification to neutralize CVE-2025-29943.
3. **Felt Boolean Constraint Safety**: Cairo 1.0 STARK circuits must assert $100\%$ felt boolean range bounds ($\text{assert witness.correct\_i} \cdot (1 - \text{witness.correct\_i}) == 0$) to eliminate unconstrained witness exploits.
4. **Load-Bearing Model Independence**: System 1 (Dialogue Tutor) and Evaluation/Grading models MUST execute on isolated model weights and independent LLM provider infrastructure to prevent self-grading sycophancy bias.
5. **Vanity Metric Blocklist**: The system validator MUST enforce a hard blocklist preventing platform time, streak length, message counts, raw satisfaction ratings, or completion percentages from serving as RL reward signals ($R$).

---

## 4. Feature Requirements (F1 – F24)

### Feature 1 (F1): Hardware TEE Enclave & Stwo M31 Proving Substrate
- **F1.1 TEE Isolation Boundary & StackWarp Hardening**: Cognitive evaluation and cryptographic proving execute inside **GCP Confidential Space** (`n2d-standard-8` 32GB or `n2d-standard-16` 64GB AMD SEV-SNP instances) running **Gramine libOS / MirageOS Memory-Safe Unikernels**. SMT is explicitly disabled to eliminate StackWarp (CVE-2025-29943) cross-thread attacks. Enclave binaries are compiled with Intel/AMD CET Shadow Stacks (`-fcf-protection=full`). Public RAG reranking and deflection DAGs are offloaded to public VM pools under the Hybrid Enclave Model.
- **F1.2 Hardware Attestation Binding**: TPM 2.0 registers ($PCR_0, PCR_1, PCR_2, PCR_3$) and GCP Workload Identity Federation (WIF) OIDC tokens are bound into a Poseidon attestation hash: $\text{AttestationHash} = \text{Poseidon}(PCR_0, PCR_1, PCR_2, PCR_3, H(\text{WIF}))$.
- **F1.3 Unified Cairo 1.0 Stwo M31 STARK Prover**: 100% of micro-proofs are generated using the **StarkWare Stwo Prover over Mersenne 31 ($p = 2^{31} - 1$)**, completely deprecating Nexus zkVM. The Cairo circuit explicitly asserts felt boolean range bounds ($\text{assert witness.correct\_i} \cdot (1 - \text{witness.correct\_i}) == 0$) for binary evaluation inputs and binds `tee_attestation_hash` as a mandatory public input. Proof generation completes within a $\le 2.0\text{s}$ hard SLA ceiling ($\approx 0.8\text{--}1.2\text{s}$ target). Verification latency is $\le 12\text{ms}$.

### Feature 2 (F2): Multi-Agent Socratic Engine & LangGraph DeltaChannels
- **F2.1 LangGraph State Machine & DeltaChannels**: Dialogue flow is managed by a stateful cyclic LangGraph structure utilizing **DeltaChannels ($\ge 1.2$)** for differential state updates $\Delta S_t$, maintaining typed state schemas (`TypedDict`) and built-in Redis checkpointers to convert storage bloat from $O(N^2)$ to flat $O(N)$ over 50+ turns.
- **F2.2 System 1 Socratic Tutor**: Empathetic LLM agent enforcing cognitive friction ($\phi \in [0.45, 0.65]$). First-token response latency is accelerated to $t_{\text{first\_token}} \le 1.0\text{s}$ via vLLM native MTP or N-gram prompt lookup decoding over Qwen2.5-32B INT4.
- **F2.3 System 2 Director RL Agent & POMDP Tracking**: POMDP policy engine evaluating a 7-component state vector ($S_t = [\mathbf{v}_{\text{mastery}}, \mathbf{v}_{\text{misconception}}, \text{ErrorRate}_t, \text{Latency}_t, \text{Hesitation}_t, \text{Calibration}_t, \mathbf{v}_{\text{motivation}}]$) with **Lock-Free Asynchronous UA-MCTS** rollout planning ($\text{Depth} \le 2, \text{Width} \le 2, T \le 400\text{ms}$).
- **F2.4 Asynchronous Red Team Adversary & Double-Buffering**: Background critic running out-of-band over a high-throughput **Redpanda Event Bus** and async Redis channels, utilizing a stateful sliding-window double-buffered queue in LangGraph. Red Team critiques from turn $t-1$ constrain turn $t$ without blocking System 1 first-token user latency SLAs ($\le 1.0\text{s}$).

### Feature 3 (F3): Native HyperspaceDB / HyEm Hyperbolic Engine & Conformal RaBitQ
- **F3.1 Native HyperspaceDB Engine**: Knowledge is stored in **HyperspaceDB**, a native hyperbolic graph-vector indexing engine (HyEm) operating directly inside Poincaré ball $\mathbb{B}^n$ and Lorentz hyperboloid $\mathbb{L}^n$ spaces with boundary norm clipping $\|\mathbf{u}\| \le 1 - 10^{-7}$.
- **F3.2 Poincaré Metric & Norm Clipping**: Poincaré distance $d_{\mathbb{B}}(\mathbf{u}, \mathbf{v})$ is evaluated as:  
  $d_{\mathbb{B}}(\mathbf{u}, \mathbf{v}) = \text{arcosh}\left(1 + 2 \frac{\|\mathbf{u} - \mathbf{v}\|^2}{(1 - \|\mathbf{u}\|^2)(1 - \|\mathbf{v}\|^2)}\right)$
- **F3.3 Conformal Scaling Adaptation Layer for RaBitQ**: Quantization projects vectors into tangent space via logarithmic mapping $\text{Log}_0(u) = \text{artanh}(\|u\|) \frac{u}{\|u\|}$ before RaBitQ bitwise indexing, storing 32-bit scalar norms $\|u\|$ alongside binary strings to preserve boundary hierarchy distances.

### Feature 4 (F4): Hamming Binary Hyperbolic Embeddings ($\mathbb{H}_b^n$)
- **F4.1 Continuous-to-Binary Quantization**: Continuous 3072-dimensional Float32 Poincaré vectors are quantized into 3072-bit binary strings ($\mathbb{H}_b^n$) using coordinate sign mapping: $b_i = \text{sign}(u_i)$.
- **F4.2 $32\times$ RAM Overhead Reduction**: Reduces memory footprint from 12,288 bytes to 384 bytes per embedding vector ($32\times$ reduction), enabling 10B+ concept nodes to reside directly in TEE RAM.
- **F4.3 SIMD Acceleration**: Nearest-neighbor candidate searches compute Hamming Hyperbolic Distance $d_{\mathbb{H}_b}(\mathbf{x}, \mathbf{y})$ using hardware SIMD `popcount` instructions (`_mm256_popcnt_u64`):  
  $d_{\mathbb{H}_b}(\mathbf{x}, \mathbf{y}) = 2 \cdot \text{arctanh}\left(\sqrt{\frac{\text{popcount}(\mathbf{x} \oplus \mathbf{y})}{n}}\right)$

### Feature 5 (F5): Socratic Deflection & Lobotomized Turing Novice
- **F5.1 Socratic Deflection Engine**: Constructs a Directed Acyclic Graph ($\mathcal{G}_{\text{learner}}$) of user assertions, testing internal logical consistency rather than external empirical truth.
- **F5.2 Lobotomized Turing Novice Simulation**: Socratic Feynman adversary persona configured with specific cognitive fallacies and logit bias tables suppressing helpfulness leakage. Max reasoning depth is constrained to $\le 2$ with stubbornness $\sigma \in [0.1, 0.9]$.
- **F5.3 Proof of Teaching Insight ($\text{PoTI}$)**: Evaluator nodes grade interaction across diagnostic clarity ($C_k$), correction ($R_k$), consistency ($L_k$), and sycophancy penalty ($S_k$):  
  $\text{PoTI} = \frac{1}{K} \sum_{k=1}^{K} \left( 0.30 C_k + 0.35 R_k + 0.25 L_k - 0.40 S_k \right)$  
  When normalized $\text{PoTI} \ge 0.85$, a Feynman PoT Stwo M31 zk-STARK micro-proof is issued.

### Feature 6 (F6): Cryptographic Half-Life & Temporal Decay System
- **F6.1 Parametric Ebbinghaus Decay Function**: Verified skill mastery decays dynamically over elapsed time $\Delta t$ according to:  
  $M(t) = M_0 \cdot \exp\left( -\left( \frac{\Delta t}{S \cdot D \cdot R} \right)^\alpha \right)$
- **F6.2 Unified Intervention Thresholds**: Warning card rendered at $M(t) < 0.75 \cdot M_0$; 15-second ambient pop-quiz triggered at $M(t) < 0.50 \cdot M_0$; prerequisite nodes locked at $M(t) < 0.30 \cdot M_0$.

### Feature 7 (F7): Feynman Protocol & PoTI Verification
- **F7.1 Asynchronous Reverse-Teaching**: Learners prove conceptual mastery by guiding the Lobotomized Turing Novice to conceptual epiphany without falling into sycophantic traps.
- **F7.2 Credential Gate Execution**: Achieving normalized $\text{PoTI} \ge 0.85$ triggers Stwo M31 STARK prover execution inside the TEE enclave, generating a signed micro-proof wrapped in W3C VC / OB3.0 format.

### Feature 8 (F8): Dialogue-Native Hybrid Knowledge Tracing & Transcript-Level NTKT (Residual Stream Probing DEFERRED to Phase 4)
- **F8.1 Three-Layer Knowledge Tracing**: Combines structured Neo4j / HyperspaceDB $\text{Beta}(\alpha, \beta)$ mastery distributions, active production baseline Transcript-Level Next Token Knowledge Tracing (NTKT) causal perplexity head (live residual stream linear probing inside TEE DEFERRED to Phase 4 experimental optimization), and Poincaré distance-weighted cold-start prior seeding.
- **F8.2 Sycophantic Drift Score (SDS)**: Evaluates student turn transcript causal language model perplexity $\text{PPL}(\mathbf{T})$ via transcript-level NTKT baseline (live residual stream linear probing DEFERRED to Phase 4) and calculates Sycophantic Drift Score $\text{SDS}_t \in [0, 1]$.
- **F8.3 Agentic BKT 3-Agent Verifier**: Detect-Verify-Escalate pipeline featuring 3 specialized verifiers (procedural, conceptual, logic-graph) to eliminate Correct Answer Trap (CAT) false alarms.

### Feature 9 (F9): System 2 Director RL & Lock-Free Async UA-MCTS
- **F9.1 POMDP Policy Engine**: System 2 Director tracks learner state as a 7-component vector $S_t$.
- **F9.2 Lock-Free Asynchronous UA-MCTS**: Executes MCTS tree rollouts concurrently across TEE worker threads using Compare-And-Swap (`CAS`) atomic operations on Rust `UAMCTSNode` pointers. Selection policy combines PUCT with rollout token entropy and logit variance weighting:  
  $U(s, a) = Q(s, a) + c_{\text{puct}} \cdot P(s, a) \cdot \frac{\sqrt{N(s)}}{1 + N(s, a)} + \beta \cdot H(p_{\text{tokens}}) + \gamma \cdot \sigma^2(\text{logits})$
- **F9.3 Search Execution Bounds**: Hard bounds ($\text{Depth}_{\max} \le 2$, $\text{Width}_{\max} \le 2$, $T_{\text{timeout}} \le 400\text{ms}$) guarantee turn SLA $\le 1.8\text{s}$.

### Feature 10 (F10): Redpanda Event Streaming Architecture
- **F10.1 High-Throughput Ingestion Log**: Append-only **Redpanda Event Bus** capturing interaction telemetry, biometrics, hesitation metrics, and System 2 state rollouts for out-of-band processing.

### Feature 11 (F11): Open Badges 3.0 & W3C Verifiable Credentials
- **F11.1 Standardized Payload Wrapping**: Public Stwo M31 STARK proofs ($\pi$), $PCR_0$ `tee_attestation_hash`, and skill metadata are packaged into W3C Verifiable Credentials v2.0 and Open Badges 3.0 JSON-LD schemas.

### Feature 12 (F12): Human Passport Protocol Sybil Resistance Gateway
- **F12.1 Humanity Verification Gateway**: Enforces Gitcoin / Human Passport Unique Humanity Score $\text{Score} \ge 20.0$ with 24-hour local Redis score caching and asynchronous refresh. Accounts scoring $< 20.0$ are sandboxed from global RL updates ($R$).

### Feature 13 (F13): PDF Curriculum DAG Generator
- **F13.1 Layout & Entity Parsing**: Ingests textbook PDFs using PyMuPDF and LayoutLMv3, extracting concept entities, Bloom's cognitive taxonomy levels, and prerequisite relationships. Kahn's algorithm validates topological acyclicity.

### Feature 14 (F14): Open Campus ID & DID Federation
- **F14.1 Federated Identity Resolution**: Learner identities federate with **Open Campus ID** (`did:key`, `did:polygon`, `did:ocid`) via `IOpenCampusDIDRegistry.sol`.

### Feature 15 (F15): Skill Knowledge Provider (SKP) Tokenization & Protocol Value Capture
- **F15.1 SKP NFT Tokenization & Royalties**: Educators tokenize curricula as SKP NFTs (`ISkillKnowledgeProviderNFT.sol`). The protocol routes automated $3.0\%$ SKP token buyback/burn royalties ($\gamma_{\text{skp}} = 3.0\%$) on verified proof completions.

### Feature 16 (F16): DigiLocker API Setu Gateway & UGC ABC Integration
- **F16.1 National DPI Integration (700M+ Registered Users)**: Transmits W3C VC credentials directly to learner DigiLocker wallets linked to 12-digit student **APAAR IDs** via API Setu **HMAC-SHA256 authenticated async webhook callbacks** (`/api/v1/digilocker/callback`).
- **F16.2 B2B University Accreditation Adapters for ABC**: Academic Bank of Credits (ABC) formal credit conversion is gated behind chartered university empanelment adapters hosted on B2B University White-Label Portals to comply with UGC regulations.

### Feature 17 (F17): Learner Data DAO Infrastructure
- **F17.1 Telemetry Pooling & Yield Dividends**: Learners pool differentially private anonymized TEE telemetry ($\epsilon = 0.5, \delta = 10^{-6}$) and earn corporate API licensing yield dividends.

### Feature 18 (F18): TEE-ORAM Private RAG & TLSNotary Provenance
- **F18.1 Hardware TEE-ORAM Private RAG**: Replaces homomorphic PIR with **TEE-ORAM** (Path-ORAM / Ring-ORAM inside AMD SEV-SNP Confidential Space enclaves), executing access-pattern hidden vector retrieval in $\le 100\text{ms}$ (~10–50ms).
- **F18.2 TLSNotary Session Provenance**: Integrates **TLSNotary** 3-party MPC protocol (`tlsn-core`) validating web transcripts without credential exposure.

### Feature 19 (F19): Ambient Browser Decay UX Extension
- **F19.1 Non-Disruptive Recalibration Interventions**: Client browser extension monitors memory decay $M(t)$ and injects ambient micro-friction pop-quiz cards when $M(t) < 0.50 \cdot M_0$.

### Feature 20 (F20): vLLM Native MTP & N-gram Decoding Model Sizing
- **F20.1 vLLM Native Speculative Engine**: System 1 Socratic Tutor utilizes **Qwen2.5-32B INT4** (requiring ~18.5–19.8 GB RAM in 32GB TEEs) or 70B models (in 64GB `n2d-standard-16` TEEs) with native vLLM MTP or N-gram prompt lookup decoding (`--speculative-model ngram`), achieving $2.09\times$ speedups without loading a 1B draft model into RAM.

### Feature 21 (F21): ZKML STARK Context Integrity & FHE Probing
- **F21.1 ZKML STARK RAG Verification**: Cairo STARK proofs certify retrieved context chunk distance bounds $d_{\mathbb{B}}(\mathbf{q}, \mathbf{v}_i) \le d_{\text{threshold}}$ and Merkle inclusions.
- **F21.2 FHE Linear Probing**: Encrypted hidden state activations are probed using TFHE / Concrete to extract epistemic confidence without decrypting activations.

### Feature 22 (F22): Proving Substrate Consolidation on Stwo M31
- **F22.1 Single Prover Consolidation**: Consolidates 100% of zero-knowledge proving onto StarkWare Stwo M31 Circle STARKs over Mersenne 31, deprecating Nexus zkVM v3.0 to eliminate dual-prover complexity.

### Feature 23 (F23): Hesitation Telemetry & Federated Misconception FL
- **F23.1 Biometric Hesitation Standard**: Browser hooks collect hesitation index $H_t$ and cognitive friction $\phi \in [0.45, 0.65]$.
- **F23.2 Federated Misconception FL**: TEE nodes locally extract misconception vectors, perturbing updates via Differential Privacy $(\epsilon = 0.5, \delta = 10^{-6})$ and Secure Aggregation.

### Feature 24 (F24): Decentralized Compute & Web2.5 Monetization (Bittensor SN59/SN42, Gensyn Verde, Escrows)
- **F24.1 Bittensor Subnet 59 & Subnet 42 Routing**: Routes competitive AI agent trajectory evaluation and RL policy evolution to **Bittensor Subnet 59 (Agent Arena)**, and real-time web data scraping to **Subnet 42 (Masa Data Subnet)**.
- **F24.2 Gensyn Verde RepOps Proof-of-Learning ($\text{PoL}$)**: Enforces Gensyn Verde RepOps deterministic execution wrappers across decentralized worker nodes, validating gradient updates ($d_{\text{grad}} \le 10^{-5}$).
- **F24.3 Web2.5 Monetization & Cross-Chain Escrows**: Enterprise fiat SaaS pricing (Stripe APIs) with automated $3.0\%$ SKP token buyback/burn ($\gamma_{\text{skp}} = 3.0\%$) and cross-chain employer escrows (`EmployerEscrowVault.sol` on EVM, Solana, Aptos).

---

## 5. Dual-Track 5-Tier Testing Framework & Verification Matrix

```
+------------------------------------------------------------------------------------+
|                             DUAL-TRACK E2E TESTING FRAMEWORK                       |
+------------------------------------------------------------------------------------+
| TRACK A: OPAQUE-BOX REQUIREMENT-DRIVEN TESTING (TIERS 1 - 4)                       |
|   - Tier 1: Unit & Mock API Tests (Math, Schemas, < 5ms)                           |
|   - Tier 2: Service Integration Tests (Redpanda Event Bus, LangGraph DeltaChannels)|
|   - Tier 3: System E2E & DPI Sandbox Tests (DigiLocker API Setu, W3C VCs, HEIs)   |
|   - Tier 4: Performance & Latency SLA Load Tests (First-token < 1.0s, Turn < 1.8s) |
+------------------------------------------------------------------------------------+
| TRACK B: WHITE-BOX ADVERSARIAL AUDITING (TIER 5)                                   |
|   - Tier 5a: ZKP Circuit Soundness & Mersenne 31 Field Wrap-Around Mutation        |
|   - Tier 5b: TEE Enclave StackWarp (CVE-2025-29943) SMT Injection & Attestation   |
|   - Tier 5c: AI Agent Sycophancy & Multi-Turn Adversarial Prompt Injection        |
+------------------------------------------------------------------------------------+
```

### 5.1 System Performance & Verification Matrix
| Metric Category | Target SLA / Metric | Invalidation / Rejection Condition | Verification Method |
| :--- | :--- | :--- | :--- |
| **GCP Enclave Boot & Attestation** | $\le 25.0 \text{ seconds}$ | $> 45.0 \text{ seconds}$ or $PCR_0$ mismatch / SMT enabled | TPM quote verification against GCP WIF OIDC token |
| **System 1 Dialogue Response SLA** | $t_{\text{first\_token}} \le 1.0 \text{ seconds}$ | $> 2.5 \text{ seconds}$ | Client UI telemetry streaming timestamp audit |
| **zk-STARK Proof Generation (Stwo M31)** | $\le 2.0 \text{ seconds}$ hard SLA ceiling ($\approx 0.8\text{--}1.2\text{s}$ target) | $> 5.0 \text{ seconds}$ | Benchmark timer inside TEE Rust prover binary |
| **zk-STARK Verification Latency** | $\le 12.0 \text{ milliseconds}$ | $> 35.0 \text{ milliseconds}$ | Cairo 1.0 contract verification benchmark |
| **TEE-ORAM Private RAG Retrieval SLA** | $\le 100.0 \text{ milliseconds}$ per 1MB chunk | $> 250.0 \text{ milliseconds}$ | Path-ORAM / Ring-ORAM memory access timer |
| **W3C VC Payload Validation SLA** | $\le 5.0 \text{ milliseconds}$ | $> 15.0 \text{ milliseconds}$ | JSON-LD schema validator benchmark |
| **Human Passport Latency SLA** | $\le 200.0 \text{ milliseconds}$ (24h Redis cache) | $> 500.0 \text{ milliseconds}$ | REST API gateway benchmark |
| **DigiLocker API Setu Webhook SLA** | HTTP 202 receipt $\le 200\text{ms}$ | $> 1000.0 \text{ milliseconds}$ | API Setu HMAC-SHA256 webhook test |
| **UA-MCTS Rollout SLA** | $\le 400.0 \text{ milliseconds}$ ($\text{Depth} \le 2, \text{Width} \le 2$) | $> 800.0 \text{ milliseconds}$ | Lock-free Rust node execution timer |
| **HyperspaceDB Query SLA** | $\le 15.0 \text{ milliseconds}$ | $> 50.0 \text{ milliseconds}$ | HyEm logarithmic search benchmark |
| **Gensyn Verde PoL Gradient Check** | $d_{\text{grad}} \le 10^{-5}$ | $> 10^{-5}$ L2 norm distance | RepOps verifier comparison test |
| **Feynman PoT Scoring Accuracy** | $\text{PoTI} \ge 0.85$, $\ge 92.0\%$ SME correlation | $< 0.85$ or $< 85.0\%$ correlation | SME blind evaluation trial comparison |
| **Cairo Circuit Boolean Safety** | $100\%$ felt range assertion coverage | Any unconstrained felt allowed | Cairo static analysis tool pass |

---
*End of PRD.md v1.7.0*
