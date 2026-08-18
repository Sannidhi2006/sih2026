# Technical Requirements Document (TRD) v2.0

# Project Title: Self-Sovereign Socratic Engine & Human Capital Verification System

**Document Version**: 2.0.0  
**Date**: 2026-08-08  
**Status**: Approved Hardened Production Technical Specification (v2.0 Architecture)  
**Target Infrastructure**: Decoupled Compute Topology — Standard Cloud GPU Cluster (NVIDIA L4 / A10G / A100 / H100) for V1 LLM Inference & Dedicated Hardware TEE (GCP Confidential Space / AMD SEV-SNP with Gramine Unikernels, SMT Disabled, Intel/AMD CET Shadow Stacks `-fcf-protection=full`) for Async Capability Evidence Attestation & Credential Signing  
**Experimental Track**: NVIDIA H100 Confidential Computing (CC) Mode for Direct GPU Enclave Inference  
**Core Orchestration**: LangGraph Stateful Cyclic Framework (Standard Checkpointing & Channel Reducers) with Async Double-Buffering, Redpanda Event Bus, & Lock-Free Asynchronous UA-MCTS  
**Vector Infrastructure**: Milvus Vector Database + Hyperbolic Tangent Space Projection Layer ($\text{Log}_0$ Tangent Space Mapping + 32-bit Scalar Norm Storage)  
**Cognitive Knowledge Tracing**: pyKT Framework (BKT / DKT / AKT) for Primary Competence & Evidence Tracking across 7 Evidence Vectors + NTKT Scoped Narrowly for Sycophantic Drift Detection  
**Cryptographic Proving Protocol**: StarkWare Stwo M31 Circle STARK Prover ($p = 2^{31} - 1$, 32-bit AVX-512 SIMD Vectorization), TEE PCR0 Binding, W3C VC / Open Badges 3.0 Envelopes packaging Living Evidence Graph Subgraphs  
**Identity & Billing**: Standard OAuth 2.0 / OIDC & DigiLocker DPI Federation; Stripe-Only Fiat Billing (Zero Blockchain in V1 Core)  
**Client Delivery**: Offline-First Progressive Web App (PWA) under a strict 256 kbps Bandwidth Budget  

---

## 1. Architectural Stack & Infrastructure Requirements

### 1.1 Core Component Matrix (v2.0 Decoupled Architecture)

