# System Architecture Document

# Project Title: Self-Sovereign Socratic Engine & Human Capital Economic Protocol

**Document Version**: 1.2.0  
**Status**: Approved Hardened Production Architecture  
**Target Cloud Infrastructure**: GCP Confidential Space & Neo4j Hybrid Graph-Vector DB  
**Core Orchestration**: LangGraph Stateful Cyclic Framework with Async Double-Buffering  
**Cryptographic Proving Protocol**: zk-STARKs (StarkWare / Cairo 1.0) with Hardware TEE Binding  

---

## Executive Summary & Architecture Overview

The Platform is an omnivorous Socratic learning engine and verifiable economic protocol for human capital. It decouples **private cognitive evaluation** from **public credential verification** to guarantee self-sovereign privacy while delivering personalized learning pathways driven by state-of-the-art multi-agent LLM systems.

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                     LEARNER CLIENT UI                                            │
│  - Web / Mobile App with TLS 1.3 Attested Endpoint                                               │
└────────────────────────────────────────────────┬─────────────────────────────────────────────────┘
                                                 │ Interactive Dialogue & Telemetry Stream
                                                 ▼
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                SECURE CLOUD ENCLAVE BOUNDARY                                     │
│  (GCP Confidential Space: AMD SEV-SNP Hardware RAM Encryption + GCP WIF Attestation)             │
│                                                                                                  │
│  ┌────────────────────────────────────────────────────────────────────────────────────────────┐  │
│  │                     LANGGRAPH MULTI-AGENT ENGINE WITH DOUBLE-BUFFERING                     │  │
│  │                                                                                            │  │
│  │  ┌────────────────────────┐ Directives ┌────────────────────────┐ Async Queue ┌──────────┐ │  │
│  │  │  System 2 Director     ├───────────►│  System 1 Socratic     │◄────────────┤ Red Team │ │  │
│  │  │  (POMDP RL Agent)      │            │  Tutor Agent           │ Double-Buff │Adversary │ │  │
│  │  └────────────────────────┘            └───────────┬────────────┘ Queue       └──────────┘ │  │
│  └────────────────────────────────────────────────────┼───────────────────────────────────────┘  │
│                                                       │ Raw Telemetry & Evaluated Score          │
│                                                       ▼                                          │
│  ┌────────────────────────────────────────────────────────────────────────────────────────────┐  │
│  │             CAIRO 1.0 zk-STARK PROVING ENGINE (Stone / Winterfell Prover)                 │  │
│  │  - Felt Boolean Range Safety: assert correct_i * (1 - correct_i) == 0                      │  │
│  │  - Mandatory Public Input Binding: tee_attestation_hash = PoseidonHash(PCR0, WIF_Token)    │  │
│  │  - Output: Quantum-Resistant STARK Micro-Proof π + Public Commitment C + Bound TEE Hash   │  │
│  └────────────────────────────────────────────────────┬───────────────────────────────────────┘  │
└───────────────────────────────────────────────────────┼──────────────────────────────────────────┘
                                                        │ Signed (x, π, tee_attestation_hash) Proof
                                                        ▼
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    PUBLIC PERMISSIONED SKILL VAULT                               │
│  - On-Chain / Decentralized Storage of Verified zk-STARK Micro-Proofs & Bound TEE Hashes         │
│  - Employer GraphQL Query Engine (Evaluates candidate fit using decayed normalized scores)       │
└───────────────────────────────────────────────────────▲──────────────────────────────────────────┘
                                                        │ Graph-Vector Semantic Verification
┌───────────────────────────────────────────────────────┴──────────────────────────────────────────┐
│                                CONTINUOUS HYBRID ONTOLOGY ENGINE                                 │
│  - Neo4j with Vector Search: Stores 3072D Embeddings & Cypher Prerequisite Graph Relationships   │
│  - Custom Cypher Poincaré Distance UDF (d_B) with Float64 Norm Clipping (||u|| <= 1 - 10^-7)    │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## Dedicated Subsystem Specifications

### 1. Multi-Agent Engine Architecture (LangGraph Orchestration & Double-Buffering)

The pedagogical engine abandons single-LLM chat loops in favor of a stateful, tri-agent architecture orchestrated by **LangGraph Core**, utilizing a **stateful sliding-window double-buffered queue** and backed by a **Redis Event Bus**.

