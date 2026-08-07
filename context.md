# Active Project Context State

# Project Title: Self-Sovereign Socratic Engine & Human Capital Economic Protocol

**Document Version**: 1.7.0  
**Status**: Active Project Context State — Post-25-Item Baseline  
**Current Active Phase**: Phase 1 Initiation & Implementation Setup (v1.7.0 Baseline Upgrade)  
**Last Updated**: 2026-08-07T18:45:00Z  

---

## 1. Executive Summary & Active State

The project documentation and technical specification baseline have been fully upgraded and empirically hardened following the completion of the 25-Claim Independent Validation Report (`validation_report.md` v1.7.0) and Comprehensive Review Analysis (`review_analysis.md` v1.7.0). All core specification files (`PRD.md` v1.7.0, `Roadmap.md` v1.7.0, `State.md` v1.7.0, and `context.md` v1.7.0) reflect the hardened v1.7.0 baseline decisions.

The platform establishes an uncheatable, self-sovereign human capital economic protocol by decoupling private cognitive evaluation from public credential verification. Private evaluation occurs inside hardware-encrypted TEE memory-safe unikernels (AMD SEV-SNP with Gramine/MirageOS, SMT disabled for StackWarp CVE-2025-29943 defense, Intel/AMD CET Shadow Stacks, and Hybrid Enclave Model offloading), utilizing hardware-assisted **TEE-ORAM** (Path-ORAM / Ring-ORAM sub-100ms retrieval), ZKML STARK context proofs, and Fully Homomorphic Encryption (FHE) linear activation probing. Public credential verification and economic distribution are handled via a **Unified Single-Prover Engine (StarkWare Stwo M31 Circle STARKs over Mersenne 31 prime field $p = 2^{31} - 1$)**, wrapped in globally interoperable W3C Verifiable Credentials v2.0 and Open Badges 3.0 envelopes. These credentials federate across Open Campus DIDs (`did:key`, `did:polygon`) and India's National Digital Public Infrastructure (**DigiLocker API Setu Gateway for 700M+ registered users** via HMAC-SHA256 async webhooks and **B2B University Accreditation Adapters for UGC Academic Bank of Credits**).

System performance and pedagogical rigor are maintained through Qwen2.5-32B INT4 model sizing in 32GB TEEs (`n2d-standard-8`) or 64GB TEE instances (`n2d-standard-16`) with native vLLM Multi-Token Prediction (MTP) and N-gram prompt lookup decoding ($\le 1.0\text{s}$ first-token SLA), lock-free asynchronous UA-MCTS trajectory planning ($\text{Depth} \le 2, \text{Width} \le 2, T \le 400\text{ms}$), fused NTKT + Agentic BKT 3-agent verifiers, lobotomized Turing Novice fallacy constraints ($\text{PoTI} \ge 0.85$), PDF-to-Curriculum DAG parsing with Poincaré-to-Euclidean Conformal RaBitQ embeddings, standardized W3C hesitation telemetry, **Bittensor Subnet 59 (Agent Arena)** for competitive RL evolution, **Bittensor Subnet 42 (Masa Data Subnet)** for real-time web scraping, **Gensyn Verde RepOps Proof-of-Learning ($\text{PoL}$)** ($d_{\text{grad}} \le 10^{-5}$), **Web2.5 Fiat SaaS Monetization** (Stripe USD/INR pricing with automated $3.0\%$ SKP token buyback/burn), **Learner Data DAO** dividends, **Cross-Chain Employer Escrows** (`EmployerEscrowVault.sol`), an ambient browser decay UX extension, and a **Dual-Track 5-Tier Testing Framework**.

