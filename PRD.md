# Product Requirements Document (PRD)

# Project Title: Self-Sovereign Socratic Engine & Human Capital Economic Protocol

**Document Version**: 1.2.0  
**Status**: Approved Hardened Production Baseline  
**Target Environment**: GCP Confidential Space & Neo4j Hybrid Graph-Vector Infrastructure  
**Core Orchestration**: LangGraph Stateful Cyclic Engine with Async Double-Buffering  
**Cryptographic Proving Protocol**: zk-STARKs (StarkWare / Cairo 1.0) with Hardware TEE Binding  

---

## 1. Executive Summary & Product Vision

### 1.1 Product Vision
The Platform is an **omnivorous, self-sovereign, lifelong Socratic engine and economic protocol for human capital**. It transforms human learning from a static, passive consumption model (degrees, certificates, video courses) into a dynamic, mathematically verifiable protocol of active cognitive friction, continuous evaluation, and un-gameable mastery.

The system ingests arbitrary human knowledge—curricula, technical documentation, code repositories, research papers, and domain video transcripts—and maps them into a continuous geometric embedding space backed by explicit graph dependencies. As a learner engages with the platform through turn-based Socratic sparring, the system calculates cognitive friction, evaluates internal logical consistency, and issues cryptographically sealed **Atomic Micro-Proofs** generated inside **GCP Confidential Space** hardware enclaves.

These micro-proofs are published to a public, permissioned **Skill Vault** using **zk-STARKs (StarkWare / Cairo 1.0)**, prioritizing post-quantum cryptographic security, zero trusted setup ceremonies, felt boolean constraint safety, hardware TEE attestation binding, and ultra-high scalability. Learners retain absolute self-sovereign ownership over their private interaction telemetry while selectively unlocking verified "Living Transcripts" to prospective employers, institutions, or peer networks.

### 1.2 Core Pillars
1. **Self-Sovereign Privacy & Hardware Attestation Binding**: Raw cognitive telemetry, biometric response times, keystroke dynamics, and dialogue logs never leave hardware-isolated cloud enclaves (**GCP Confidential Space**). Hardware attestation measurements (PCR0, WIF tokens) are cryptographically bound directly into zk-STARK public inputs (`tee_attestation_hash`).
2. **Stateful Multi-Agent Scaffolding & Double-Buffering**: Dialogue flow is governed by **LangGraph**, orchestrating an empathetic System 1 Socratic Tutor, a System 2 Reinforcement Learning Director, and an out-of-band Red Team Adversary operating via a stateful sliding-window double-buffered queue to guarantee latency SLAs ($\le 1.8\text{s}$).
3. **Anti-Fragile Evaluation**: Monolithic grades are replaced by cryptographically verified atomic micro-proofs with felt boolean range constraints (`assert witness.correct_i * (1 - witness.correct_i) == 0`), bounded by an **Epistemic Defense Triad** (Epistemic RAG, Socratic Deflection, Human Oracle Escalation).
4. **Continuous Hybrid Graph-Vector Ontology with Poincaré Distance**: Human knowledge is modeled without rigid taxonomies using **Neo4j with Vector Search**, combining Float64 Poincaré hyperbolic geometric embeddings (with norm clipping $\|\mathbf{u}\| \le 1 - 10^{-7}$) and custom Cypher distance UDFs with explicit Cypher graph relationships.
5. **Demonstrated Transfer via Proof of Teaching (PoTI Unification)**: The ultimate credential gate requires learners to reverse-teach concepts to a simulated "Turing Novice" LLM persona under the **Feynman Protocol**, issuing credentials when normalized $\text{PoTI} \ge 0.85$ (on a standardized scale of $0.0 - 1.0$).
6. **Quantum-Resistant zk-STARK Credentials**: Verifiable micro-proofs are generated using **zk-STARKs** (Cairo / StarkWare), ensuring transparent verification without trusted setups and long-term quantum security.
7. **Temporal Memory Decay & Prerequisite Gating**: Competence is non-static; credentials decay according to a modified Ebbinghaus curve with initial stability floor $S_{\min} = 1.0$ and iterative fixed-point resolution, requiring micro-friction recall pop-quizzes and gating advanced learning paths until prerequisites are re-verified.

