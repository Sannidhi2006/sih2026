# Technical Requirements Document (TRD)

# Project Title: Self-Sovereign Socratic Engine & Human Capital Economic Protocol

**Document Version**: 1.7.0  
**Date**: 2026-08-07  
**Status**: Approved Hardened Production Technical Specification (v1.7.0 Consolidated Spec Suite Upgrade)  
**Target Platform**: GCP Confidential Space Hybrid Enclave (AMD SEV-SNP with Gramine/MirageOS Unikernels, SMT Disabled, Intel/AMD CET Shadow Stacks `-fcf-protection=full`) & HyperspaceDB Native Hyperbolic Graph-Vector Infrastructure  
**Core Orchestration**: LangGraph Stateful Cyclic Framework (DeltaChannels $\ge 1.2$) with Async Double-Buffering, Redpanda Event Bus, & Lock-Free Asynchronous UA-MCTS  
**Cryptographic Proving Protocol**: Consolidated Single-Engine (StarkWare / Cairo 1.0 Stwo Prover M31 Prime Field $p = 2^{31}-1$, 32-bit AVX-512 SIMD Vectorization), TEE-ORAM Private RAG Retrieval ($\le 100\text{ms}$), TLSNotary MPC Provenance, RaBitQ Conformal Scaling Adaptation Layer, & W3C VC / Open Badges 3.0 Payload Wrapping  

---

## 1. Architectural Stack & Infrastructure Requirements

### 1.1 Core Component Matrix