```
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│                        MANDATORY HARDENED ARCHITECTURE BOUNDARIES                        │
├──────────────────────────┬───────────────────────────────────────────────────────────────┤
│ Enclave TEE & Security   │ GCP SEV-SNP Memory-Safe Unikernels (SMT Off, CET, PCR0 Quote) │
│ Zero-Knowledge Proving   │ Unified Single Prover: StarkWare Stwo M31 Circle STARKs (M31) │
│ Hyperbolic Indexing      │ HyperspaceDB / HyEm + Conformal RaBitQ (Log0 Tangent + Norm)  │
│ System 1 Tutor Engine    │ Qwen2.5-32B INT4 + vLLM MTP / N-gram Decoding (<= 1.0s TTFT)  │
│ Dialogue Privacy & RAG   │ Hardware TEE-ORAM (Path/Ring-ORAM in SEV-SNP, <= 100ms)       │
│ Data Provenance          │ TLSNotary 3-Party MPC TLS Session Provenance                  │
│ Distributed Compute / RL │ Bittensor Subnet 59 (Agent Arena) + Subnet 42 + Gensyn RepOps  │
│ Credential & Identity    │ W3C VC v2.0 / OB3.0 + Open Campus ID (did:key / did:polygon)  │
│ DPI Distribution         │ DigiLocker API Setu Async Webhooks (700M+ Users) + HEI Adapters│
│ Economic Escrow & DAO    │ Web2.5 Fiat Stripe APIs + 3.0% SKP Buyback/Burn + Escrow Vaults│
│ Multi-Agent Engine       │ LangGraph DeltaChannels (>= 1.2, O(N) diff checkpointer)      │
│ Trajectory Planner       │ Lock-Free Async UA-MCTS (Depth<=2, Width<=2, Timeout<=400ms)   │
│ Knowledge Tracing        │ Transcript-Level NTKT (Active Baseline; Residual Probing DEFERRED)│
│ Testing Strategy         │ Dual-Track 5-Tier Testing Framework (Tiers 1-4 Opaque, Tier 5) │
└──────────────────────────┴───────────────────────────────────────────────────────────────┘
```

---

## 2. Core Architectural Decisions Log (v1.7.0 Baseline)

### Decision 1: StackWarp-Hardened GCP SEV-SNP Memory-Safe Unikernel Enclaves
- **Description**: Execution sandbox running on GCP `n2d-standard-8` (32 GB) or `n2d-standard-16` (64 GB) Confidential VMs with AMD SEV-SNP memory encryption under a Memory-Safe Unikernel model (Gramine / MirageOS).
- **StackWarp Security Hardening**: Neutralizes CVE-2025-29943 by enforcing mandatory SMT disablement, Intel/AMD CET Shadow Stacks (`-fcf-protection=full`), and TPM $PCR_0$ attestation quote verification via GCP Workload Identity Federation (WIF).
- **Hybrid Enclave Model**: Offloads non-sensitive compute (public Epistemic RAG vector reranking, deflection DAG generation) to public VM pools to offset the 50% CPU capacity penalty of SMT disablement.

### Decision 2: Unified Stwo M31 Circle STARK Proving Substrate
- **Description**: Consolidates 100% of zero-knowledge proving onto **StarkWare Stwo M31 Circle STARKs** over Mersenne prime field $p = 2^{31} - 1$, completely deprecating legacy Nexus zkVM v3.0 to eliminate dual-prover toolchain complexity.
- **Performance**: Leverages AVX-512 SIMD 32-bit vector registers to achieve sub-second Cairo 1.0 micro-proof generation ($\le 2.0\text{s}$ ceiling, $\approx 0.8\text{--}1.2\text{s}$ target) with felt boolean range assertions ($\text{assert witness.correct\_i} \cdot (1 - \text{witness.correct\_i}) == 0$).

### Decision 3: Hardware TEE-ORAM Private RAG Retrieval
- **Description**: Replaces legacy homomorphic PIR (SealPIR / OnionPIR, which took 14–75s per query violating interactive turn SLAs) with **TEE-ORAM** (Path-ORAM / Ring-ORAM inside AMD SEV-SNP Confidential Space enclaves).
- **SLA Compliance**: Achieves sub-100ms (~10–50ms) access-pattern hidden retrieval directly inside hardware enclave memory, a 300x–1500x speedup over homomorphic PIR.