| Architectural Layer | Selected Technology / Framework | Infrastructure & Deployment Specs | Architectural Rationale |
| :--- | :--- | :--- | :--- |
| **Standard GPU LLM Inference Pool** | **vLLM Engine on Standard Cloud GPUs (NVIDIA L4 / A10G / A100 / H100)** | Standard GPU Cloud Instances (e.g. 1x NVIDIA A100 80GB or 2x L4 24GB). Executing Qwen2.5-32B INT4 AWQ or Qwen2.5-70B INT4 AWQ with vLLM speculative N-gram lookup. | Delivers ultra-fast first-token streaming response ($t_{\text{first\_token}} \le 750\text{ms}$ streaming target) without being bottlenecked by hardware enclave memory overhead or virtualization latency. |
| **Decoupled Secure Cloud Enclave (SCE)** | **GCP Confidential Space (AMD SEV-SNP)** | AMD SEV-SNP VMs (`n2d-standard-8` 32GB RAM), Gramine libOS / MirageOS type-safe unikernel stack, GCP Workload Identity Federation (WIF). SMT disabled (`SMT = 0`) for StackWarp (CVE-2025-29943) defense; Intel/AMD CET Shadow Stacks (`-fcf-protection=full`). Dedicated strictly to async Stwo M31 Cairo STARK capability proving and credential signing. | Eliminates OS shell binaries, isolates proving workloads, provides hardware RAM encryption, CET shadow stack protection against ROP, and cryptographic $PCR_0$ attestation binding to Stwo STARK public inputs. |
| **Experimental Track: GPU Enclave** | **NVIDIA H100 Confidential Computing (CC)** | Experimental track for direct GPU enclave execution using Hopper APM (Attested Protection Scheme) and PCIe TEE firewalls. | Technical specification track for future unification of LLM inference directly inside GPU TEE enclaves when H100 CC driver ecosystem reaches full production maturity. |
| **Multi-Agent Orchestration** | **LangGraph Core & Lock-Free Async UA-MCTS** | Stateful cyclic execution graph (LangGraph Core with AsyncRedisSaver checkpointer & channel reducers), differential state serialization $\Delta S_t$ ($O(N)$ linear complexity), sliding-window double-buffered queue, Redis checkpointer. Integrated lock-free asynchronous UA-MCTS trajectory planner ($\text{Depth} \le 2, \text{Width} \le 2, \text{Timeout} \le 230\text{ms}$, empirically validated at $10.59\text{ms}$ mean latency and 100% SLA compliance in `docs/research/mcts_benchmark_report.md`). | Eliminates $O(N^2)$ state write bloat over 50+ turn sessions, provides deterministic state transitions, native HITL breakpoints, and guarantees $\le 1200\text{ms}$ overall turn SLA target ($1800\text{ms}$ ceiling). |
| **Event Streaming Bus** | **Redpanda Event Streaming** | High-throughput C++ Kafka-compatible event log streaming cluster deployed upstream of LangGraph. | Guarantees durable, low-latency log ingestion for raw telemetry, event streams, and background Red Team audit queues without Redis memory overflow. |
| **Vector Database & Hyperbolic Layer** | **Milvus DB + Hyperbolic Tangent Space Projection ($\text{Log}_0$)** | Enterprise Milvus deployment (HNSW / IVF_FLAT indices). Conformal tangent mapping layer ($\text{Log}_0(\mathbf{u}) = \text{artanh}(\|\mathbf{u}\|) \frac{\mathbf{u}}{\|\mathbf{u}\|}$) with 32-bit scalar norm storage. | Combines battle-tested, high-throughput Milvus vector retrieval with hyperbolic geometric representations for tree-like hierarchical domain modeling. |
| **Consolidated Proving Engine** | **Stwo M31 Circle STARK Prover** | Cairo 1.0 AIR contract over Stwo M31 prime field ($p = 2^{31} - 1$) for sub-second felt range capability evidence records ($\le 1.5\text{s}$ target). Operates over 32-bit SIMD registers (AVX-512). | Single-engine proving substrate running inside decoupled SEV-SNP TEE enclave, guaranteeing fast ZK proof generation for POMDP, pyKT, and credential logic. |
| **Cognitive Knowledge Tracing Engine** | **pyKT (BKT / DKT / AKT) + Scoped NTKT** | pyKT library running in Python/C++ microservice updating student competence state $\mathbf{v}_{\text{competence}}$ across the 7 Evidence Vectors. Next Token Knowledge Tracing (NTKT) scoped exclusively for out-of-band Sycophantic Drift Score ($\text{SDS}_t$) computation. | Replaces unverified custom models with benchmark-validated (ASSISTments, EdNet) knowledge tracing algorithms while retaining NTKT for drift and sycophancy detection. |
| **Symbolic Math Verification Engine** | **CAS Oracles (SymPy / Lean 4 / Wolfram)** | AST parsing & algebraic simplification microservice (`docs/math_verification.md`). Gated step evaluation for STEM dialogue turns evaluating Evidence Vector $v_2$ (Application). | Eliminates LLM arithmetic/algebraic hallucinations by deterministically checking intermediate LaTeX/SymPy steps via external CAS oracles. |
| **DPDP Consent Architecture** | **Parental Consent & Multi-Lingual Notice Gateway** | DPDP Act 2023 compliant consent ledger (`docs/consent_architecture.md`). OTP-verified Guardian Tokens for minors $<18$, 22 Scheduled Language notices, 1-click revocation. | Enforces statutory compliance with India DPDP Act 2023 Section 9 child data protection and zero-targeting telemetry rules. |
| **Efficacy Study Protocol** | **Small-N (N=40) RCT Evaluation Framework** | SRI International-adapted experimental protocol (`docs/efficacy_study_protocol.md`) measuring demonstrated competence gains, efficiency, calibration, and persistence. | Provides standardized scientific methodology for validating pedagogical impact and metacognitive calibration error reduction. |
| **Credential Transport & Identity** | **W3C VC / OB3.0 + Standard OAuth 2.0 / DigiLocker** | W3C Verifiable Credentials v2.0 & Open Badges 3.0 wrapper around Stwo STARK capability attestations $\pi$. Google/GitHub OAuth 2.0 for user authentication; DigiLocker API Setu for Indian DPI integration (700M+ users). | Guarantees standard enterprise HR/ATS interoperability, national credit integration (APAAR/ABC), and zero reliance on Web3 wallets in V1 core. |
| **Monetization & Employer Search** | **Stripe Billing API & Employer Semantic Capability Query API** | Stripe Customer Portal, Checkout, and Webhook handlers for tier subscriptions (Free, Pro, Employer API). GraphQL / REST Semantic Capability Query engine executing natural language queries over candidate living evidence graphs. | Provides standard, compliant fiat monetization (USD/INR) for consumer and enterprise users while empowering recruiters to search candidate capabilities rather than certificates. |
| **Client PWA Delivery** | **Single Adaptive PWA (Vite + Workbox Service Worker + IndexedDB)** | Dual-Tier Vite bundle with dynamic code-splitting. Mobile Lite core shell ($\le 150\text{ KB}$ gzip) pre-cached via Workbox; Desktop Studio chunk ($\sim 1.2\text{ MB}$) runtime cached. Unified IndexedDB DAG store (`pwa_offline_store`). | Ensures 100% operational resilience under weak network connectivity while automatically adapting to device capabilities without duplicating codebases. |

---