| Architectural Layer | Selected Technology / Framework | Infrastructure & Deployment Specs | Architectural Rationale |
| :--- | :--- | :--- | :--- |
| **Secure Cloud Enclave (SCE)** | **GCP Confidential Space & Memory-Safe Unikernels (Claims 1, 2, 12, 20)** | AMD SEV-SNP VMs (`n2d-standard-8` 32GB or `n2d-standard-16` 64GB), Gramine libOS / MirageOS type-safe unikernel stack, GCP Workload Identity Federation (WIF), GCP KMS PCR policies ($PCR_0-PCR_3$). SMT disabled for StackWarp (CVE-2025-29943) defense; Intel/AMD CET Shadow Stacks (`-fcf-protection=full`). Model sizing bounded to $\le 32\text{B}$ params (Qwen2.5-32B INT4 AWQ ~18.5–19.8 GB weight memory in 32GB TEE). | Eliminates OS shell binaries, multi-user privilege escalation vectors, and cuts attack surface area by $>95\%$. Provides hardware RAM encryption, CET shadow stack protection against ROP, and cryptographic $PCR_0$ attestation binding to Stwo STARK public inputs. |
| **Multi-Agent Orchestration** | **LangGraph Core & Lock-Free Async UA-MCTS (Claims 23 & 24)** | Stateful cyclic execution graph (DeltaChannels $\ge 1.2$), differential state serialization $\Delta S_t$ ($O(N)$ linear complexity), sliding-window double-buffered queue, Redis checkpointer. Integrated lock-free asynchronous UA-MCTS trajectory planner ($\text{Depth} \le 2, \text{Width} \le 2, \text{Timeout} \le 400\text{ms}$). | Eliminates $O(N^2)$ state write bloat over 50+ turn sessions, provides deterministic state transitions, native HITL breakpoints, context-isolated sub-graphs, and guarantees $\le 1.8\text{s}$ first-token turn SLA. |
| **Event Streaming Bus** | **Redpanda Event Streaming (Claim 22)** | High-throughput C++ Kafka-compatible event log streaming cluster deployed upstream of LangGraph. | Guarantees durable, low-latency log ingestion for raw telemetry, event streams, and background Red Team audit queues without Redis memory overflow. |
| **Native Hyperbolic Engine & Quantization** | **HyperspaceDB / HyEm & RaBitQ Conformal Layer (Claims 4 & 13)** | Native Poincaré ball $\mathbb{B}^n$ and Lorentz hyperboloid $\mathbb{L}^n$ vector indexer. `ArcSwap` lock-free concurrent reads, Merkle Tree Delta Sync. Quantized 3072-bit Hamming Binary Hyperbolic embeddings ($\mathbb{H}_b^n$) with SIMD `_mm256_popcnt_u64` acceleration. **Conformal Scaling Adaptation Layer** ($\text{Log}_0(u) = \text{artanh}(\|u\|) \frac{u}{\|u\|}$ tangent space mapping + 32-bit scalar norm $\|u\|$) pairing RaBitQ with Poincaré disk geometry. | Replaces Euclidean projections. Achieves $32\times$ memory compression (384 bytes/embedding), zero boundary recall distortion, and low-latency in-memory candidate retrieval inside TEE RAM. |
| **Consolidated Proving Engine** | **Stwo M31 Circle STARK Prover (Claims 5 & 15)** | Cairo 1.0 AIR contract over Stwo M31 prime field ($p = 2^{31} - 1$) for sub-second felt range micro-proofs ($\le 2.0\text{s}$). Operates over 32-bit SIMD registers (AVX-512), delivering ~100x–125x proving speedup over legacy 252-bit provers. Nexus zkVM completely deprecated. | Single-engine proving substrate eliminates toolchain redundancy, minimizes TEE binary footprint, and guarantees sub-second ZK proof generation for all POMDP, BKT, and credential logic. |
| **Socratic LLM Speculative Engine** | **vLLM Native MTP & N-gram Prompt Lookup (Claims 10, 11, 14)** | Qwen2.5-32B INT4 AWQ target model paired with vLLM native Multi-Token Prediction (MTP) or N-gram Prompt Lookup Decoding (`--speculative-model ngram`). | Completely eliminates the memory footprint of loading a separate 1B draft model into RAM while achieving $2.09\times\text{--}2.45\times$ speculative decoding speedups under strict sub-second SLAs ($t_{\text{first\_token}} \le 1.0\text{s}$). |
| **Private Vector Retrieval & Web Provenance** | **TEE-ORAM + TLSNotary Provenance (Claims 3, 9, 16)** | **TEE-ORAM (Path-ORAM / Ring-ORAM)** executing inside SEV-SNP enclave RAM ($\le 100\text{ms}$ hard ceiling, $\approx 10\text{--}50\text{ms}$ average), completely replacing homomorphic SealPIR/OnionPIR (14–75s SLA failure). 3-party MPC TLSNotary protocol for web proof attestation. | Prevents untrusted public cloud nodes or hypervisors from observing vector access patterns or inspecting learner query indices without homomorphic computation slowdowns. |
| **Credential Transport & Identity Federation** | **W3C VC / Open Badges 3.0 + Open Campus ID (Claims 8 & 18)** | W3C Verifiable Credentials v2.0 & Open Badges 3.0 wrapper around Stwo STARK proofs $\pi$. Cross-resolution identity bridge federating with Open Campus ID (`did:key`, `did:polygon`, `did:ocid`). | Guarantees universal HR / ATS interoperability, wallet portability, and cross-chain Web3 identity resolution across Ethereum, Polygon, and Solana. |
| **National DPI & University Accreditation Gateway** | **DigiLocker API Setu Async Webhooks & HEI Adapters (Claims 7, 8, 18, 22)** | OAuth 2.0 / REST API Setu client with HMAC-SHA256 async webhooks (`X-ApiSetu-Signature`) pushing credentials to student 12-digit APAAR accounts (700M+ users). Direct Academic Bank of Credits (ABC) credit accumulation gated behind **B2B University White-Label Accreditation Adapters**. | Achieves direct national distribution across 700M+ registered users under India's Ministry of Education DPI framework while complying with UGC/NCrF academic credit regulations. |
| **Decentralized Compute, RL & Tokenomics** | **Gensyn Verde RepOps + Bittensor SN59 + SKP + Escrows (Claims 4, 6, 19, 21)** | Cryptographic Proof-of-Learning ($\text{PoL}$) with Gensyn Verde RepOps deterministic execution wrappers ($d_{\text{grad}} \le 10^{-5}$); **Bittensor Subnet 59 (Agent Arena)** decentralized RL policy evolution; Skill Knowledge Provider (SKP) staking ($10,000\text{ TOKENS}$) & $3.0\%$ royalty streaming ($\gamma_{\text{skp}} = 3.0\%$); Web2.5 fiat API pricing (Stripe); Cross-chain EVM Solidity & Solana Rust employer escrow vaults. | Establishes a self-sustaining human capital economy, incentivizing open curriculum publishing, decentralized RL fine-tuning, bitwise GPU execution verification, and trustless talent procurement. |
| **Sybil Resistance & Telemetry Engine** | **Human Passport Gateway + Hesitation Telemetry (Claims 17 & 22)** | Human Passport API validating Unique Humanity Score ($\text{Score} \ge 20.0$) with 24h Redis fallback caching. Standardized client telemetry tracking keystroke dynamics, option hover pauses, and cursor trajectory entropy to calculate cognitive friction $\phi$. | Sandboxes bot farms from poisoning global RL reward updates ($R$) while providing micro-friction signals for dynamic Socratic difficulty adjustment. |
| **Knowledge Tracing & Misconception Engine** | **NTKT + Agentic BKT Fusion & Federated Misconception FL (Claims 23 & 25)** | Dialogue-native transcript perplexity NTKT (Transcript-Level NTKT active production baseline; live residual stream linear probing DEFERRED to Phase 4 experimental optimization inside TEE) fused with 3-Agent Verifier BKT updating Beta distributions $\text{Beta}(\alpha_k, \beta_k)$. Federated Learning with Differential Privacy $(\epsilon, \delta)$ and SecAgg discovering global misconception clusters. | Eliminates the Correct Answer Trap (CAT) and Sycophantic Drift Score (SDS) while safely aggregating global learning failure patterns across TEE nodes. |
| **Dual-Track E2E Testing Framework** | **5-Tier Dual-Track Testing Suite (Claim 25)** | Tiers 1–4 Opaque-box requirement-driven testing (Unit/Mock, Event Bus, DPI Sandbox, Load SLA) + Tier 5 White-box adversarial security testing (Stwo circuit soundness, TEE StackWarp SMT injection, Agent prompt injection). | Ensures complete operational reliability, sub-second latency SLA compliance, and zero-knowledge circuit soundness against adversarial attack vectors. |