```
                                ┌─────────────────────────┐
                                │     Learner (User)      │
                                └────────────┬────────────┘
                                             │ User Message
                                             ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│ LangGraph State Graph Workflow (Async Double-Buffered Execution)                                │
│                                                                                                 │
│  ┌───────────────────────┐  Director Parameters   ┌──────────────────────────────────────────┐  │
│  │   State Injector      ├───────────────────────►│         System 1 Socratic Tutor         │  │
│  │ (Double-Buffer Queue) │                        │  (Empathetic Scaffolding Engine)         │  │
│  └───────────▲───────────┘                        └────────────────────┬─────────────────────┘  │
│              │ Double-Buffered                                         │                        │
│              │ Critique (Turn t-1/t)                                   ▼                        │
│  ┌───────────┴───────────┐                        ┌──────────────────────────────────────────┐  │
│  │ Red Team Redis Buffer │                        │    Learner UI Response (<= 1.8s SLA)     │  │
│  └───────────▲───────────┘                        └──────────────────────────────────────────┘  │
└──────────────┼──────────────────────────────────────────────────────────────────────────────────┘
               │ (Async Pub/Sub Channel)
               │
┌──────────────┴──────────────────────────────────────────────────────────────────────────────────┐
│ Asynchronous Background Worker Pool (Redis Pub/Sub Bus)                                          │
│                                                                                                 │
│  ┌──────────────────────────────────────────┐     ┌──────────────────────────────────────────┐  │
│  │          Red Team Adversary Agent        │     │       System 2 Director / RL Agent       │  │
│  │  - Epistemic RAG Grounding Verification  │     │  - POMDP Learner Profile Tracking        │  │
│  │  - Socratic Deflection DAG Generation    │     │  - Dynamic Difficulty & Friction Update  │  │
│  └──────────────────────────────────────────┘     └──────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
```

#### Tri-Agent Breakdown & Double-Buffering Protocol:
1. **System 1 Socratic Tutor**: Interactive front-facing agent providing empathetic, patient, and intellectually rigorous scaffolding. It maintains target cognitive friction ($\phi \in [0.45, 0.65]$) using elaborative interrogation and fading scaffolding.
2. **System 2 Director RL Agent**: Policy engine tracking learner state as a POMDP ($S_t = [\mathbf{v}_{\text{mastery}}, \text{ErrorRate}_t, \text{Latency}_t, \text{Hesitation}_t]$). It dynamically updates difficulty (1–10 scale), novelty distance, and target friction.
3. **Red Team Adversary Agent**: Asynchronous critic running out-of-band over Redis. It evaluates user responses against ground-truth RAG chunks, detects fallacies, and injects stealth advisory payloads into System 1's prompt context via a **sliding-window double-buffered queue**. Turn $t$ starts rendering within the $\le 1.8\text{s}$ SLA using turn $t-1$'s buffered critique context, while turn $t$'s critique processes concurrently. Websocket token cancellation interrupts rendering if a critical fallacy is flagged.

---

### 2. ZKP Skill Vault & GCP Confidential Space Enclave Pipeline (zk-STARKs & TEE Binding)

To balance large LLM compute requirements with strict user privacy, cognitive evaluation is processed inside **GCP Confidential Space**.

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    GCP CONFIDENTIAL SPACE VM                                     │
│  (AMD SEV-SNP RAM Encryption + Hardened Minimal Container OS + TPM 2.0 Attestation)              │
│                                                                                                  │
│  1. Telemetry Ingestion ──► 2. Socratic Evaluation ──► 3. Cairo STARK Prover ──► 4. WIF Signing  │
│                                                                                                  │
│  [ TPM Quote ] ──► GCP Workload Identity Federation ──► PCR0 OIDC Token ──► GCP KMS Key Release  │
│                                                                 │                                │
│                                                                 ▼                                │
│                                                tee_attestation_hash = Poseidon(PCR0, WIF_Token)  │
│                                                                 │                                │
│                                                                 ▼ (Mandatory Public Input)       │
│                                                Cairo zk-STARK Prover Engine                      │
└────────────────────────────────────────────────┬─────────────────────────────────────────────────┘
                                                 │ Signed (x, π_STARK, tee_attestation_hash) Proof
                                                 ▼
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   PUBLIC PERMISSIONED SKILL VAULT                                │
│  - Stores (SkillNodeID, LearnerPubKey, Commitment C, STARK Proof π, tee_attestation_hash)        │
│  - Verifies STARK Proof π & TEE Hardware Binding without trusted setups and post-quantum safety  │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