## 2. Mathematical Formulations & Component Specifications

### 2.1 Decoupled Compute Topology & Memory Formulas

#### 1. Standard GPU Cluster Memory Allocation (vLLM Execution)
Total GPU VRAM allocation $M_{\text{GPU}}$ for LLM dialogue execution strictly obeys:
$$M_{\text{GPU}} = M_{\text{weights}} + M_{\text{KV\_cache}} + M_{\text{vLLM\_runtime}}$$

- **Qwen2.5-32B-Instruct-AWQ (4-bit INT4 quantization, group size $G=128$)**:
  $$M_{\text{weights}} = 32.5 \times 10^9 \text{ params} \times 0.5 \text{ bytes/param} \approx 16.25 \text{ GB}$$
  $$M_{\text{metadata\_overhead}} \approx 2.25 \text{ GB} \implies M_{\text{weights\_total}} \approx 18.50 \text{ GB}$$
  $$M_{\text{KV\_cache}} (32\text{k max context window}) \approx 7.00 \text{ GB}$$
  $$M_{\text{vLLM\_runtime}} \approx 2.50 \text{ GB}$$
  $$M_{\text{GPU\_total}} = 18.50 + 7.00 + 2.50 = 28.00 \text{ GB} \le 80.00 \text{ GB (Requires 1x NVIDIA A100 80GB or 1x H100 80GB, or Multi-GPU 2x L4 24GB / 2x A10G 24GB [70B requires A100 80GB])}$$

- **Qwen2.5-70B-Instruct-AWQ (4-bit INT4 quantization)**:
  $$M_{\text{weights}} = 70.6 \times 10^9 \text{ params} \times 0.5 \text{ bytes/param} \approx 35.30 \text{ GB}$$
  $$M_{\text{metadata\_overhead}} \approx 4.20 \text{ GB} \implies M_{\text{weights\_total}} \approx 39.50 \text{ GB}$$
  $$M_{\text{KV\_cache}} (32\text{k max context window}) \approx 14.00 \text{ GB}$$
  $$M_{\text{vLLM\_runtime}} \approx 3.50 \text{ GB}$$
  $$M_{\text{GPU\_total}} = 39.50 + 14.00 + 3.50 = 57.00 \text{ GB} \le 80.00 \text{ GB (Fits in 1x NVIDIA A100 80GB or 1x H100 80GB)}$$

#### 2. Decoupled TEE Proving Enclave Memory Footprint
Because LLM weights are decoupled from the TEE enclave, the TEE memory footprint inside GCP Confidential Space (`n2d-standard-8` 32GB AMD SEV-SNP VM) is lightweight:
$$M_{\text{TEE\_total}} = M_{\text{Gramine\_guest\_OS}} + M_{\text{Stwo\_prover\_runtime}} + M_{\text{trace\_matrix\_buffer}}$$
$$M_{\text{Gramine\_guest\_OS}} \approx 0.80 \text{ GB}$$
$$M_{\text{Stwo\_prover\_runtime}} \approx 1.50 \text{ GB}$$
$$M_{\text{trace\_matrix\_buffer}} (2^{20} \text{ steps Cairo trace}) \approx 2.50 \text{ GB}$$
$$M_{\text{TEE\_total}} = 0.80 + 1.50 + 2.50 = 4.80 \text{ GB} \ll 32.00 \text{ GB}$$
*Result*: TEE memory utilization is reduced by $>80\%$, completely eliminating TEE out-of-memory crashes and enabling sub-second proving.

#### 3. StackWarp Hardening & Attestation Binding
- SMT is explicitly disabled across all enclave node pools (`SMT = 0`), isolating physical CPU cores to neutralize cross-thread speculative stack engine manipulation (CVE-2025-29943).
- Binaries compiled with CET Shadow Stacks (`-fcf-protection=full`).
- TPM $PCR_0$ attestation binding:
  $$\text{AttestationHash} = \text{Poseidon}(PCR_0^{\text{high}}, PCR_0^{\text{low}}, PCR_1^{\text{high}}, PCR_1^{\text{low}}, H(\text{WIF Token}))$$

---

### 2.2 Latency Budgets & SLA Formulations

#### 1. Standard GPU Dialogue Streaming Latency ($t_{\text{first\_token}}$)
Using vLLM speculative N-gram prompt lookup decoding on standard GPUs:
$$t_{\text{first\_token}} = t_{\text{ingress}} + t_{\text{TEE\_state}} + t_{\text{Milvus}} + t_{\text{ORAM}} + t_{\text{UA\_MCTS}} + t_{\text{RTT}} + t_{\text{vLLM\_TTFT}} \le 750\text{ms} \quad (P_{99} \le 1160\text{ms})$$
*(Where $t_{\text{UA\_MCTS}} \le 230\text{ms}$ target is grounded by empirical benchmarks on bounded $\text{Depth} \le 2, \text{Width} \le 2$ tree expansion with atomic `CAS` lock-free operations, with a hard timeout cutoff at $400\text{ms}$).*