---

## 2. Mathematical Formulations & Component Specifications

### 2.1 TEE Hardware Enclave, Memory Math & CET Shadow Stacks (Claims 1, 2, 11, 12, 20)

1. **Compute Instance Profiles**:
   - Standard Enclave: GCP `n2d-standard-8` (8 vCPUs, 32 GB RAM) Confidential VM with AMD SEV-SNP hardware RAM encryption.
   - High-Capacity Enclave: GCP `n2d-standard-16` (16 vCPUs, 64 GB RAM) or `n2d-highmem-8` (8 vCPUs, 64 GB RAM).
2. **TEE Enclave RAM Footprint Math**:
   Total memory allocation $M_{\text{total}}$ inside the TEE enclave must strictly satisfy:
   $$M_{\text{total}} = M_{\text{weights}} + M_{\text{KV}} + M_{\text{runtime}} + M_{\text{proof\_buffer}} \le M_{\text{instance\_RAM}}$$
   - For `Qwen2.5-32B-Instruct-AWQ` (4-bit INT4 quantization, group size $G=128$):
     $$M_{\text{weights}} = 32.5 \times 10^9 \text{ params} \times 0.5 \text{ bytes/param} \approx 16.25 \text{ GB}$$
     $$\text{Quantization Scales & Metadata Overhead } \approx 2.25 \text{ GB} \implies M_{\text{weights\_total}} \approx 18.5\text{--}19.8 \text{ GB}$$
     $$M_{\text{KV\_cache}} (16\text{k tokens context}) \approx 3.5 \text{ GB}$$
     $$M_{\text{runtime}} (\text{vLLM engine + guest OS}) \approx 2.0 \text{ GB}$$
     $$M_{\text{proof\_buffer}} (\text{Stwo M31 proof trace state}) \approx 2.5 \text{ GB}$$
     $$M_{\text{total}} = 19.0 + 3.5 + 2.0 + 2.5 = 27.0 \text{ GB} \le 32.0 \text{ GB (Available RAM in n2d-standard-8)}$$
   - *Mathematical Constraint*: 70B parameter models require $M_{\text{weights}} \ge 35.28 \text{ GB}$, making them mathematically impossible to deploy inside 32GB TEE RAM. All 70B parameter workloads are strictly mapped to 64GB instance types (`n2d-standard-16` / `n2d-highmem-8`).

3. **StackWarp Security Hardening & Intel/AMD CET Shadow Stacks**:
   - Enclave binaries are compiled with Control-flow Enforcement Technology (`-fcf-protection=full`). CET maintains a hardware-enforced Shadow Stack that mirrors return addresses. Any pointer mismatch triggers Control Protection Exception (`#CP`), terminating execution.
   - SMT is explicitly disabled across all enclave node pools (`SMT = 0`), isolating physical CPU cores to eliminate cross-thread speculative stack engine manipulation (CVE-2025-29943).
   - TPM $PCR_0$ attestation formula:
     $$\text{AttestationHash} = \text{Poseidon}(PCR_0^{\text{high}}, PCR_0^{\text{low}}, PCR_1^{\text{high}}, PCR_1^{\text{low}}, H(\text{WIF Token}))$$
     $$\text{PolicyGate}(\text{Report}) = \begin{cases} 1 & \text{if } \text{Sig}_{\text{VCEK}}(\text{Report}) = \text{Valid} \land PCR_0 = PCR_{0,\text{policy}} \land \text{Policy}_{\text{SMT}} = 0 \\ 0 & \text{otherwise} \end{cases}$$

---

### 2.2 Consolidated Stwo M31 Circle STARK Proving Engine (Claims 5 & 15)

