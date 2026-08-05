# Technical Requirements Document (TRD)

# Project Title: Self-Sovereign Socratic Engine & Human Capital Economic Protocol

**Document Version**: 1.2.0  
**Target Platform**: GCP Confidential Space & Neo4j Hybrid Graph-Vector Infrastructure  
**Core Orchestration**: LangGraph Stateful Cyclic Framework with Async Double-Buffering  
**Cryptographic Proving Protocol**: zk-STARKs (StarkWare / Cairo 1.0) with Hardware TEE Binding  

---

## 1. Architectural Stack & Infrastructure Requirements

### 1.1 Core Component Matrix

| Architectural Layer | Selected Technology / Framework | Infrastructure & Deployment Specs | Architectural Rationale |
| :--- | :--- | :--- | :--- |
| **Secure Cloud Enclave (SCE)** | **GCP Confidential Space** | AMD SEV-SNP VMs (`n2d-standard-8`), Hardened COS, GCP Workload Identity Federation, GCP KMS PCR policies. | Provides hardware-level RAM encryption, hardware root-of-trust attestation, zero operator visibility, and seamless GCP KMS integration. |
| **Multi-Agent Orchestration** | **LangGraph Core with Async Double-Buffering** | Stateful cyclic execution graph, sliding-window double-buffered queue, Redis async event bus, Postgres/Redis checkpointer. | Provides deterministic state transitions, native HITL breakpoints, context-isolated sub-graphs, and guarantees $\le 1.8\text{s}$ first-token SLA without unconstrained output leaks. |
| **Ontology Engine Storage** | **Neo4j Enterprise with Custom Poincaré Vector Search** | Hybrid Cypher graph DB, 3072D vector index, custom Cypher UDF / plugin architecture, Euclidean projection mapping, Float64 norm clipping ($\|\mathbf{u}\| \le 1 - 10^{-7}$). | Eliminates dual-database latency, models true hyperbolic hierarchy depth ($d_{\mathbb{B}}$), and avoids 0% recall metric incompatibilities of native HNSW Cosine indices. |
| **Zero-Knowledge Proving (ZKP)** | **zk-STARKs (StarkWare / Cairo 1.0)** | Cairo 1.0 AIR contract, Stone / Winterfell STARK prover, explicit felt boolean assertions (`correct_i * (1 - correct_i) == 0`), TEE attestation hash binding (`tee_attestation_hash`). | Guarantees post-quantum resistance, zero trusted setups, felt range safety against forgery, and cryptographic binding between TEE attestation and STARK proof $\pi$. |
| **Epistemic RAG Indexing** | **Vertex AI Search & Neo4j Vector** | Namespace-restricted chunking, Cohere Rerank / BGE-Reranker-Large cross-encoder. | Guarantees strict factual citations for Red Team critiques, eliminating LLM hallucinations. |
| **Caching & Ephemeral Pub/Sub** | **Redis Enterprise Cluster** | Async Pub/Sub channels, in-memory state snapshotting for LangGraph checkpointers, double-buffered critique channels. | Low-latency out-of-band communication between synchronous Tutor turns and async background Red Team / Director workers. |

---

## 2. Component Specifications & System Constraints

### 2.1 Hardware Enclave Pipeline & TEE Binding (GCP Confidential Space)
1. **Compute Instance Type**: GCP `n2d-standard-8` Confidential VM featuring AMD SEV-SNP (Secure Encrypted Virtualization-Secure Nested Paging).
2. **Hardened Operating System**: Google Confidential Container OS (COS) with read-only root filesystem, disabled SSH, disabled root console, and disabled serial logs.
3. **Attestation & Key Release Flow**:
   - TPM 2.0 Quote generated at boot containing PCR values (`PCR0`: COS kernel image hash; `PCR1`: Container binary hash; `PCR8`: IAM identity).
   - Enclave passes TPM Quote to **GCP Workload Identity Federation (WIF)**.
   - WIF verifies AMD Root Certificate signature and issues a short-lived OIDC JWT Token containing PCR0 measurement and identity claims.
   - Decryption key for telemetry and private learner keys is fetched from **GCP KMS** using Key Policies requiring OIDC JWT claims to match `PCR0` digests exactly.
   - **zk-STARK Public Binding**: The `tee_attestation_hash` digest (`PoseidonHash(PCR0, WIF_Token_Hash)`) is injected directly into the Cairo zk-STARK circuit as a mandatory public input, preventing offline proof decoupling.