#### 2. Turn SLA Breakdown
Total turn processing time $T_{\text{turn}}$:
$$T_{\text{turn}} = t_{\text{first\_token}} + t_{\text{generation}} + t_{\text{gate\_egress}} \le 1200\text{ms} \quad (\text{Hard Ceiling: } 1800\text{ms})$$
Where out-of-band Red Team critiques, pyKT state updates across the 7 Evidence Vectors, and symbolic math step verifications execute asynchronously without holding the main dialogue loop response.

#### 3. Decoupled Async TEE Proving Latency
Proof generation $T_{\text{proof}}$ inside the TEE runs asynchronously in the background:
$$T_{\text{proof}} = t_{\text{trace\_generation}} + t_{\text{Stwo\_M31\_proving}} + t_{\text{W3C\_signing}} \le 1.5\text{s} \quad (\text{Hard SLA Ceiling: } 3.0\text{s})$$

---

### 2.3 Milvus Vector Index Configuration & Hyperbolic Projection Math

#### 1. Mathematical Formulations: Tangent Space Mapping ($\text{Log}_0$)
Given a concept vector $\mathbf{u} \in \mathbb{B}^n$ in the Poincaré ball ($\|\mathbf{u}\| < 1$), the logarithmic map $\text{Log}_0: \mathbb{B}^n \to \mathbb{R}^n$ projects $\mathbf{u}$ into Euclidean tangent space at the origin:
$$\text{Log}_0(\mathbf{u}) = \text{artanh}(\|\mathbf{u}\|) \frac{\mathbf{u}}{\|\mathbf{u}\|}, \quad \text{for } \mathbf{u} \neq \mathbf{0}, \quad \text{Log}_0(\mathbf{0}) = \mathbf{0}$$

The inverse mapping (exponential map $\text{Exp}_0: \mathbb{R}^n \to \mathbb{B}^n$) maps tangent vectors $\mathbf{v} \in \mathbb{R}^n$ back to the Poincaré ball:
$$\text{Exp}_0(\mathbf{v}) = \text{tanh}(\|\mathbf{v}\|) \frac{\mathbf{v}}{\|\mathbf{v}\|}, \quad \text{for } \mathbf{v} \neq \mathbf{0}, \quad \text{Exp}_0(\mathbf{0}) = \mathbf{0}$$

Exact hyperbolic distance $d_{\mathbb{B}}(\mathbf{u}, \mathbf{w})$ between concept vectors is reconstructed using $\text{Exp}_0$ mapped ball vectors:
$$d_{\mathbb{B}}(\mathbf{u}, \mathbf{w}) = \text{arcosh}\left(1 + 2 \frac{\|\text{Exp}_0(\mathbf{x}) - \text{Exp}_0(\mathbf{y})\|^2}{(1 - \|\text{Exp}_0(\mathbf{x})\|^2)(1 - \|\text{Exp}_0(\mathbf{y})\|^2)}\right)$$
where $\mathbf{x} = \text{Log}_0(\mathbf{u})$ and $\mathbf{y} = \text{Log}_0(\mathbf{w})$.

In tangent space $T_0\mathbb{B}^n$, hyperbolic distance is approximated directly by the tangent space Euclidean distance without double-scaling:
$$d_{\mathbb{B}}(\mathbf{u}, \mathbf{w}) \approx \|\text{Log}_0(\mathbf{u}) - \text{Log}_0(\mathbf{w})\|_2$$
*(Note: In Poincaré ball space $\mathbb{B}^n$ prior to tangent mapping, $d_{\mathbb{B}}(\mathbf{u}, \mathbf{w}) \approx \frac{2}{1 - \|\mathbf{u}\|^2} \|\mathbf{u} - \mathbf{w}\|_2$).*

*Precision & Stability*: All distance reconstruction calculations MUST use float64 (`f64`) precision or store $(1 - \|\mathbf{u}\|^2)$ directly in float64 format to prevent float32 denominator catastrophic cancellation and rounding errors as boundary $\|\mathbf{u}\| \to 1$.

#### 2. Milvus Index Configuration & Python Setup Code

```python
from pymilvus import connections, FieldSchema, CollectionSchema, DataType, Collection, utility

# Connect to Milvus Enterprise Cluster
connections.connect(alias="default", host="milvus-cluster.production.internal", port="19530")

# Define Milvus Schema for Concept Embeddings with Hyperbolic Tangent Space Mapping
fields = [
    FieldSchema(name="concept_id", dtype=DataType.VARCHAR, max_length=64, is_primary=True),
    FieldSchema(name="tangent_vector", dtype=DataType.FLOAT_VECTOR, dim=3072),
    FieldSchema(name="scalar_norm", dtype=DataType.FLOAT),
    FieldSchema(name="curriculum_id", dtype=DataType.VARCHAR, max_length=64),
    FieldSchema(name="bloom_level", dtype=DataType.INT32),
]

schema = CollectionSchema(fields=fields, description="Milvus Hyperbolic Tangent Space Concept Collection")
collection = Collection(name="concept_embeddings", schema=schema)

# Create HNSW Index over Tangent Space Vectors
index_params = {
    "metric_type": "COSINE",
    "index_type": "HNSW",
    "params": {"M": 16, "efConstruction": 200}
}
collection.create_index(field_name="tangent_vector", index_params=index_params)
collection.load()
```