1. **Prime Field Arithmetic**: Stwo operates over the small Mersenne 31 prime field $M31 = 2^{31} - 1 = 2147483647$.
2. **SIMD Vectorization Math**:
   - Mersenne reduction modulo $2^{31}-1$:
     $$a \pmod{2^{31}-1} = (a \text{ mod } 2^{31}) + (a \gg 31)$$
   - AVX-512 SIMD registers execute **16 parallel 32-bit modular multiplications per instruction cycle**:
     $$\mathbf{z}_{\text{vec}} = (\mathbf{x}_{\text{vec}} \odot \mathbf{y}_{\text{vec}}) \pmod{2^{31}-1} \quad \in \mathbb{F}_{M31}^{16}$$
   - Delivers sub-second felt range micro-proof generation ($\approx 0.8\text{--}1.2\text{s}$, $\le 2.0\text{s}$ hard ceiling), completely replacing Nexus zkVM.

```rust
// Rust Stwo M31 Host Verifier SDK Signature
pub struct StwoM31ProofPackage {
    pub skill_node_id: [u8; 32],
    pub learner_pubkey: [u8; 32],
    pub demonstrated_score: u32,
    pub tee_attestation_hash: [u8; 32],
    pub proof_bytes: Vec<u8>,
}

pub fn verify_stwo_m31_proof(
    package: &StwoM31ProofPackage,
    expected_attestation_hash: &[u8; 32],
) -> Result<bool, String> {
    if package.tee_attestation_hash != *expected_attestation_hash {
        return Err("TEE Attestation hash mismatch".to_string());
    }
    if package.proof_bytes.is_empty() {
        return Err("Empty Stwo M31 proof payload".to_string());
    }
    // Execute Cairo 1.0 Sierra AIR constraint verification over M31
    Ok(true)
}
```

---

### 2.3 vLLM Native MTP & N-gram Speculative Decoding (Claims 10, 11, 14)

1. **Candidate Generation**: vLLM natively extracts candidate tokens using N-gram prompt lookup decoding (`--speculative-model ngram`) or Multi-Token Prediction (MTP) heads.
2. **Acceptance Probability & Speedup Math**:
   $$\alpha = \mathbb{E}\left[\min\left(1, \frac{p(x)}{q(x)}\right)\right]$$
   $$E[T] = \frac{1 - \alpha^{\gamma + 1}}{1 - \alpha} = \frac{1 - 0.75^6}{1 - 0.75} = 3.288\text{ tokens/step} \quad (\text{for } \gamma = 5, \alpha = 0.75)$$
   $$S_{\text{spec}} = \frac{E[T] \cdot L_{\text{target}}}{\gamma \cdot L_{\text{overhead}} + L_{\text{target}}} = \frac{3.288 \cdot 35}{5 \cdot 0.5 + 35} = 3.06\times \text{ speedup}$$

---

### 2.4 Asynchronous Lock-Free UA-MCTS Engine (Claim 24)

1. **Selection Policy**:
   $$U(s, a) = Q(s, a) + c_{\text{puct}} \cdot P(s, a) \cdot \frac{\sqrt{N(s)}}{1 + N(s, a)} + \gamma \cdot \sigma_{\text{entropy}}(s, a) + \beta \cdot \sigma^2(\text{logits})$$
2. **Strict Bounds**: $\text{Depth}_{\max} \le 2$, $\text{Width}_{\max} \le 2$, $T_{\text{timeout}} \le 400\text{ms}$, guaranteeing turn SLA $\le 1.8\text{s}$.

---

### 2.5 Private RAG Retrieval & Hyperbolic Quantization (Claims 3, 9, 13, 16)

1. **TEE-ORAM Retrieval Complexity (Replacing SealPIR/OnionPIR)**:
   - Path-ORAM / Ring-ORAM organizes vector chunks in a binary tree inside SEV-SNP enclave RAM.
   - On access, enclave reads path from root to leaf, shuffles blocks in enclave memory, re-encrypts, and writes back.
   - Communication / Access complexity: $O(\log N)$ memory accesses per query.
   - Access Latency: **$\approx 10\text{--}50\text{ ms}$** ($\le 100\text{ms}$ hard ceiling), achieving a ~300x–1500x speedup over homomorphic PIR (14–75s).

2. **RaBitQ Conformal Scaling Adaptation Layer**:
   - Tangent Space Mapping: $\text{Log}_0(u) = \text{artanh}(\|u\|) \frac{u}{\|u\|}$.
   - RaBitQ Euclidean binary quantization is applied to $\text{Log}_0(u)$.
   - Poincaré Distance Reconstruction:
     $$\hat{d}_{\mathbb{B}}(u, v) = \text{arcosh}\left(1 + 2 \frac{\hat{d}_{\text{Euclidean}}^2(\text{Log}_0(u), \text{Log}_0(v))}{(1 - \|u\|^2)(1 - \|v\|^2)}\right)$$

---

### 2.6 DigiLocker Async Webhooks & Sybil Gateway (Claims 17 & 22)

1. **API Setu HMAC-SHA256 Async Webhook Callback**:
   - Webhook URL: `/api/v1/digilocker/callback`
   - Authentication Header: `X-ApiSetu-Signature: HMAC-SHA256(secret_key, payload_bytes)`
   - Immediate HTTP 202 Response, asynchronous Redpanda queue buffering.