```json
{
  "bindings": [
    {
      "role": "roles/cloudkms.cryptoKeyDecrypter",
      "members": [
        "principalSet://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/enclave-pool/attribute.swname/CONFIDENTIAL_SPACE"
      ],
      "condition": {
        "title": "EnclaveImageMatch",
        "expression": "assertion.submods.container.image_digest == 'sha256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'"
      }
    }
  ]
}
```

---

### 2.2 Multi-Agent LangGraph Orchestration Specification & Double-Buffering

```python
# langgraph_state_schema.py
from typing import TypedDict, List, Optional, Dict, Any

class LearnerPOMDPState(TypedDict):
    mastery_vector: Dict[str, float]
    error_rate: float
    response_latency_ms: int
    hesitation_index: float
    feynman_score: float

class DirectorParameters(TypedDict):
    difficulty_level: int        # Scale 1-10
    novelty_distance: float      # Scale 0.0-1.0
    target_friction: float       # Scale 0.1-0.9
    scaffolding_strategy: str    # e.g., "ELABORATIVE_INTERROGATION"

class RedTeamCritiquePayload(TypedDict):
    vulnerability_type: str
    flaw_summary: str
    epistemic_citation: str
    suggested_counterexample: str
    stealth_injection_prompt: str
    turn_id: int

class DoubleBufferedCritiqueQueue(TypedDict):
    turn_t_minus_1_critique: Optional[RedTeamCritiquePayload]
    turn_t_active_critique: Optional[RedTeamCritiquePayload]
    pending_async_futures: List[str]

class SocraticDialogueState(TypedDict):
    session_id: str
    learner_id: str
    skill_node_id: str
    messages: List[Dict[str, str]]
    pomdp_state: LearnerPOMDPState
    director_params: DirectorParameters
    red_team_advisory: Optional[RedTeamCritiquePayload]
    double_buffer_queue: DoubleBufferedCritiqueQueue
    turn_counter: int
```

#### Async Double-Buffering Mechanism:
To satisfy the System 1 first-token response latency SLA ($\le 1.8\text{s}$), Red Team critiques execute asynchronously via Redis Pub/Sub. LangGraph maintains a stateful sliding-window double-buffered queue: turn $t$ begins streaming using the double-buffered critique state evaluated during turn $t-1$, while launching asynchronous background critique for turn $t$. If a critical fallacy is flagged mid-stream, websocket token cancellation interrupts rendering.

---

## 3. Cryptographic & Mathematical Specifications

### 3.1 Cairo zk-STARK Program Contract (`skill_mastery.cairo`)