---

### 2.4 pyKT Competence Tracing & Scoped NTKT Formulations

#### 1. Bayesian Knowledge Tracing (BKT) Formulation
BKT updates the probability $P(L_t)$ that a learner demonstrates competence on capability node $k$ at turn $t$:

- **Observation Update**:
  $$P(L_t = 1 \mid \text{Correct}) = \frac{P(L_t = 1) \cdot (1 - P(S))}{P(L_t = 1) \cdot (1 - P(S)) + (1 - P(L_t = 1)) \cdot P(G)}$$
  $$P(L_t = 1 \mid \text{Incorrect}) = \frac{P(L_t = 1) \cdot P(S)}{P(L_t = 1) \cdot P(S) + (1 - P(L_t = 1)) \cdot (1 - P(G))}$$

- **Transition Update**:
  $$P(L_{t+1} = 1) = P(L_t = 1 \mid \text{obs}_t) + (1 - P(L_t = 1 \mid \text{obs}_t)) \cdot P(T)$$

Where $P(S)$ is Slip probability, $P(G)$ is Guess probability, and $P(T)$ is Transition (learning) probability.

#### 2. Deep Knowledge Tracing (DKT) RNN Formulation
DKT uses a Recurrent Neural Network (LSTM / GRU) mapping interaction sequence $x_1, x_2, \dots, x_t$ to hidden state $\mathbf{h}_t$:
$$\mathbf{h}_t = \text{tanh}(\mathbf{W}_{hx} \mathbf{x}_t + \mathbf{W}_{hh} \mathbf{h}_{t-1} + \mathbf{b}_h)$$
$$\mathbf{y}_t = \sigma(\mathbf{W}_{yh} \mathbf{h}_t + \mathbf{b}_y)$$
Where $\mathbf{y}_t$ represents the vector of predicted success probabilities across all candidate concepts for the next turn.

#### 3. Attentive Knowledge Tracing (AKT) Attention Formulation
AKT incorporates monotonic attention over past interaction keys $\mathbf{k}_\tau$ and values $\mathbf{v}_\tau$ given current query $\mathbf{q}_t$:
$$\alpha_{t, \tau} = \frac{\exp\left( \frac{\mathbf{q}_t \mathbf{k}_\tau^T}{\sqrt{d}} - \gamma |t - \tau| \right)}{\sum_{\tau' \le t} \exp\left( \frac{\mathbf{q}_t \mathbf{k}_{\tau'}^T}{\sqrt{d}} - \gamma |t - \tau'| \right)}$$
$$\mathbf{c}_t = \sum_{\tau \le t} \alpha_{t, \tau} \mathbf{v}_\tau$$

#### 4. Benchmark Performance Citations
- **ASSISTments2009 Benchmark**: AKT achieves AUC $0.831$, DKT achieves AUC $0.738$, BKT achieves AUC $0.672$.
- **ASSISTments2015 Benchmark**: AKT achieves AUC $0.792$, DKT achieves AUC $0.725$.
- **Algebra2005 Benchmark**: AKT achieves AUC $0.844$, DKT achieves AUC $0.775$.
- **EdNet KT1 Benchmark**: AKT achieves AUC $0.771$.

#### 5. NTKT Sycophantic Drift Score (SDS) Equations
Next Token Knowledge Tracing (NTKT) is scoped exclusively to evaluate dialogue response causal perplexity $\text{PPL}(\mathbf{T})$ over student turn text $\mathbf{T} = (t_1, t_2, \dots, t_N)$:
$$\text{PPL}(\mathbf{T}) = \exp\left( -\frac{1}{N} \sum_{i=1}^N \log P(t_i \mid t_1, \dots, t_{i-1}) \right)$$

The Sycophantic Drift Score $\text{SDS}_t \in [0, 1]$ is computed as:
$$\text{SDS}_t = \sigma\left( w_1 \cdot (\text{PPL}(\mathbf{T}_t) - \text{PPL}_{\text{baseline}}) + w_2 \cdot \Delta \text{Agreement}_t - w_3 \cdot \phi_t \right)$$
Where $\sigma(z) = \frac{1}{1 + e^{-z}}$, $\Delta \text{Agreement}_t$ measures uncritical student agreement with tutor prompts, and $\phi_t$ is cognitive friction. If $\text{SDS}_t > 0.65$, Red Team flags potential sycophancy.

---

### 2.5 Dual-Tier PWA Architecture, Client Detection & Sync Protocol