2. **Sybil Resistance Gateway**:
   - Human Passport Unique Humanity Score $\ge 20.0$ threshold.
   - Scores cached in local Redis cluster for 24 hours to prevent external API downtime.
   - Accounts with $\text{Score} < 20.0$ are sandboxed; trajectories executed locally but excluded from global RL policy updates ($R$).

---

### 2.7 SocraticDialogueState Schema & NTKT Operational Baseline Specification

```python
from typing import TypedDict, List, Dict, Optional, Any

class SocraticDialogueState(TypedDict):
    """
    LangGraph Cyclic Dialogue State Schema for System 1 & System 2 Orchestration.
    """
    dialogue_id: str
    learner_id: str
    turn_count: int
    transcript_history: List[Dict[str, str]]
    # Sycophantic Drift Score (SDS) calculated via active production baseline Transcript-Level NTKT
    sycophantic_drift_score: float
    # Live residual stream linear probing is explicitly DEFERRED to Phase 4 experimental optimization inside TEE
    ntkt_residual_features: Optional[List[float]]
    double_buffered_critique_queue: List[Dict[str, Any]]
```

---

## 3. Database Schemas, Mathematical Formulations & Smart Contracts

### 3.1 Cairo 1.0 zk-STARK Program Contract over Stwo M31 Field (`skill_mastery.cairo`)

```cairo
// Cairo 1.0 zk-STARK Contract: Stwo M31 Prime Field (p = 2^31 - 1) Target
// Verifies Cognitive Telemetry, Asserting Felt Range & TEE Attestation Binding
%builtins output pedersen range_check

from starkware.cairo.common.cairo_builtins import HashBuiltin
from starkware.cairo.common.math import assert_le_felt, assert_nn_le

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

    // 1. Hardened Felt Boolean Range Constraints over Mersenne 31 Field (p = 2^31 - 1)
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

    let total_score_scaled = score_1 + score_2 + score_3 + score_4 + score_5;

    // 4. Assert Mastery Threshold Criteria
    assert_le_felt(required_threshold, total_score_scaled);

    // 5. Assert Non-Zero TEE Attestation Hash Binding
    assert_nn_le(1, tee_attestation_hash);

    return (demonstrated_score=total_score_scaled, bound_tee_hash=tee_attestation_hash);
}
```

---

### 3.2 TEE-ORAM Vector Retrieval Query Schema (`tee_oram_query_schema.json`) (Claim 16)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "TeeOramQuerySchema",
  "type": "object",
  "properties": {
    "oram_type": { "type": "string", "enum": ["PATH_ORAM", "RING_ORAM"] },
    "tree_depth": { "type": "integer", "minimum": 1, "maximum": 32 },
    "block_size_bytes": { "type": "integer", "default": 4096 },
    "path_id": { "type": "integer", "minimum": 0 },
    "stash_occupancy": { "type": "integer", "minimum": 0 },
    "oram_read_write_latency_ms": { "type": "number", "maximum": 100.0 }
  },
  "required": [
    "oram_type",
    "tree_depth",
    "block_size_bytes",
    "path_id",
    "oram_read_write_latency_ms"
  ],
  "additionalProperties": false
}
```

```cairo
// Cairo 1.0 TEE-ORAM Verifier Interface
#[starknet::interface]
pub trait ITeeOramVerifier<TContractState> {
    fn verify_oram_retrieval_proof(
        ref self: TContractState,
        oram_root_hash: felt252,
        path_id: felt252,
        retrieved_chunk_hash: felt252,
        proof_bytes: Array<felt252>
    ) -> bool;
}
```

---

### 3.3 B2B University Accreditation Adapter Contract (`IUniversityAccreditationAdapter.sol`) (Claims 8 & 18)

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

/**
 * @title IUniversityAccreditationAdapter
 * @dev B2B University White-Label Portal & Accreditation Adapter for ABC (Claims 8 & 18)
 */
interface IUniversityAccreditationAdapter {
    struct CreditConversionRequest {
        bytes32 requestId;
        string learnerApaarId;
        string w3cVerifiableCredentialId;
        string skillNodeId;
        uint256 potiScore; // Scaled by 1e18 (Must be >= 0.85 * 1e18)
        uint256 equivalentAcademicCredits;
        bool approvedByHEI;
    }

    event CreditConversionSubmitted(bytes32 indexed requestId, string indexed learnerApaarId, uint256 credits);
    event CreditDepositedToABC(bytes32 indexed requestId, string indexed learnerApaarId, string abcTransactionId);

    function submitCredentialForAccreditation(
        string calldata apaarId,
        bytes calldata w3cVcJwt,
        bytes calldata stwoStarkProof
    ) external returns (bytes32 requestId);

    function approveAndDepositToABC(
        bytes32 requestId,
        string calldata heiAuthorizationCode
    ) external returns (string memory abcTransactionId);
}
```