---

## 2. Target User Personas

### 2.1 Persona 1: The Lifelong Learner ("Alex")
- **Profile**: Mid-career software engineer or self-directed scholar seeking mastery in advanced distributed systems and AI architecture.
- **Pain Points**: Traditional credentials (degrees, bootcamps) are static, expensive, easily spoofed, and don't reflect current active competence; online courses lack rigor and cognitive friction.
- **Goals**: Obtain un-gameable, cryptographically verifiable proofs of competence; retain 100% privacy over raw learning history and mistakes; maintain active recall through minimal friction.
- **Key Interactions**: Socratic dialogue sessions, pop-quiz micro-refreshers on mobile, Feynman reverse-teaching simulations, authorizing employer access to Skill Vault transcripts.

### 2.2 Persona 2: The Employer / Institutional Recruiter ("Elena")
- **Profile**: Technical Talent Partner or VP of Engineering hiring for mission-critical engineering roles.
- **Pain Points**: Resumes are fabricated; algorithmic screening tools rely on keyword matching; standard coding tests are easily gamed using LLMs; traditional degrees do not guarantee current ability.
- **Goals**: Query candidates' verified competence using custom weighted algorithms; verify that candidate skills are active (not decayed); inspect mathematically sound STARK micro-proofs with bound TEE attestation without invading candidate privacy.
- **Key Interactions**: Submitting GraphQL candidate evaluation queries, configuring custom skill-weighting profiles, inspecting cryptographic attestation roots.

### 2.3 Persona 3: The System Educator / Content Curator ("Dr. Marcus")
- **Profile**: Academic professor or open-source domain expert authoring cutting-edge curricula.
- **Pain Points**: Manual syllabus updating is slow; educational materials become obsolete quickly; no automated way to index new content into personalized learning pathways.
- **Goals**: Ingest raw course materials into the continuous ontology engine; set canonical ground-truth boundaries for Epistemic RAG filtering; receive protocol rewards when learners verify micro-proofs against authored nodes.
- **Key Interactions**: Ingesting Markdown/PDF/Video sources, reviewing domain node clustering in Neo4j, participating as a Human Oracle.

### 2.4 Persona 4: The Human Oracle Expert ("Sophia")
- **Profile**: Verified Subject Matter Expert (SME) participating in the platform's decentralized governance and dispute resolution layer.
- **Pain Points**: AI evaluators can occasionally fail on subtle, bleeding-edge domain nuances or novel edge cases.
- **Goals**: Resolve escalated evaluation disputes between learners and the Red Team Agent; earn protocol bounties and reputation by providing blinded, high-trust peer reviews.
- **Key Interactions**: Accessing the SME Dispute Board, reviewing anonymized interaction transcripts and frozen RAG context, casting consensus votes.

---

## 3. Core Product Features (F1 – F7)

### Feature 1 (F1): Enclave Privacy & Cryptographic Processing Layer (GCP Confidential Space & zk-STARKs)
- **F1.1 Isolation Boundary**: Raw telemetry (keystrokes, response latency, biometrics, full dialogue text) is ingested directly into **GCP Confidential Space** instances backed by AMD SEV-SNP hardware memory encryption.
- **F1.2 Hardware Attestation**: Enclave container integrity is validated using TPM 2.0 quotes and GCP Workload Identity Federation, releasing GCP KMS decryption keys only when PCR values match authorized image digests (`PCR0`, `PCR1`, `PCR8`).
- **F1.3 zk-STARK Proof Generation & TEE Attestation Binding**: Inside enclave RAM, evaluation results are compiled into succinct **zk-STARK proofs ($\pi$)** using **StarkWare / Cairo 1.0**. The Cairo circuit explicitly asserts felt boolean range bounds (`assert witness.correct_i * (1 - witness.correct_i) == 0`) for binary score inputs and binds `tee_attestation_hash` (derived from GCP Confidential Space PCR0 measurements and WIF OIDC tokens via Poseidon hash) directly as a mandatory public input. This certifies that demonstrated score $S_0 \ge S_{\text{threshold}}$ and originated within an attested TEE without offline verification decoupling or trusted setups.