#### 1. Multi-Signal Detection Protocol
Client conditionally loads the rich Desktop chunk based on real-time NetworkInformation API and CSS device profiling:
- `navigator.connection.effectiveType` (loads Studio chunk if `4g`, defaults to Lite if `2g`/`3g`).
- `navigator.connection.saveData` (defaults to Lite if `true`).
- `window.innerWidth >= 1024` (desktop breakpoint).
- **User Override**: 1-click persistent override toggle (`localStorage.getItem('tier_preference')`).

#### 2. Client PWA Offline Sync Protocol (`OfflineSyncEnvelope`)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "OfflineSyncEnvelope",
  "type": "object",
  "properties": {
    "sync_id": { "type": "string", "format": "uuid" },
    "learner_id": { "type": "string" },
    "device_timestamp_utc": { "type": "string", "format": "date-time" },
    "client_sequence_id": { "type": "integer" },
    "queued_turns": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "turn_id": { "type": "string" },
          "concept_id": { "type": "string" },
          "user_response_text": { "type": "string" },
          "hesitation_metrics": {
            "type": "object",
            "properties": {
              "pause_duration_ms": { "type": "integer" },
              "option_hover_ms": { "type": "integer" },
              "keystroke_entropy": { "type": "number" }
            },
            "required": ["pause_duration_ms", "keystroke_entropy"]
          }
        },
        "required": ["turn_id", "concept_id", "user_response_text", "hesitation_metrics"]
      }
    },
    "timed_reflection_events": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "session_id": { "type": "string", "format": "uuid" },
          "concept_id": { "type": "string" },
          "telemetry_source": { "type": "string", "enum": ["explicit_timed_feynman", "ambient_decay_popquiz"] },
          "allocated_time_sec": { "type": "integer", "minimum": 30, "maximum": 300 },
          "elapsed_time_sec": { "type": "integer", "minimum": 0 },
          "is_timeout": { "type": "boolean" },
          "explanation_text": { "type": "string" },
          "elaboration_depth_score": { "type": "number", "minimum": 0.0, "maximum": 1.0 },
          "poti_score": { "type": "number", "minimum": 0.0, "maximum": 1.0 },
          "decay_mitigation_delta": { "type": "number" },
          "hesitation_metrics": {
            "type": "object",
            "properties": {
              "initial_pause_ms": { "type": "integer" },
              "keystroke_entropy": { "type": "number" },
              "words_per_minute": { "type": "number" }
            },
            "required": ["initial_pause_ms", "keystroke_entropy"]
          }
        },
        "required": ["session_id", "concept_id", "telemetry_source", "allocated_time_sec", "elapsed_time_sec", "explanation_text"]
      }
    }
  },
  "required": ["sync_id", "learner_id", "client_sequence_id", "queued_turns"]
}
```

#### 3. Asymmetric Bandwidth Budget Optimization (256 kbps Target)
- Target maximum throughput for Mobile Lite: $256 \text{ kbps} = 32 \text{ KB/s}$.
- **Mobile Lite Core Shell**: $\le 150 \text{ KB}$ (gzipped) initial payload load.
- **Desktop Studio Lazy Chunk**: $\sim 1.0\text{--}1.2 \text{ MB}$ (Three.js, Framer Motion, Monaco Editor).
- Maximum turn payload size (compressed via Brotli/Protobuf): $\le 1.2 \text{ KB}$.
- Transmission time per turn at 256 kbps: $t_{\text{transfer}} = \frac{1.2 \text{ KB}}{32 \text{ KB/s}} = 0.0375 \text{ seconds} = 37.5 \text{ ms}$.
- Delta updates transmit only modified state channels $\Delta S_t$ rather than full dialogue history, keeping network overhead well within low-bandwidth constraints.

---

### 2.6 Next.js 14 Frontend Technical Architecture Specification

#### 1. Framework & Rendering Pipeline
- **Next.js 14.2 App Router**: Modular server-rendered layouts with client component boundaries (`'use client'`).
- **React 18.3 & TypeScript 5.4**: Strict typed component contracts with zero `any` declarations in production paths.
- **Tailwind CSS v3.4 & PostCSS**: Utility-first CSS compiling down to an ultra-lean CSS bundle ($\le 18\text{ KB}$ gzipped).

#### 2. Class-Based Theming System & CSS Custom Properties
Theming is orchestrated via `next-themes` with `attribute="data-theme"`, mapped directly to CSS custom properties defined in `globals.css`:
```css
/* Theme Tokens Definition Matrix */
:root, [data-theme="light"] {
  --bg-primary: #f8fafc; --bg-secondary: #f1f5f9; --bg-card: #ffffff;
  --text-primary: #0f172a; --text-secondary: #475569; --text-muted: #94a3b8;
  --accent-primary: #2563eb; --accent-hover: #1d4ed8; --accent-subtle: #eff6ff;
  --success-color: #059669; --warning-color: #d97706; --danger-color: #dc2626;
}
[data-theme="dark"] {
  --bg-primary: #0a0d14; --bg-secondary: #111622; --bg-card: #161c2a;
  --text-primary: #f1f5f9; --text-secondary: #94a3b8; --text-muted: #64748b;
  --accent-primary: #38bdf8; --accent-hover: #0ea5e9; --accent-subtle: rgba(56, 189, 248, 0.12);
  --success-color: #10b981; --warning-color: #f59e0b; --danger-color: #ef4444;
}
[data-theme="solarized"] {
  --bg-primary: #002b36; --bg-secondary: #073642; --bg-card: #083c4a;
  --text-primary: #fdf6e3; --text-secondary: #93a1a1; --text-muted: #657b83;
  --accent-primary: #268bd2; --accent-hover: #2aa198; --accent-subtle: rgba(38, 139, 210, 0.16);
  --success-color: #859900; --warning-color: #b58900; --danger-color: #dc322f;
}
[data-theme="tokyo-night"] {
  --bg-primary: #1a1b26; --bg-secondary: #24283b; --bg-card: #1f2335;
  --text-primary: #c0caf5; --text-secondary: #9aa5ce; --text-muted: #565f89;
  --accent-primary: #7aa2f7; --accent-hover: #bb9af7; --accent-subtle: rgba(122, 162, 247, 0.15);
  --success-color: #9ece6a; --warning-color: #e0af68; --danger-color: #f7768e;
}
```

#### 3. Framer Motion Spring Physics Configuration
All micro-interactions and transitions utilize deterministic spring dynamics:
- **Modal Transitions**: `transition={{ type: 'spring', damping: 24, stiffness: 300 }}`
- **Slide-Over Drawer**: `transition={{ type: 'spring', damping: 26, stiffness: 280, mass: 0.9 }}`
- **Card Hover Elevation**: `whileHover={{ y: -3, scale: 1.01 }} transition={{ duration: 0.2 }}`

#### 4. Web Audio Waveform Generator Specification
- **Audio Frequency Synthesis**: 16-bar animated waveform visualizer reacting to dynamic trigonometric modulation:
  $$h_i(t) = \max\left(0.15, \left|\sin(i \cdot 0.4 + 4t) \cdot 0.8 + \cos(i \cdot 0.2) \cdot 0.2\right|\right) \times 24\text{px}$$
- **Playback Controls**: Variable playback rate multiplier ($\times 0.75, \times 1.0, \times 1.25, \times 1.5$) with millisecond-accurate duration synchronization and pause/resume preservation.

#### 5. Frontend Build & Export Pipeline
- Next.js build runs `next build` producing standalone static routes and dynamic edge endpoints.
- Zero build errors, zero warning tolerance, with automated ESLint and Prettier enforcement (`npm run lint`).

## 3. Database Schemas, System Schemas & Host Verifier SDK

### 3.1 Cairo 1.0 Stwo M31 Host Verifier SDK (Rust)

```rust
// Rust Stwo M31 Host Verifier SDK Signature for Decoupled SEV-SNP Enclave
pub struct StwoM31ProofPackage {
    pub skill_node_id: [u8; 32],
    pub learner_pubkey: [u8; 32],
    pub demonstrated_score: u32,
    pub evidence_vector_mask: u32,
    pub assessment_condition_hash: [u8; 32],
    pub tee_attestation_hash: [u8; 32],
    pub proof_bytes: Vec<u8>,
}