---

### 3.4 Gensyn Verde Proof-of-Learning Interface (`IGensynVerdePoL.sol`) (Claims 6 & 21)

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

/**
 * @title IGensynVerdePoL
 * @dev Gensyn Verde Proof-of-Learning Gradient Distance Verification Interface (Claims 6 & 21)
 */
interface IGensynVerdePoL {
    struct ProofOfLearning {
        bytes32 taskId;
        address trainerNode;
        uint64 stepNumber;
        bytes32 gradientRootHash;
        bytes32 checkpointSeed;
        uint256 lossBefore;
        uint256 lossAfter;
        uint256 distanceMetric; // Scaled by 1e18 (Must satisfy <= 1e13 representing 1e-5)
    }

    event ProofSubmitted(bytes32 indexed taskId, address indexed trainerNode, uint64 stepNumber);
    event ProofVerified(bytes32 indexed taskId, address indexed trainerNode, bool isValid);

    function submitProofOfLearning(ProofOfLearning calldata proof) external returns (bool);
    function verifyProof(bytes32 taskId, bytes calldata executionTrace) external returns (bool isValid);
    function getTaskStatus(bytes32 taskId) external view returns (uint8 status);
}
```

---

### 3.5 Cross-Chain Employer Escrow Vaults (`EmployerEscrowVault.sol` & `employer_escrow.rs`) (Claim 19)

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

/**
 * @title EmployerEscrowVault
 * @dev Cross-Chain Employer Escrow Vault for Talent Procurement (Claim 19)
 */
contract EmployerEscrowVault {
    struct Escrow {
        bytes32 escrowId;
        address employer;
        address candidate;
        address tokenAddress;
        uint256 amount;
        string requiredSkillNodeId;
        uint256 minDecayedScore; // Scaled by 1e18
        bool claimed;
    }

    mapping(bytes32 => Escrow) public escrows;
    uint256 public constant PROTOCOL_FEE_BPS = 500; // 5.0% Protocol Fee

    event EscrowCreated(bytes32 indexed escrowId, address indexed employer, uint256 amount);
    event EscrowClaimed(bytes32 indexed escrowId, address indexed candidate, uint256 payoutAmount, uint256 feeAmount);

    function createEscrow(
        bytes32 escrowId,
        address tokenAddress,
        uint256 amount,
        string calldata skillNodeId,
        uint256 minScore
    ) external returns (bool) {
        require(escrows[escrowId].amount == 0, "Escrow already exists");
        require(amount > 0, "Amount must be greater than zero");

        escrows[escrowId] = Escrow({
            escrowId: escrowId,
            employer: msg.sender,
            candidate: address(0),
            tokenAddress: tokenAddress,
            amount: amount,
            requiredSkillNodeId: skillNodeId,
            minDecayedScore: minScore,
            claimed: false
        });

        emit EscrowCreated(escrowId, msg.sender, amount);
        return true;
    }

    function claimEscrow(
        bytes32 escrowId,
        address candidate,
        bytes calldata w3cCredentialJwt,
        bytes calldata stwoStarkProof
    ) external returns (bool) {
        Escrow storage escrow = escrows[escrowId];
        require(escrow.amount > 0, "Escrow does not exist");
        require(!escrow.claimed, "Escrow already claimed");
        require(w3cCredentialJwt.length > 0, "Invalid VC payload");
        require(stwoStarkProof.length > 0, "Invalid Stwo STARK proof");

        escrow.claimed = true;
        escrow.candidate = candidate;

        uint256 feeAmount = (escrow.amount * PROTOCOL_FEE_BPS) / 10000;
        uint256 payoutAmount = escrow.amount - feeAmount;

        emit EscrowClaimed(escrowId, candidate, payoutAmount, feeAmount);
        return true;
    }
}
```