### Decision 4: Qwen2.5-32B INT4 & vLLM Native MTP / N-gram Decoding
- **Description**: System 1 Socratic Tutor powered by **Qwen2.5-32B INT4** (~19 GB weight footprint inside 32GB TEE instances, preserving ~12–13 GB headroom for KV cache and proof state) or 70B models in 64GB TEE instances (`n2d-standard-16` / `n2d-highmem-8`).
- **Draft Model Elimination**: Leverages vLLM native Multi-Token Prediction (MTP) or N-gram prompt lookup decoding (`--speculative-model ngram`), achieving $2.09\times$ speedups without loading a 1B draft model into RAM.

### Decision 5: HyperspaceDB & Conformal RaBitQ Embeddings
- **Description**: Knowledge indexed in native **HyperspaceDB / HyEm** over Poincaré disk $\mathbb{B}^n$ with norm clipping $\|\mathbf{u}\| \le 1 - 10^{-7}$.
- **Conformal Adaptation Layer**: Applies tangent space logarithmic mapping $\text{Log}_0(u)$ prior to RaBitQ quantization and stores 32-bit scalar norms $\|u\|$ alongside binary strings to preserve boundary hierarchy distances in $32\times$ compressed Hamming space ($\mathbb{H}_b^n$).

### Decision 6: LangGraph DeltaChannels State Management
- **Description**: Multi-turn dialogue persistence powered by **LangGraph Core ($\ge 1.2$)** with `DeltaChannels` and Redis checkpointers.
- **Scaling Optimization**: Serializes state diffs $\Delta S_t$, converting state checkpointer write bloat from quadratic $O(N^2)$ to flat linear $O(N)$ over 50+ turns, preserving the $\le 1.8\text{s}$ turn SLA.

### Decision 7: Lock-Free Asynchronous UA-MCTS Trajectory Planner
- **Description**: System 2 Director trajectory planning driven by multi-threaded, lock-free UA-MCTS using atomic Compare-And-Swap (`CAS`) operations on Rust `UAMCTSNode` pointers.
- **Selection Formula & Bounds**: Integrates PUCT with token entropy and logit variance weighting ($U = Q + c_{\text{puct}} P \frac{\sqrt{N}}{1+N} + \beta H + \gamma \sigma^2$) under strict execution bounds ($\text{Depth} \le 2, \text{Width} \le 2, T_{\text{timeout}} \le 400\text{ms}$).

### Decision 8: DigiLocker 700M+ Async Webhooks & B2B University ABC Adapters
- **Description**: Transmits W3C VC / OB3.0 credentials directly to 12-digit student APAAR accounts across **700M+ registered DigiLocker users** via API Setu **HMAC-SHA256 authenticated async webhook callbacks** (`/api/v1/digilocker/callback`).
- **UGC Regulatory Compliance**: Gated direct Academic Bank of Credits (ABC) formal credit conversion behind chartered university empanelment adapters hosted on B2B University White-Label Portals.

### Decision 9: Web2.5 Monetization & Protocol Value Capture
- **Description**: Enterprise candidate verification queries billed in fiat (USD/INR) via Stripe billing APIs.
- **Value Capture**: Automated backend liquidity engine routes $3.0\%$ of fiat API revenue to purchase and burn SKP tokens ($\gamma_{\text{skp}} = 3.0\%$) and settlement of talent bounties via cross-chain escrow contracts (`EmployerEscrowVault.sol`).