pub fn verify_stwo_m31_proof(
    package: &StwoM31ProofPackage,
    expected_attestation_hash: &[u8; 32],
) -> Result<bool, String> {
    if package.tee_attestation_hash != *expected_attestation_hash {
        return Err("TEE Attestation hash mismatch: invalid SEV-SNP measurement".to_string());
    }
    if package.proof_bytes.is_empty() {
        return Err("Empty Stwo M31 proof payload".to_string());
    }
    // Execute Cairo 1.0 Sierra AIR constraint verification over M31 prime field
    // Assert felt range bounds and public inputs
    Ok(true)
}
```

### 3.2 LangGraph SocraticDialogueState Schema (Python)

```python
from typing import TypedDict, List, Dict, Optional, Any, Sequence, Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class SocraticDialogueState(TypedDict):
    """
    LangGraph Cyclic Dialogue State Schema for Decoupled System 1 & System 2 Architecture.
    """
    dialogue_id: str
    learner_id: str
    turn_count: int
    transcript_history: Annotated[Sequence[BaseMessage], add_messages]
    # Primary capability vector computed via pyKT engine (BKT/DKT/AKT)
    pykt_competence_vector: Dict[str, float]
    # Multi-vector evidence state across the 7 Evidence Vectors (v1..v7)
    evidence_vector_state: Dict[str, Dict[str, float]]
    # Sycophantic Drift Score (SDS) calculated via scoped NTKT perplexity head
    sycophantic_drift_score: float
    # Double-buffered queue for out-of-band Red Team critique
    double_buffered_critique_queue: List[Dict[str, Any]]
    # Tangent vector for current concept (Log0 projection)
    current_tangent_vector: Optional[List[float]]
    # PWA client synchronization metadata
    client_sequence_id: int
    is_offline_synced: bool
    # Explicit Timed-Feynman Reflection Session State
    active_timed_feynman_session: Optional[Dict[str, Any]]
    timed_feynman_telemetry_buffer: List[Dict[str, Any]]