```cairo
// Cairo 1.0 zk-STARK Contract: Verifies Cognitive Telemetry, Asserting Felt Range & TEE Binding
%builtins output pedersen range_check

from starkware.cairo.common.cairo_builtins import HashBuiltin
from starkware.cairo.common.math import assert_le_felt, assert_nn_le
from starkware.cairo.common.poseidon import poseidon_hash

struct TelemetryWitness {
    latency_1: felt,
    latency_2: felt,
    latency_3: felt,
    latency_4: felt,
    latency_5: felt,
    correct_1: felt,
    correct_2: felt,
    correct_3: felt,
    correct_4: felt,
    correct_5: felt,
}

func verify_skill_mastery{pedersen_ptr: HashBuiltin*, range_check_ptr}(
    witness: TelemetryWitness,
    required_threshold: felt,     // Standardized normalized scale [0.0, 1.0] (e.g. 85 = 0.85 * 100)
    learner_pubkey: felt,
    tee_attestation_hash: felt    // Mandatory Public Input: PoseidonHash(PCR0, WIF_Token_Hash)
) -> (demonstrated_score: felt, bound_tee_hash: felt) {
    alloc_locals;

    // 1. Hardened Felt Boolean Range Constraints (Prevents Unconstrained Felt Forgery Exploit)
    assert witness.correct_1 * (1 - witness.correct_1) = 0;
    assert witness.correct_2 * (1 - witness.correct_2) = 0;
    assert witness.correct_3 * (1 - witness.correct_3) = 0;
    assert witness.correct_4 * (1 - witness.correct_4) = 0;
    assert witness.correct_5 * (1 - witness.correct_5) = 0;

    // 2. Verify Minimum Response Latency Floor (>= 2000ms per item to prevent automated bots)
    assert_nn_le(2000, witness.latency_1);
    assert_nn_le(2000, witness.latency_2);
    assert_nn_le(2000, witness.latency_3);
    assert_nn_le(2000, witness.latency_4);
    assert_nn_le(2000, witness.latency_5);

    // 3. Accumulate Normalized Score Points (Each item = 0.20 normalized scale)
    let score_1 = witness.correct_1 * 20;
    let score_2 = witness.correct_2 * 20;
    let score_3 = witness.correct_3 * 20;
    let score_4 = witness.correct_4 * 20;
    let score_5 = witness.correct_5 * 20;

    let total_score_scaled = score_1 + score_2 + score_3 + score_4 + score_5; // 0..100 integer scale

    // 4. Assert Mastery Threshold Criteria (Standardized to normalized score scale)
    assert_le_felt(required_threshold, total_score_scaled);

    // 5. Assert Non-Zero TEE Attestation Hash Binding
    assert_nn_le(1, tee_attestation_hash);

    return (demonstrated_score=total_score_scaled, bound_tee_hash=tee_attestation_hash);
}
```

---

### 3.2 Poincaré Hyperbolic Distance, Precision & Memory Decay Formulation

#### Poincaré Disk Distance ($d_{\mathbb{B}}$) & Float64 Boundary Precision:
Because native Neo4j HNSW vector indices only support Cosine and Euclidean metrics (yielding 0% recall for hyperbolic structures), Poincaré vector retrieval uses a custom Cypher APOC / Java UDF plugin with Euclidean projection mapping.

To prevent float32 floating-point precision loss and division-by-zero errors when vector norms approach the Poincaré disk boundary ($\|\mathbf{u}\| \to 1$), all vector operations enforce **Float64 precision** and explicit **norm clipping**:

$$\|\mathbf{u}\| \le 1 - 10^{-7}$$

$$d_{\mathbb{B}}(\mathbf{u}, \mathbf{v}) = \text{arcosh}\left( 1 + 2 \frac{\|\mathbf{u} - \mathbf{v}\|^2}{(1 - \|\mathbf{u}\|^2)(1 - \|\mathbf{v}\|^2)} \right)$$

#### Mathematical Retention Function & Fixed-Point Stability:
$$M(t) = M_0 \cdot \exp\left( -\left( \frac{\Delta t}{S \cdot D \cdot R} \right)^\alpha \right)$$

Where:
- $M_0$: Initial verified score normalized to $[0.0, 1.0]$.
- $\Delta t$: Elapsed time in days ($t - t_{\text{last\_verified}}$).
- $S$: Skill Stability Index with initial floor $S_{\min} = 1.0$ ($S_{k+1} = \max(1.0, S_k \cdot (1 + \gamma \cdot \ln(1 + N_{\text{passes}}) \cdot F_{\text{avg}}))$), preventing division-by-zero crashes.
- $D$: Skill Difficulty Factor ($D \in [0.5, 2.0]$).
- $R$: Recency Reinforcement Multiplier ($R = 1.0 + \sum w_{ij} M_j(t) \text{Sim}(v_i, v_j)$), evaluated using an explicit iterative fixed-point solver (converging in $\le 7$ iterations) to resolve cyclic graph dependency loops.
- $\alpha = 0.65$: Memory Volatility Constant.

