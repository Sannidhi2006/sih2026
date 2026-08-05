# Project Implementation Roadmap

# Project Title: Self-Sovereign Socratic Engine & Human Capital Economic Protocol

**Document Version**: 1.1.0  
**Target Environment**: GCP Confidential Space & Neo4j Hybrid Infrastructure  
**Core Orchestration**: LangGraph Stateful Cyclic Framework  
**Cryptographic Proving Protocol**: zk-STARKs (StarkWare / Cairo)  

---

## Executive Summary & Phase Breakdown

The project implementation plan is organized into **5 sequential, milestone-driven phases**. Each phase specifies concrete deliverables, core technical focus areas, timelines, and verifiable acceptance test criteria.

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                               5-PHASE IMPLEMENTATION ROADMAP                            │
├───────────────────┬───────────────────┬───────────────────┬───────────────────┬─────────┤
│     PHASE 1       │     PHASE 2       │     PHASE 3       │     PHASE 4       │ PHASE 5 │
│ Enclave Privacy & │ Multi-Agent Engine│ Ontology Engine & │ Feynman Protocol &│ Employer│
│ GCP Confidential  │ Stateful LangGraph│ Neo4j Hybrid Graph│ Temporal Decay    │ API &   │
│ Space STARK Setup │  Orchestration    │   Vector Search   │   Skill Vault     │ Hardening│
└───────────────────┴───────────────────┴───────────────────┴───────────────────┴─────────┘
```

---

## Phase 1: Core Privacy & Hardware Enclave Infrastructure (Weeks 1 – 4)

### 1.1 Objective
Establish the hardware-isolated compute boundary in **GCP Confidential Space**, implement hardware root-of-trust attestation using GCP Workload Identity Federation (WIF) and GCP KMS, and deploy the initial **Cairo zk-STARK** circuit toolchain (Stone / Winterfell prover).

### 1.2 Deliverables
- **D1.1 Confidential VM Provisioning**: Automated Terraform scripts launching GCP `n2d-standard-8` Confidential VMs running hardened minimal Container OS (COS) with AMD SEV-SNP RAM encryption.
- **D1.2 GCP WIF & KMS Attestation Policy**: KMS Key Policies configured to release telemetry decryption keys only to OIDC JWT tokens bearing verified TPM 2.0 `PCR0` image digests.
- **D1.3 Cairo zk-STARK Baseline**: `skill_mastery.cairo` compiled to AIR (Algebraic Intermediate Representation), integrated with Stone STARK provers inside enclave RAM.

### 1.3 Phase 1 Acceptance Tests
1. **Attestation Integrity Test**: Attempt to launch an unauthorized container image inside Confidential Space. Verify that GCP KMS denies key release and returns HTTP 403.
2. **zk-STARK Proving Speed Benchmark**: Verify that generating a skill mastery STARK proof ($\pi$) inside enclave RAM takes $\le 3.5 \text{ seconds}$ for Cairo trace execution.
3. **Zero Operator Leakage Verification**: Execute memory inspection tools on host VM. Confirm all guest RAM returns encrypted ciphertext garbage.

---

## Phase 2: Multi-Agent Engine & Stateful Orchestration (Weeks 5 – 8)

### 2.1 Objective
Build and deploy the stateful tri-agent dialogue engine using **LangGraph Core**, backed by a Redis Async Event Bus for out-of-band context injection.

### 2.2 Deliverables
- **D2.1 LangGraph State Machine**: Implement typed state schemas (`TypedDict`) and Redis checkpointers managing cyclic turns between Learner and System 1 Socratic Tutor.
- **D2.2 System 2 Director RL Microservice**: Deploy POMDP RL agent tracking error rates, latency, and hesitation to dynamically tune difficulty (1–10 scale) and target friction ($\phi \in [0.45, 0.65]$).
- **D2.3 Asynchronous Red Team Adversary**: Build background critic running over Redis Pub/Sub, generating stealth advisory payloads to catch user fallacies.

### 2.3 Phase 2 Acceptance Tests
1. **LangGraph State Cycle Verification**: Verify seamless session pause and resume across network disconnections using Redis state checkpointers.
2. **Cognitive Friction Calibration Test**: Simulate user responses with high error rates. Verify that Director RL agent reduces difficulty by $\ge 1.5$ points on the subsequent turn.
3. **Stealth Payload Injection Test**: Verify that Red Team advisory payloads are injected into System 1 prompt context within $\le 300 \text{ ms}$ of user message submission.

---

## Phase 3: Hybrid Graph-Vector Ontology Engine & Epistemic Defense (Weeks 9 – 12)

### 3.1 Objective
Construct the continuous ontology store in **Neo4j with Vector Search**, implement Poincaré hyperbolic embeddings, and deploy the Epistemic Defense Triad.

### 3.2 Deliverables
- **D3.1 Neo4j Dual Store Setup**: Provision Neo4j Enterprise cluster storing Cypher prerequisite relationships (`:PREREQUISITE_FOR`) alongside 3072-dimensional HNSW vector indexes.
- **D3.2 Poincaré Hyperbolic Embedder**: Implement Poincaré disk transformation mapping skill tree hierarchy into unit ball space ($\mathbb{B}^n$).
- **D3.3 Epistemic RAG & Citation Layer**: Namespace-restricted retrieval pipeline enforcing $\ge 0.85$ cosine similarity for Red Team critiques.
- **D3.4 Human Oracle Escalation Contract**: Smart contract & SME dispute board handling blinded $K=3$ expert consensus on disputed sessions.

### 3.3 Phase 3 Acceptance Tests
1. **Neo4j Graph-Vector Query SLA**: Execute combined vector search and Cypher prerequisite traversal. Confirm execution time $\le 45 \text{ ms}$.
2. **Hallucination Suppression Test**: Inject out-of-curriculum facts into Red Team prompt. Verify that Epistemic RAG filter rejects the critique and forces re-generation.
3. **Dispute Freezing Test**: Trigger learner dispute. Confirm session status transitions to `FROZEN`, score penalties pause, and dispute payload appears on SME board.

---

## Phase 4: Feynman Protocol, Temporal Decay & Skill Vault (Weeks 13 – 16)

### 4.1 Objective
Implement the "Turing Novice" reverse-teaching harness, mathematical temporal decay curves, prerequisite gating, and StarkWare STARK recursive proof updating in the Skill Vault.

### 4.2 Deliverables
- **D4.1 Turing Novice LLM Persona**: Precision-engineered cognitive emulator with configurable fallacies (literalism, flawed causal models) and stubbornness ($\sigma \in [0.1, 0.9]$).
- **D4.2 Proof of Teaching (PoT) Evaluator**: Evaluator node calculating $\text{PoTI}$ scores ($0.30 \mathcal{S}_{\text{diag}} + 0.25 \mathcal{S}_{\text{simp}} + 0.25 \mathcal{S}_{\text{analogy}} + 0.20 \mathcal{S}_{\text{res}}$).
- **D4.3 Temporal Decay & Pop-Quiz Engine**: Background worker calculating $M(t)$ decay and sending mobile push notification pop-quizzes when score falls below $0.50 M_0$.
- **D4.4 StarkWare STARK Recursive Proof Update**: Enclave Cairo STARK recursive proving scheme updating state commitments in $O(1)$ verification space.

### 4.3 Phase 4 Acceptance Tests
1. **PoT Scoring Correlation**: Benchmark PoT evaluator against human SME grading across 50 sample reverse-teaching transcripts. Confirm $\ge 92\%$ scoring correlation.
2. **Prerequisite Gating Enforcement**: Manually decay a foundational skill below $\theta_{\text{prereq}} = 0.75$. Verify that advanced skill nodes are automatically locked.
3. **STARK Recursive Proof Verification**: Execute 10 consecutive credential updates on a single skill node. Verify public STARK verification cost remains constant ($< 12 \text{ ms}$).

---

## Phase 5: Permissioned Living Transcripts, Employer API & Production Hardening (Weeks 17 – 20)

### 5.1 Objective
Deploy the GraphQL Employer Query API, implement dynamic weighted fit algorithms, execute comprehensive security audits, and perform end-to-end load testing.

### 5.2 Deliverables
- **D5.1 GraphQL Employer Query API**: Endpoint allowing recruiters to evaluate candidates using custom weights ($w_i$), decay constraints, and minimum thresholds.
- **D5.2 Self-Sovereign Access Key Portal**: Client UI feature enabling learners to generate temporary, scoped access tokens for employers.
- **D5.3 Production Hardening & SLA Audit**: Complete load testing, vulnerability scanning, and end-to-end security attestation verification.

### 5.3 Phase 5 Acceptance Tests
1. **GraphQL Fit Match SLA**: Execute complex multi-skill employer queries across 10,000 candidate profiles. Confirm response times $\le 150 \text{ ms}$.
2. **End-to-End Penetration Test**: Perform red-team attack on enclave network interface. Confirm zero raw telemetry leakage outside GCP Confidential Space.
3. **Full System Load Test**: Benchmark system under 5,000 concurrent Socratic dialogue sessions. Confirm System 1 first-token response latency $\le 1.8 \text{ seconds}$.

---
*End of Roadmap.md*