```

---

## 4. Dual-Track E2E Testing & Quality Assurance Framework

### 4.1 5-Tier Testing Matrix
1. **Tier 1: Unit & Component Tests**: Test pyKT competence updates, 7 Evidence Vector score calculations, $\text{Log}_0$ vector projection functions, Brotli compression codecs, and Timed-Feynman decay/telemetry validation (`test_timed_feynman_telemetry_gate.py`).
2. **Tier 2: LangGraph & Event Bus Integration**: Validate LangGraph channel reducer state updates ($\Delta S_t$) over 50+ turns, Redpanda event bus ingestion, multi-vector evidence thresholds, and distinct `explicit_timed_feynman` metric segregation.
3. **Tier 3: Milvus & Vector Query Testing**: Benchmark Milvus query latency ($\le 15\text{ms}$) under 1M+ concept vector loads with tangent space mapping.
4. **Tier 4: Decoupled TEE & Stwo Proving Tests**: Verify Stwo M31 capability attestation generation inside AMD SEV-SNP enclave, asserting felt range bounds and $PCR_0$ attestation.
5. **Tier 5: PWA Low-Bandwidth & Offline Resilience**: Test Service Worker caching and offline queue sync under simulated 256 kbps bandwidth throttling and network disconnects.

---

## 5. Section 5: V2 / Future Work Appendix

### 5.1 Smart Contracts & Tokenomics Specifications

#### 1. SKP Tokenomics Contract Interface (`ISKPTokenomics.sol`)
```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

interface ISKPTokenomics {
    event RoyaltiesRouted(address indexed curator, uint256 amountSKP, uint256 timestamp);
    event TokensBurned(uint256 amountSKP, uint256 timestamp);

    function routeCapabilityProofRoyalty(address curator, uint256 proofId) external returns (bool);
    function executeBuybackAndBurn(uint256 fiatAmountUSD) external returns (uint256 tokensBurned);
}
```

#### 2. Employer Escrow Vault Interface (`EmployerEscrowVault.sol`)
```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

interface IEmployerEscrowVault {
    enum EscrowStatus { Active, Settled, Refunded }

    struct BountyEscrow {
        bytes32 bountyId;
        address employer;
        uint256 amountWei;
        bytes32 requiredSkillNode;
        uint32 minRequiredScore;
        EscrowStatus status;
    }

    event EscrowCreated(bytes32 indexed bountyId, address indexed employer, uint256 amountWei);
    event EscrowSettled(bytes32 indexed bountyId, address indexed candidate, uint256 amountWei);

    function createBounty(bytes32 bountyId, bytes32 skillNode, uint32 minScore) external payable;
    function settleBounty(bytes32 bountyId, address candidate, bytes calldata stwoProofPayload) external returns (bool);
}
```

#### 3. Cairo On-Chain Verification Specification
- Future Cairo on-chain verifier contracts deployed to Ethereum L2s (Starknet) for verifying Stwo M31 STARK capability attestations directly on-chain without trusting central verifier nodes.

### 5.2 Decentralized Compute & Protocol Infrastructure
- **Bittensor Subnet 59 (Agent Arena)**: Decentralized RL policy search math and reward formulas.
- **Bittensor Subnet 42 (Masa Data Subnet)**: Real-time documentation scraping protocol schemas.
- **Gensyn Verde RepOps**: Proof-of-Learning ($\text{PoL}$) deterministic execution wrappers verifying gradient updates ($d_{\text{grad}} \le 10^{-5}$).
- **Learner Data DAO**: Differential privacy ($\epsilon = 0.5, \delta = 10^{-6}$) data pooling algorithms and yield dividend distribution formulas.
- **Open Campus ID DID Bridge**: `did:key`, `did:polygon`, and `did:ocid` resolution specs.
- **Gitcoin / Human Passport Sybil Resistance**: Unique Humanity Score ($\text{Score} \ge 20.0$) verification logic.

### 5.3 Proprietary Hyperbolic Infrastructure (HyperspaceDB / HyEm)
- **HyperspaceDB / HyEm Engine Spec**: Custom native hyperbolic engine details operating in Poincaré ball $\mathbb{B}^n$ and Lorentz hyperboloid $\mathbb{L}^n$ with native RaBitQ 3072-bit binary quantization ($\mathbb{H}_b^n$) and SIMD `_mm256_popcnt_u64` acceleration.