#### Attestation Protocol & Felt Hardening:
1. **Hardware Root of Trust**: AMD SEV-SNP generates a hardware report bound to TPM 2.0 `PCR0` (container digest) and `PCR8` (service account identity).
2. **GCP Workload Identity Federation (WIF)**: Evaluates the TPM quote and issues a short-lived OIDC token.
3. **GCP KMS Decryption**: GCP KMS Key Policy verifies that the OIDC token claims match authorized `PCR0` image hashes before releasing telemetry decryption keys to enclave RAM.
4. **zk-STARK Proving & Public TEE Binding**: Inside enclave memory, Cairo 1.0 STARK prover generates proof $\pi$. The Cairo program enforces range bounds on binary inputs (`assert witness.correct_i * (1 - witness.correct_i) == 0`) and binds `tee_attestation_hash` (`PoseidonHash(PCR0, WIF_Token_Hash)`) directly as a public input.

#### Cairo 1.0 Contract Code Snippet (`skill_mastery.cairo`):
```cairo
// Cairo 1.0 zk-STARK Contract: Hardened Felt Range Bounds & Public TEE Attestation Binding
%builtins output pedersen range_check
from starkware.cairo.common.math import assert_le_felt, assert_nn_le

struct TelemetryWitness {
    latency_1: felt, latency_2: felt, latency_3: felt, latency_4: felt, latency_5: felt,
    correct_1: felt, correct_2: felt, correct_3: felt, correct_4: felt, correct_5: felt,
}

func verify_skill_mastery{pedersen_ptr: HashBuiltin*, range_check_ptr}(
    witness: TelemetryWitness, required_threshold: felt, learner_pubkey: felt, tee_attestation_hash: felt
) -> (demonstrated_score: felt, bound_tee_hash: felt) {
    alloc_locals;
    // Hardened Felt Range Constraints
    assert witness.correct_1 * (1 - witness.correct_1) = 0;
    assert witness.correct_2 * (1 - witness.correct_2) = 0;
    assert witness.correct_3 * (1 - witness.correct_3) = 0;
    assert witness.correct_4 * (1 - witness.correct_4) = 0;
    assert witness.correct_5 * (1 - witness.correct_5) = 0;

    // Minimum Latency Floor (2000ms)
    assert_nn_le(2000, witness.latency_1); assert_nn_le(2000, witness.latency_2);
    assert_nn_le(2000, witness.latency_3); assert_nn_le(2000, witness.latency_4);
    assert_nn_le(2000, witness.latency_5);

    let total_score = (witness.correct_1 + witness.correct_2 + witness.correct_3 + witness.correct_4 + witness.correct_5) * 20;
    assert_le_felt(required_threshold, total_score);
    assert_nn_le(1, tee_attestation_hash);
    return (demonstrated_score=total_score, bound_tee_hash=tee_attestation_hash);
}
```

---

### 3. Continuous Ontology Engine (Neo4j Hybrid Graph-Vector DB & Custom Poincaré UDF)

The Ontology Engine avoids rigid taxonomies by combining 3072-dimensional vector embeddings with Cypher graph relationships in **Neo4j Enterprise with Custom Poincaré Vector Search**.

```
 ┌──────────────────────────────────────────────────────────────────────────────────────────────┐
 │                              NEO4J HYBRID GRAPH-VECTOR DATABASE                              │
 └──────────────────────────────────────────────┬───────────────────────────────────────────────┘
                                                │
                 ┌──────────────────────────────┴──────────────────────────────┐
                 ▼                                                             ▼
 ┌──────────────────────────────────────────────┐              ┌────────────────────────────────┐
 │ Cypher Graph Dependency Structure            │              │ Custom Poincaré Vector Index   │
 │ - Nodes: `:SkillNode { id, name }`           │◄────────────►│ - 3072D Vector Embeddings      │
 │ - Edges: `(:SkillNode)-[:PREREQUISITE_FOR]->`│  Matched via │ - Custom Cypher APOC/Java UDF  │
 │ - Edges: `(:Curriculum)-[:MAPS_TO]->`        │  `node_id`   │ - Float64 Norm Clipping        │
 └──────────────────────────────────────────────┘              │   (||u|| <= 1 - 10^-7) for d_B │
                                                               └────────────────────────────────┘
```