---

## 4. Formal Data Schemas

### 4.1 Atomic Micro-Proof Payload Schema (`micro_proof_schema.json`)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "AtomicMicroProofPayload",
  "type": "object",
  "required": [
    "proof_id",
    "skill_node_id",
    "learner_public_key",
    "demonstrated_score",
    "score_threshold",
    "timestamp",
    "decay_parameters",
    "enclave_attestation",
    "tee_attestation_hash",
    "telemetry_merkle_root"
  ],
  "properties": {
    "proof_id": {
      "type": "string",
      "format": "uuid"
    },
    "skill_node_id": {
      "type": "string",
      "pattern": "^ont:skill:[a-z0-9-]+:v[0-9]+$"
    },
    "learner_public_key": {
      "type": "string",
      "pattern": "^0x[a-fA-F0-9]{64}$"
    },
    "demonstrated_score": {
      "type": "number",
      "minimum": 0.0,
      "maximum": 1.0,
      "description": "Standardized normalized score representation on 0.0 - 1.0 scale."
    },
    "score_threshold": {
      "type": "number",
      "minimum": 0.0,
      "maximum": 1.0,
      "description": "Standardized normalized minimum score threshold on 0.0 - 1.0 scale."
    },
    "timestamp": {
      "type": "string",
      "format": "date-time"
    },
    "decay_parameters": {
      "type": "object",
      "required": ["half_life_days", "decay_function"],
      "properties": {
        "half_life_days": { "type": "integer", "minimum": 1 },
        "decay_function": { "type": "string", "enum": ["EXPONENTIAL", "WEIBULL"] }
      }
    },
    "enclave_attestation": {
      "type": "object",
      "required": ["enclave_pcr_values", "signature", "zk_stark_proof"],
      "properties": {
        "enclave_pcr_values": {
          "type": "array",
          "items": { "type": "string" }
        },
        "signature": { "type": "string" },
        "zk_stark_proof": { 
          "type": "string",
          "description": "Base64 encoded zk-STARK proof (Cairo 1.0 / StarkWare) certifying score >= threshold and bound to tee_attestation_hash."
        }
      }
    },
    "tee_attestation_hash": {
      "type": "string",
      "pattern": "^0x[a-fA-F0-9]{64}$",
      "description": "Poseidon hash digest binding GCP Confidential Space PCR0 measurements and WIF OIDC token directly as public input into the Cairo zk-STARK circuit."
    },
    "telemetry_merkle_root": {
      "type": "string",
      "pattern": "^0x[a-fA-F0-9]{64}$"
    }
  }
}
```

---

### 4.2 Employer Query GraphQL API Schema (`employer_schema.graphql`)

```graphql
type Query {
  evaluateCandidateFit(
    learnerPublicKey: String!
    jobProfile: JobProfileInput!
  ): CandidateMatchResult!
}

input SkillRequirementInput {
  skillNodeId: String!
  weight: Float!
  minScore: Float! # Standardized normalized scale 0.0 - 1.0
  maxDecayDays: Int
}

input JobProfileInput {
  jobTitle: String!
  requiredSkills: [SkillRequirementInput!]!
  minCompositeScore: Float! # Standardized normalized scale 0.0 - 1.0
}

type SkillMatchBreakdown {
  skillNodeId: String!
  rawScore: Float # Standardized normalized scale 0.0 - 1.0
  effectiveScore: Float # Decayed score normalized scale 0.0 - 1.0
  weight: Float!
  passedThreshold: Boolean!
  proofId: String
}

type CandidateMatchResult {
  learnerPublicKey: String!
  compositeMatchScore: Float! # Standardized normalized scale 0.0 - 1.0
  passedAllMandatory: Boolean!
  breakdown: [SkillMatchBreakdown!]!
  attestationVerification: Boolean!
  teeAttestationBound: Boolean!
}
```

---
*End of TRD.md*