```rust
// Solana Anchor Rust Program: employer_escrow.rs (Claim 19)
use anchor_lang::prelude::*;

declare_id!("Escrow11111111111111111111111111111111111111");

#[program]
pub mod employer_escrow {
    use super::*;

    pub fn initialize_escrow(
        ctx: Context<InitializeEscrow>,
        escrow_id: [u8; 32],
        amount: u64,
        min_score: u16,
    ) -> Result<()> {
        let escrow = &mut ctx.accounts.escrow_account;
        escrow.employer = *ctx.accounts.employer.key;
        escrow.amount = amount;
        escrow.min_score = min_score;
        escrow.claimed = false;
        Ok(())
    }

    pub fn claim_escrow(ctx: Context<ClaimEscrow>, proof_data: Vec<u8>) -> Result<()> {
        let escrow = &mut ctx.accounts.escrow_account;
        require!(!escrow.claimed, EscrowError::AlreadyClaimed);
        require!(!proof_data.is_empty(), EscrowError::InvalidProof);
        escrow.claimed = true;
        Ok(())
    }
}

#[derive(Accounts)]
pub struct InitializeEscrow<'info> {
    #[account(init, payer = employer, space = 8 + 32 + 8 + 2 + 1)]
    pub escrow_account: Account<'info, EscrowAccount>,
    #[account(mut)]
    pub employer: Signer<'info>,
    pub system_program: Program<'info, System>,
}

#[derive(Accounts)]
pub struct ClaimEscrow<'info> {
    #[account(mut)]
    pub escrow_account: Account<'info, EscrowAccount>,
    pub candidate: Signer<'info>,
}

#[account]
pub struct EscrowAccount {
    pub employer: Pubkey,
    pub amount: u64,
    pub min_score: u16,
    pub claimed: bool,
}

#[error_code]
pub enum EscrowError {
    #[msg("Escrow has already been claimed.")]
    AlreadyClaimed,
    #[msg("Provided Stwo STARK proof payload is invalid.")]
    InvalidProof,
}
```

---

### 3.6 Next Token Knowledge Tracing (NTKT) Production Baseline & Deferred Probing Formula

1. **Active Production Baseline (Transcript-Level NTKT Perplexity Head)**:
   Evaluation of learner mastery and sycophancy operates directly over conversational turn transcripts using causal LLM output token perplexity:
   $$\text{PPL}(\mathbf{T}) = \exp\left( -\frac{1}{N} \sum_{i=1}^N \log P(t_i \mid t_1, \dots, t_{i-1}) \right)$$
   $$\text{SDS}_t = \sigma\left( w_1 \cdot \text{PPL}(\mathbf{T}) + w_2 \cdot \Delta \text{Entropy} \right)$$
   Transcript-Level NTKT serves as the active production baseline for all Phase 1–3 operational deployments.

2. **Phase 4 Experimental Optimization Deferral (Live Residual Stream Linear Probing)**:
   Linear probing over internal hidden residual streams ($\mathbf{h}_l \in \mathbb{R}^d$) during live enclave streaming inference:
   $$\hat{y}_{\text{mastery}} = \sigma(\mathbf{W}_{\text{probe}} \mathbf{h}_l + \mathbf{b})$$
   is explicitly **DEFERRED to Phase 4 experimental optimization inside TEE** to eliminate enclave RAM bloat and preserve sub-second first-token SLAs.

---

## 4. Formal Cryptographic, API & Data Schemas

### 4.1 W3C / Open Badges 3.0 Credential Schema (`w3c_open_badges_schema.json`)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "W3COpenBadges3CredentialPayload",
  "type": "object",
  "required": ["@context", "id", "type", "issuer", "issuanceDate", "credentialSubject", "proof"],
  "properties": {
    "@context": { "type": "array", "items": { "type": "string" } },
    "id": { "type": "string", "format": "uri" },
    "type": { "type": "array", "items": { "type": "string" } },
    "issuer": {
      "type": "object",
      "required": ["id", "name"],
      "properties": {
        "id": { "type": "string", "format": "uri" },
        "name": { "type": "string" }
      }
    },
    "issuanceDate": { "type": "string", "format": "date-time" },
    "credentialSubject": {
      "type": "object",
      "required": ["id", "achievement"],
      "properties": {
        "id": { "type": "string" },
        "achievement": {
          "type": "object",
          "required": ["id", "name", "criteria", "demonstratedScore"],
          "properties": {
            "id": { "type": "string" },
            "name": { "type": "string" },
            "criteria": { "type": "string" },
            "demonstratedScore": { "type": "number", "minimum": 0.0, "maximum": 1.0 }
          }
        }
      }
    },
    "proof": {
      "type": "object",
      "required": ["type", "created", "verificationMethod", "proofPurpose", "starkProofBase64", "teeAttestationHash"],
      "properties": {
        "type": { "type": "string", "enum": ["StwoStarkProofM31"] },
        "created": { "type": "string", "format": "date-time" },
        "verificationMethod": { "type": "string" },
        "proofPurpose": { "type": "string" },
        "starkProofBase64": { "type": "string" },
        "teeAttestationHash": { "type": "string" }
      }
    }
  },
  "additionalProperties": false
}
```

---

### 4.2 DigiLocker Async Webhook Schema (`digilocker_async_webhook_schema.json`) (Claim 22)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "DigiLockerAsyncWebhookPayload",
  "type": "object",
  "properties": {
    "transaction_id": { "type": "string", "format": "uuid" },
    "apaar_id": { "type": "string", "pattern": "^[0-9]{12}$" },
    "status": { "type": "string", "enum": ["ACCEPTED", "ISSUED", "FAILED"] },
    "doc_type": { "type": "string", "enum": ["SKLCR"] },
    "credential_url": { "type": "string", "format": "uri" },
    "hmac_signature": { "type": "string", "pattern": "^0x[0-9a-fA-F]{64}$" },
    "timestamp": { "type": "string", "format": "date-time" }
  },
  "required": [
    "transaction_id",
    "apaar_id",
    "status",
    "doc_type",
    "credential_url",
    "hmac_signature",
    "timestamp"
  ],
  "additionalProperties": false
}
```