#### Hyperbolic Poincaré Ball Geometry & Float64 Boundary Precision:
Skill nodes are embedded into hyperbolic space ($\mathbb{B}^n$) using Poincaré disk geometry. Broad, foundational concepts lie near the origin ($\|\mathbf{u}\| \approx 0$), while specialized micro-proofs lie near the boundary ($\|\mathbf{u}\| \to 1$). 

Because native Neo4j HNSW vector indices only support Cosine/Euclidean metrics (which yield 0% recall for hyperbolic spaces), vector search uses a custom Neo4j Cypher APOC / Java UDF plugin with Euclidean projection mapping. To prevent floating-point underflow or division-by-zero errors near boundary edges, all calculations use **Float64 precision** and **norm clipping** ($\|\mathbf{u}\| \le 1 - 10^{-7}$):

$$d_{\mathbb{B}}(\mathbf{u}, \mathbf{v}) = \text{arcosh}\left( 1 + 2 \frac{\|\mathbf{u} - \mathbf{v}\|^2}{(1 - \|\mathbf{u}\|^2)(1 - \|\mathbf{v}\|^2)} \right)$$

---

### 4. Anti-Fragile Evaluation & Epistemic Defense Triad

To prevent LLM hallucination, prompt injection, and sycophancy, the evaluation engine enforces an **Epistemic Defense Triad**:

```
                                ┌──────────────────────────────────┐
                                │     Epistemic Defense Triad      │
                                └────────────────┬─────────────────┘
                                                 │
         ┌──────────────────────────────────────┼──────────────────────────────────────┐
         ▼                                      ▼                                      ▼
┌─────────────────────────────────┐   ┌─────────────────────────────────┐   ┌─────────────────────────────────┐
│ 1. Epistemic RAG Constraints    │   │ 2. Socratic Deflection Engine   │   │ 3. Human Oracle Escalation      │
│ - Strict namespace filtering    │   │ - Assertion Graph DAG           │   │ - Session Freeze & Staking      │
│ - Cosine Similarity >= 0.85     │   │   G_learner = (V_stmt, E_infer) │   │ - Blinded K=3 SME Consensus     │
│ - Mandatory chunk citations     │   │ - Internal logic consistency    │   │ - Dispute Board Payouts         │
└─────────────────────────────────┘   └─────────────────────────────────┘   └─────────────────────────────────┘
```

---

### 5. Feynman Protocol & "Turing Novice" Simulation (PoTI Normalized Unification)

The ultimate credential gate tests demonstrated transfer by requiring the learner to teach a concept to a simulated "Turing Novice" LLM persona.

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                FEYNMAN REVERSE-TEACHING HARNESS                                  │
│                                                                                                  │
│  ┌─────────────────┐   Explanation & Analogies   ┌────────────────────────────────────────────┐  │
│  │ User (Teacher)  ├────────────────────────────►│ Turing Novice LLM Persona                  │  │
│  └────────▲────────┘                             │ (Fallacy Categories A-D, Stubbornness σ)   │  │
│           │ Socratic Probing & Confusion         └─────────────────────┬──────────────────────┘  │
│           └────────────────────────────────────────────────────────────┘                         │
│                                                                                                  │
│                                      Shadow Transcript Capture                                   │
│                                                  │                                               │
│                                                  ▼                                               │
│                                      ┌───────────────────────┐                                   │
│                                      │ Evaluator Node Rubric │                                   │
│                                      └───────────┬───────────┘                                   │
│                                                  │ PoTI Score >= 0.85 (Normalized Scale 0.0-1.0) │
│                                                  ▼                                               │
│                                      ┌───────────────────────┐                                   │
│                                      │ zk-STARK Proof of     │                                   │
│                                      │ Teaching Credential   │                                   │
│                                      └───────────────────────┘                                   │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

#### Composite Proof of Teaching Index ($\text{PoTI}$ Standardized):
$$\text{PoTI} = 0.30 \cdot \mathcal{S}_{\text{diag}} + 0.25 \cdot \mathcal{S}_{\text{simp}} + 0.25 \cdot \mathcal{S}_{\text{analogy}} + 0.20 \cdot \mathcal{S}_{\text{res}}$$
*All sub-scores and composite $\text{PoTI}$ are strictly normalized on the scale $0.0 - 1.0$. Qualification threshold is $\text{PoTI} \ge 0.85$.*

---

### 6. Cryptographic Half-Life & Temporal Decay System