### Feature 2 (F2): Multi-Agent Socratic Engine (LangGraph Stateful Orchestration & Double-Buffering)
- **F2.1 LangGraph State Machine**: Conversation flow is managed by a stateful cyclic LangGraph structure maintaining typed state schemas (`TypedDict`) and built-in Redis checkpointers for seamless session resume.
- **F2.2 System 1 Socratic Tutor**: Empathetic, interactive front-facing LLM agent that enforces cognitive friction ($\phi \in [0.45, 0.65]$), using elaborative interrogation and fading scaffolding.
- **F2.3 System 2 Director RL Agent**: POMDP policy engine evaluating real-time learner latency, error rates, and hesitation metrics to dynamically adjust difficulty (1–10 scale), novelty, and friction parameters.
- **F2.4 Asynchronous Red Team Adversary & Double-Buffering**: Background critic running out-of-band over an async Redis event bus, utilizing a stateful sliding-window double-buffered queue in LangGraph. Red Team critiques from turn $t$ evaluate and constrain turn $t$ without blocking System 1 first-token user latency SLAs ($\le 1.8\text{s}$).

### Feature 3 (F3): Anti-Fragile Evaluation Matrix & Epistemic Defense Triad
- **F3.1 Atomic Micro-Proofs**: Replaces monolithic grades with canonical JSON micro-proof payloads representing granular node mastery, enforcing felt boolean range constraints on score components.
- **F3.2 Epistemic RAG Constraints**: Red Team critiques are strictly bounded to ingested canonical curriculum namespaces in Neo4j/Qdrant, rejecting any critique lacking cosine similarity $\ge 0.85$ to retrieved ground truth.
- **F3.3 Socratic Deflection Engine**: For open-ended or disputed domains, the engine constructs a Directed Acyclic Graph ($\mathcal{G}_{\text{learner}}$) of user assertions, testing internal logical consistency rather than external empirical truth.
- **F3.4 Human Oracle Escalation**: Learners can freeze disputed sessions and stake tokens to trigger blinded multi-expert consensus ($K=3$ SMEs) on an anonymized dispute board.

### Feature 4 (F4): Continuous Hybrid Graph-Vector Ontology Engine (Neo4j with Custom Poincaré Vector Search)
- **F4.1 Native Graph-Vector Storage**: Knowledge is stored in **Neo4j Enterprise with Vector Search**, coupling continuous 3072-dimensional geometric embeddings with Cypher graph relationships (`:PREREQUISITE_FOR`, `:MAPS_TO`).
- **F4.2 Hyperbolic Poincaré Ball Modeling & Custom Search UDF**: Hierarchical skill trees are mapped into hyperbolic space ($\mathbb{B}^n$) using Poincaré disk geometry with Float64 precision and norm clipping ($\|\mathbf{u}\| \le 1 - 10^{-7}$) near the disk boundary to prevent floating-point underflow or division by zero. Search queries utilize a custom Neo4j Cypher UDF / plugin architecture and Euclidean projection mapping for exact Poincaré distance ($d_{\mathbb{B}}$) evaluation, overcoming native HNSW metric incompatibilities.
- **F4.3 Dynamic Vector Clustering**: New curricula are automatically ingested, embedded, and mapped to existing skill nodes without requiring manual taxonomy reorganization.

### Feature 5 (F5): The Feynman Protocol & "Turing Novice" Simulation
- **F5.1 Asynchronous Reverse-Teaching**: To earn top-tier credentials, the learner must act as teacher and guide a specialized "Turing Novice" LLM persona to conceptual epiphany.
- **F5.2 Turing Novice Emulation**: Precision-engineered persona configured with specific cognitive fallacies (literalism, flawed causal models, boundary blindness) and adjustable stubbornness ($\sigma \in [0.1, 0.9]$).
- **F5.3 Proof of Teaching (PoT) Credentialing**: Evaluator nodes grade the interaction across diagnostic precision, simplification clarity, analogy fidelity, and resolution efficiency, issuing a specialized zk-STARK PoT proof when normalized $\text{PoTI} \ge 0.85$ (on a standardized scale of $0.0 - 1.0$ matching TRD and `micro_proof_schema.json`).