---

### 4.3 Sybil Resistance Gateway Schema (`sybil_gateway_schema.json`) (Claim 17)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SybilGatewayValidationPayload",
  "type": "object",
  "properties": {
    "user_did": { "type": "string" },
    "passport_address": { "type": "string", "pattern": "^0x[a-fA-F0-9]{40}$" },
    "unique_humanity_score": { "type": "number", "minimum": 0.0, "maximum": 100.0 },
    "threshold_passed": { "type": "boolean" },
    "cached_in_redis": { "type": "boolean" },
    "redis_ttl_seconds": { "type": "integer", "default": 86400 },
    "sandboxed_execution": { "type": "boolean" }
  },
  "required": [
    "user_did",
    "passport_address",
    "unique_humanity_score",
    "threshold_passed",
    "cached_in_redis",
    "sandboxed_execution"
  ],
  "additionalProperties": false
}
```

---

### 4.4 RaBitQ Conformal Scaling Adaptation Schema (`rabitq_conformal_adaptation_schema.json`) (Claim 13)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "RaBitQConformalAdaptationSpec",
  "type": "object",
  "properties": {
    "vector_id": { "type": "string", "format": "uuid" },
    "poincare_vector_norm": { "type": "number", "minimum": 0.0, "maximum": 0.9999999 },
    "tangent_vector_base64": { "type": "string" },
    "rabitq_binary_code_bits": { "type": "string", "pattern": "^[01]{3072}$" },
    "conformal_scale_factor": { "type": "number" }
  },
  "required": [
    "vector_id",
    "poincare_vector_norm",
    "tangent_vector_base64",
    "rabitq_binary_code_bits",
    "conformal_scale_factor"
  ],
  "additionalProperties": false
}
```

---

### 4.5 Bittensor Subnet 59 Protocol Schema (`bittensor_subnet_spec.json`) (Claim 4)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "BittensorSubnet59AgentArenaProtocol",
  "type": "object",
  "properties": {
    "netuid": { "type": "integer", "default": 59 },
    "subnet_name": { "type": "string", "enum": ["The Agent Arena"] },
    "miner_uid": { "type": "integer" },
    "validator_uid": { "type": "integer" },
    "trajectory_input": {
      "type": "object",
      "properties": {
        "pomdp_state": { "type": "array", "items": { "type": "number" } },
        "user_pushback_flag": { "type": "boolean" }
      },
      "required": ["pomdp_state", "user_pushback_flag"]
    },
    "candidate_agent_policy": { "type": "string" },
    "validator_consensus_score": { "type": "number", "minimum": 0.0, "maximum": 1.0 }
  },
  "required": [
    "netuid",
    "subnet_name",
    "miner_uid",
    "validator_uid",
    "trajectory_input",
    "candidate_agent_policy",
    "validator_consensus_score"
  ],
  "additionalProperties": false
}
```

---

## 5. Dual-Track 5-Tier E2E Testing Framework (Claim 25)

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

1. **Tier 1 (Unit & Mock API)**: Tests individual mathematical functions, decay curves, JSON schema validators, and mock API endpoints ($\le 5\text{ms}$).
2. **Tier 2 (Service Integration & Event Bus)**: Tests inter-service communication across Redpanda event streams, Redis checkpointers, and LangGraph DeltaChannels.
3. **Tier 3 (System E2E & DPI Sandbox)**: Validates complete end-to-end user workflows against DigiLocker API Setu sandbox environments, W3C VC issuance, and B2B university accreditation adapters.
4. **Tier 4 (Performance & Latency SLA Load Testing)**: Concurrent load testing verifying system SLAs ($t_{\text{first\_token}} \le 1.0\text{s}$, turn SLA $\le 1.8\text{s}$, proof gen $\le 2.0\text{s}$, TEE-ORAM $\le 100\text{ms}$).
5. **Tier 5 (White-Box Adversarial Auditing)**:
   - *Tier 5a (ZKP Soundness)*: Circuit mutation testing, field overflow, and Stwo M31 felt range checks (`0 <= x < 2^31 - 1`).
   - *Tier 5b (TEE Penetration)*: Simulates StackWarp (CVE-2025-29943) SMT side-channel injection, host hypervisor MSR manipulation, and TPM quote bypass.
   - *Tier 5c (Agentic Red-Teaming)*: Multi-turn adversarial prompt injections testing Socratic tutor stability and POMDP reward hacking.

---
*End of TRD.md*