Credentials in the Skill Vault decay over time following an exponential decay curve with initial stability floor $S_{\min} = 1.0$ and iterative fixed-point solver:

$$M(t) = M_0 \cdot \exp\left( -\left( \frac{\Delta t}{S \cdot D \cdot R} \right)^\alpha \right)$$

```
  Mastery Score M(t) [Normalized 0.0 - 1.0 Scale]
   1.0 ──┐ (Initial Verification M_0)
         │\
   0.85  │ \ ── Healthy Maintenance Zone (No Action Required)
         │  \
   0.70 ─┼───\──► [ WARNING THRESHOLD ] ──► Passive Refresher Card in App
         │    \
   0.50 ─┼─────\─► [ CRITICAL THRESHOLD ] ─► 3-Minute Mobile Pop-Quiz Push Notification
         │      \
   0.30 ─┼───────\► [ RE-ATTESTATION REQ ] ──► Prerequisite Locked for Advanced Nodes
         └────────┴──────────────────────────────────────────────────────► Time (Days)
```

---

## Abstract Logical Data Flows (Mermaid Sequence Diagrams)

### Data Flow 1: Learner-Tutor Stateful Dialogue Loop (LangGraph, Redis & Async Double-Buffering)

```mermaid
sequenceDiagram
    autonumber
    actor Learner as Learner Device (UI)
    participant Enclave as GCP Confidential Space Enclave
    participant LG as LangGraph Engine
    participant Redis as Redis Event Bus & Double-Buffer Queue
    participant Director as System 2 Director (RL)
    participant RedTeam as Red Team Adversary

    Learner->>Enclave: Transmit TLS 1.3 Encrypted Prompt & Telemetry
    Enclave->>LG: Dispatch to LangGraph Stateful Graph
    LG->>Redis: Fetch Turn t-1 Double-Buffered Critique Context
    
    par Async Out-of-Band Analysis (Turn t)
        LG->>RedTeam: Publish User Message Event for Turn t to Redis
        RedTeam->>RedTeam: Evaluate Epistemic RAG & Logic DAG
        RedTeam-->>Redis: Buffer Turn t RedTeamCritique Payload
    and POMDP Parameter Update
        LG->>Director: Publish POMDP State (Latency, Errors)
        Director->>Director: Execute PPO Policy Step
        Director-->>Redis: Write New DirectorParameters
    end

    Redis-->>LG: Inject Turn t-1 Critique Advisory & Director Directives
    LG->>LG: Execute System 1 Tutor Node Prompt Rendering
    LG->>Enclave: Stream Response to Enclave
    Enclave-->>Learner: Render Response to User UI (First Token <= 1.8s SLA)
```

---

### Data Flow 2: Enclave Telemetry Ingestion to zk-STARK Generation & TEE Binding

```mermaid
sequenceDiagram
    autonumber
    participant App as Learner Mobile App
    participant COS as GCP Confidential Space (AMD SEV-SNP)
    participant WIF as GCP Workload Identity Federation
    participant KMS as GCP Cloud KMS
    participant Cairo as Cairo 1.0 zk-STARK Engine (Stone Prover)
    participant Vault as Permissioned Skill Vault

    App->>COS: Establish Attested TLS 1.3 Connection
    COS->>WIF: Submit TPM 2.0 Quote (PCR0, PCR1, PCR8)
    WIF->>WIF: Validate AMD Hardware Root CA & Image Digest
    WIF-->>COS: Issue Short-Lived OIDC JWT Token
    COS->>KMS: Present OIDC JWT Token for Decryption Key Release
    KMS-->>COS: Decrypt & Release Telemetry Key to RAM
    COS->>COS: Compute Socratic Score S_0 & tee_attestation_hash = Poseidon(PCR0, WIF_Token)
    COS->>Cairo: Construct Witness Payload (Felt Range Constrained) + Public tee_attestation_hash
    Cairo->>Cairo: Execute Stone STARK Prover (Generate STARK Proof π)
    COS->>Vault: Export Signed Payload Tuple (SkillID, PubKey, STARK π, C, tee_attestation_hash)
    Vault->>Vault: Verify STARK Proof π & TEE Hardware Binding (Quantum-Resistant Check)
```

---

### Data Flow 3: Neo4j Graph-Vector Hybrid Search (Custom Poincaré UDF)