### Feature 6 (F6): Cryptographic Half-Life & Temporal Decay System
- **F6.1 Parametric Decay Function**: Verified mastery decays over time according to $M(t) = M_0 \cdot \exp\left( -\left( \frac{\Delta t}{S \cdot D \cdot R} \right)^\alpha \right)$, parameterized by skill stability $S$ (with initial floor $S_{\min} = 1.0$), difficulty $D$, recency reinforcement $R$ (solved via iterative fixed-point solver), and volatility $\alpha$.
- **F6.2 Micro-Friction Pop-Quizzes**: When mastery drops into the critical decay zone ($0.30 \cdot M_0 \le M(t) < 0.50 \cdot M_0$), automated push notifications deliver a 3-minute Socratic scenario to mobile devices to restore stability.
- **F6.3 Prerequisite Gating Logic**: Access to advanced nodes is automatically locked if any parent prerequisite node decays below $\theta_{\text{prereq}} = 0.75$, inserting a mandatory 5-minute refresher before unlocking.

### Feature 7 (F7): Permissioned Living Transcripts & Employer Query Interface
- **F7.1 Self-Sovereign Transcript Access**: Learners grant temporary, granular access keys to prospective employers to query specific subsets of their Skill Vault.
- **F7.2 GraphQL Employer API**: Recruiters submit structured GraphQL queries specifying required skills, minimum effective scores (normalized $0.0 - 1.0$), employer weights ($w_i$), and maximum allowed decay age.
- **F7.3 Probabilistic Fit Matching**: The employer algorithm calculates composite match scores $W_{\text{composite}}$ incorporating decayed scores $S_i(t)$, prerequisite completion ratios, and hyperbolic vector proximity.

---

## 4. Acceptance Criteria & Success Metrics

### 4.1 System SLA & Performance Thresholds
| Metric Category | Target SLA / Threshold | Invalidation / Rejection Condition |
| :--- | :--- | :--- |
| **GCP Enclave Attestation Boot** | $\le 25 \text{ seconds}$ | $> 45 \text{ seconds}$ or PCR digest mismatch |
| **zk-STARK Proof Generation Time (Cairo / Stone)** | $\le 10.0 \text{ seconds}$ inside enclave | $> 15.0 \text{ seconds}$ |
| **zk-STARK Verification Latency** | $\le 12 \text{ milliseconds}$ | $> 35 \text{ milliseconds}$ |
| **System 1 Dialogue Response Latency** | $\le 1.8 \text{ seconds}$ (first token via double-buffering) | $> 3.5 \text{ seconds}$ |
| **Neo4j Graph-Vector Poincaré Hybrid Query** | $\le 45 \text{ milliseconds}$ (via custom UDF) | $> 120 \text{ milliseconds}$ |
| **Epistemic RAG Ground-Truth Precision** | $\ge 98.5\%$ factual grounding | $< 95.0\%$ grounding or uncited critique |
| **Feynman PoT Scoring Accuracy & Threshold** | $\text{PoTI} \ge 0.85$ (normalized $0.0 - 1.0$), $\ge 92.0\%$ SME correlation | $< 0.85$ or $< 85.0\%$ SME correlation |
| **Cairo Circuit Boolean Constraint Safety** | $100\%$ range assertion coverage (`correct_i * (1 - correct_i) == 0`) | Any unconstrained felt allowed |
| **TEE Attestation Public Input Binding** | $100\%$ verification of `tee_attestation_hash` in STARK proof | Missing or decoupled TEE attestation |

### 4.2 Key Product Performance Indicators (KPIs)
1. **Cognitive Retention Lift**: Learners utilizing the platform exhibit $\ge 40\%$ higher retention at 90 days compared to traditional passive video/text platforms.
2. **Employer Verification Efficiency**: Reduction in technical screening time for hiring partners by $\ge 70\%$, with zero instances of credential forgery or TEE decoupling.
3. **Dispute Resolution Rate**: $< 2.0\%$ of evaluation turns escalated to Human Oracles, with $\ge 90\%$ SME consensus agreement on resolved cases.

---
*End of PRD.md*