### Decision 10: NTKT Residual Stream Probing Deferral & Subnet 59/42 Routing
- **NTKT Deferral**: Live NTKT residual stream linear probing inside TEE enclaves is explicitly DEFERRED to Phase 4 experimental optimization (retaining transcript-level NTKT causal perplexity head as the active production baseline).
- **Subnet Routing**: Re-routes Bittensor network roles: **Subnet 59 (Agent Arena)** is used for competitive AI agent trajectory evaluation and RL policy evolution; **Subnet 42 (Masa Data Subnet)** is used for real-time web and social data scraping.

### Decision 11: Gensyn Verde RepOps Proof-of-Learning
- **Description**: Enforces Gensyn Verde RepOps deterministic execution wrappers across all decentralized compute worker nodes, guaranteeing bitwise-identical matrix math and gradient distance validation ($d_{\text{grad}} \le 10^{-5}$).

### Decision 12: Sybil Resistance Gateway with Human Passport
- **Description**: API gateway filters requests using Gitcoin / Human Passport Unique Humanity Score $\text{Score} \ge 20.0$, backed by **24-hour local Redis score caching**. Accounts scoring $< 20.0$ are sandboxed from global RL updates ($R$).

### Decision 13: Dual-Track 5-Tier Testing Framework
- **Description**: Formalized 5-tier testing suite: Tiers 1–4 Opaque-box requirement testing (unit, event bus, DPI sandbox, load), Tier 5 White-box adversarial testing (ZKP soundness, StackWarp SMT injection, prompt injection).

---

## 3. Project File Artifact Index

| Relative File Path | Document Name & Purpose | State / Status |
| :--- | :--- | :--- |
| `PRD.md` | Product Requirements Document (Vision, Personas, Features F1-F24, SLAs, v1.7.0 Baseline) | `APPROVED_BASELINE` (1.7.0) |
| `TRD.md` | Technical Requirements Document (Stack Matrix, Cairo Code, Schemas, v1.5.0 Baseline) | `SPEC_UPDATED` (1.5.0) |
| `architecture.md` | System Architecture Document (Diagrams, Specs §§1-16, v1.6.0 Baseline) | `SPEC_UPDATED` (1.6.0) |
| `Roadmap.md` | Project Implementation Roadmap (7 Phases, Deliverables D1.1-D7.4, v1.7.0 Baseline) | `APPROVED_BASELINE` (1.7.0) |
| `State.md` | System Readiness Index (SRI 25 Modules, Readiness Matrix, v1.7.0 Baseline) | `ACTIVE_LOG` (1.7.0) |
| `context.md` | Active Context State (Hardened Boundaries, 13 Key Decisions, v1.7.0 Baseline) | `ACTIVE_LOG` (1.7.0) |
| `validation_report.md` | Independent 25-Claim Validation & Verification Report | `APPROVED_BASELINE` (1.7.0) |
| `review_analysis.md` | Comprehensive Architectural Review & Trade-Off Analysis Report | `APPROVED_BASELINE` (1.7.0) |
| `anonymized_analytics_schema.json` | JSON Schema for out-of-enclave aggregate retention telemetry | `SPEC_COMPLETE` |
| `w3c_open_badges_schema.json` | JSON Schema for W3C Verifiable Credentials & OB3.0 payloads | `SPEC_COMPLETE` |
| `digilocker_api_setu_payload.json` | JSON Schema for DigiLocker API Setu APAAR credit transmission | `SPEC_COMPLETE` |

---

## 4. Operational Directives for Implementation Workers

1. **Strict Non-Cheating Mandate**: All future code implementations must be genuine. No dummy functions, hardcoded test results, or facade outputs will be permitted. Forensic auditing will verify all code paths.
2. **v1.7.0 Interface & Constraint Fidelity**: Downstream code authored in `src/` must strictly match the updated v1.7.0 specifications defined across `PRD.md`, `validation_report.md`, and `review_analysis.md`.
3. **Continuous Tracking**: `State.md` and `context.md` must be updated upon completion of every major implementation milestone.

---
*End of context.md v1.7.0*