```mermaid
sequenceDiagram
    autonumber
    participant Ingestion as Curriculum Ingestion Pipeline
    participant Neo4jGraph as Neo4j Cypher Graph Engine
    participant Neo4jUDF as Neo4j Poincaré Custom UDF (Float64 Norm Clipped)
    participant QueryEngine as Socratic Query Engine

    Ingestion->>Neo4jGraph: Create Skill Nodes & :PREREQUISITE_FOR Relationships
    Ingestion->>Neo4jUDF: Store 3072D Hyperbolic Vector Embeddings (||u|| <= 1 - 10^-7)
    
    QueryEngine->>Neo4jUDF: Search Top-K Hyperbolic Nearest Vectors via Cypher UDF
    Neo4jUDF-->>QueryEngine: Return Candidate Skill Node IDs & Hyperbolic Distances d_B
    QueryEngine->>Neo4jGraph: Execute Cypher Prerequisite Check
    Note over Neo4jGraph: MATCH (p:SkillNode)-[:PREREQUISITE_FOR*]->(target)\nRETURN p, p.mastery_score
    Neo4jGraph-->>QueryEngine: Return Full Graph Dependency Tree & Decayed Scores
```

---

### Data Flow 4: Employer Living Transcript Verification

```mermaid
sequenceDiagram
    autonumber
    actor Recruiter as Employer Recruiter
    participant GraphQL as Employer GraphQL API Engine
    participant Vault as Permissioned Skill Vault
    participant Decayer as Temporal Decay Engine
    participant STARKVerifier as Public zk-STARK Verifier Contract

    Recruiter->>GraphQL: Submit evaluateCandidateFit(LearnerKey, JobProfile)
    GraphQL->>Vault: Fetch Candidate Micro-Proofs & tee_attestation_hash
    Vault-->>GraphQL: Return Micro-Proof Payloads (STARK Proofs π, Timestamps, M_0, tee_attestation_hash)
    
    loop For Each Required Skill Node
        GraphQL->>Decayer: Calculate Effective Decayed Score S_i(t) (Normalized 0.0 - 1.0)
        Decayer-->>GraphQL: Return Decayed Score S_i(t)
        GraphQL->>STARKVerifier: Verify STARK Proof π_i & tee_attestation_hash against Commitment C_i
        STARKVerifier-->>GraphQL: Return Verification Status (TRUE/FALSE)
    end

    GraphQL->>GraphQL: Calculate Composite Match W_composite = Σ w_i * S_i(t)
    GraphQL-->>Recruiter: Return CandidateMatchResult (Fit Score, Breakdown, TEE Verification Status)
```

---

## Concrete Technology Stack Specification

| Component | Selected Technology | Specific Version / Details | Operational Role |
| :--- | :--- | :--- | :--- |
| **Hardware Enclave** | GCP Confidential Space | COS Hardened Image, AMD SEV-SNP VMs | Hardware isolated execution for raw telemetry. |
| **Key Attestation & TEE Binding** | GCP KMS & WIF | TPM 2.0 Quote, OIDC JWT Tokens, `tee_attestation_hash` | Hardware-gated key release & cryptographic TEE-ZKP public binding. |
| **Agent Orchestrator**| LangGraph Core & Double-Buffering | Python 3.11+, LangGraph `0.2.x`, Double-Buffered Queue | Stateful cyclic dialogue graph & non-blocking $\le 1.8\text{s}$ SLA. |
| **Pub/Sub & Caching** | Redis Enterprise | Redis `7.2+` Async Pub/Sub & Cluster | Ephemeral state buffering & double-buffered critique channels. |
| **Database Layer** | Neo4j Enterprise | Neo4j `5.20+` with Custom Poincaré Cypher UDF | Dual Graph + Vector storage (3072D embeddings, Float64, norm clipped). |
| **ZKP DSL & Prover** | **zk-STARKs (StarkWare / Cairo 1.0)** | Cairo `2.6+`, Stone / Winterfell Prover | Felt boolean assertions (`correct_i * (1 - correct_i) == 0`), quantum-resistant proving. |
| **Recursive ZKP** | StarkWare Recursive Prover | Cairo STARK Recursive Folding | Constant-size credential decay state updates. |
| **RAG Reranker** | Cohere Rerank / BGE | `bge-reranker-large` / Cohere API | Epistemic RAG citation verification layer. |
| **API Layer** | GraphQL & FastAPI | Strawberry GraphQL, Python FastAPI | Employer query & learner client gateway. |

---
*End of architecture.md*
