# Self-Sovereign Socratic Engine & Living Evidence Graph - System Readiness Index & State v2.0

# Project Title: Self-Sovereign Socratic Engine & Living Evidence Graph of Human Capability

**Document Version**: 2.1.2  
**Current Milestone**: Phase 1 Sprint 1 Active — TASK-001 Polyglot Monorepo Scaffold & TASK-002/002b Next.js Frontend Complete & Verified  
**Date**: 2026-08-18  

---

## 1. System Readiness Index (SRI) Reset

*Important Operational Note*: In Version 2.1, the System Readiness Index (SRI) continues to **reflect actual software implementation status**. While specification design completeness across all architectural, mathematical, security, and interface definitions is 100% complete for the living evidence graph baseline, software implementation readiness across unbuilt components is strictly recorded as **0%**. Fictitious 95%–98% readiness scores for unwritten code remain eliminated to ensure rigorous engineering transparency as Phase 1 implementation begins in `src/`.

| Subsystem Module | Target Readiness | Current Implementation Readiness | Health Status | Key Operational Blockers / Verification Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Foundation: Polyglot Monorepo Architecture & Toolchain Scaffolding** | 100% | **100%** | `VERIFIED_AND_LOCKED` | Fully scaffolded Python package hierarchy in `src/`, Rust workspace `Cargo.toml`, Cairo 1.0 `Scarb.toml`, and Terraform directories. 100% verified via `scripts/verify_scaffold.py`. |
| **Frontend: Next.js 14 App Router, Theming & 3 Core Flows (`frontend/`)** | 100% | **100%** | `VERIFIED_AND_LOCKED` | Next.js 14.2 App Router, Tailwind CSS v3, 4 theme palettes, 3 core interactive flows (`/learner`, `/graph`, `/employer`), `ThinkingSkeleton`, `WaveformVisualizer`, `FeynmanModeModal`, `DecayPopQuizDrawer`, `CandidateDossierModal`, and global `PopQuizContext`. 100% verified. |
| **Module 1: Decoupled TEE/GPU Compute & Security Infrastructure** | 100% | **0%** | `READY_FOR_KICKOFF` | Decoupled architecture: Qwen2.5-32B INT4 LLM inference (28.00 GB total VRAM) running on 80GB GCP GPU pools (`a2-highgpu-1g` A100 80GB / H100 80GB) or multi-GPU, while single 24GB L4 GPUs (`g2-standard-8`) host lighter workloads, vector embeddings, and speculative N-gram lookup; Stwo M31 proof generation executes in GCP Confidential Space (AMD SEV-SNP TEE for Capability Attestation Generation & Evidence-Backed Profile Signing) with SMT disabled and Intel/AMD CET Shadow Stacks enabled (`-fcf-protection=full`). Specification v2.0 complete; software implementation 0%. |
| **Module 2: Milvus Vector Database & Hyperbolic Projection Layer** | 100% | **0%** | `READY_FOR_KICKOFF` | Milvus vector database cluster integrated with custom `Log₀` tangent-space mapping preprocessing adapter ($\text{Log}_0(u) = \text{artanh}(\|u\|) \frac{u}{\|u\|}$) and 32-bit scalar norm storage. Specification v2.0 complete; software implementation 0%. |
| **Module 3: Unified Stwo M31 zk-STARK Proving Substrate** | 100% | **0%** | `READY_FOR_KICKOFF` | Consolidated single prover StarkWare Stwo M31 Mersenne prime field ($p = 2^{31} - 1$) with Cairo 1.0 felt range assertions (`assert witness.correct_i * (1 - witness.correct_i) == 0`) and AVX-512 SIMD vectorization proving multi-vector Capability Evidence Chains. Specification v2.0 complete; software implementation 0%. |
| **Module 4: DPDP Act 2023 Consent Architecture & Learner Privacy** | 100% | **0%** | `READY_FOR_KICKOFF` | Verifiable Parental Consent (VPC) workflows for under-18 minor learners, differential privacy noise insertion ($\epsilon = 0.5, \delta = 10^{-6}$), purpose-bound consent ledger (analytics, research, capability tracking across the 7 evidence vectors), and 5-second data revocation purge worker. Specification v2.0 complete (`docs/consent_architecture.md`); software implementation 0%. |
| **Module 5: Multi-Agent LangGraph Engine & Checkpointing** | 100% | **0%** | `READY_FOR_KICKOFF` | LangGraph Core ($\ge 1.2$) differential state serialization via standard LangGraph checkpointing & channel reducers ($O(N)$ write scaling over 50+ turns, turn SLA $\le 1.8\text{s}$), capturing inquiry depth for Vector 1 (Questioning), backed by Redpanda Event Bus & sliding-window double-buffered Red Team queue. Specification v2.0 complete; software implementation 0%. |
| **Module 6: System 1 vLLM Speculative Inference Engine** | 100% | **0%** | `READY_FOR_KICKOFF` | System 1 Socratic Tutor powered by Qwen2.5-32B INT4 AWQ on GPU pool with vLLM native MTP or N-gram prompt lookup decoding (`--speculative-model ngram`) maintaining $t_{\text{first\_token}} \le 1.0\text{s}$. Specification v2.0 complete; software implementation 0%. |
| **Module 7: pyKT Multidimensional Capability Engine** | 100% | **0%** | `READY_FOR_KICKOFF` | pyKT library models (Deep Knowledge Tracing DKT / Attentive Knowledge Tracing AKT) as primary capability estimator predicting probability of Demonstrated Competence $P(L_t)$ across the 7 evidence vectors. Specification v2.0 complete; software implementation 0%. |
| **Module 8: Dialogue-Native NTKT & Sycophantic Drift Score (SDS)** | 100% | **0%** | `READY_FOR_KICKOFF` | Causal perplexity NTKT evaluation head monitoring student turn transcripts to compute real-time Sycophantic Drift Score $\text{SDS}_t \in [0, 1]$. Specification v2.0 complete; software implementation 0%. |
| **Module 9: Lobotomized Turing Novice & Timed-Feynman Reflection Engine** | 100% | **0%** | `READY_FOR_KICKOFF` | Reverse-teaching Proof of Teaching ($\text{PoTI}$) evaluation operationalizing Vector 4 (Explanation) and Vector 6 (Recovery) against synthetic Lobotomized Turing Novice personas under composite formula $\text{PoTI} \ge 0.85$, extended with explicit timed-reflection mode ($30\text{s}\text{--}300\text{s}$ timer) and distinct Redpanda telemetry metric logging (`source: "explicit_timed_feynman"`). Specification v2.0 complete; software implementation 0%. |
| **Module 10: Symbolic Math Verification Engine (CAS)** | 100% | **0%** | `READY_FOR_KICKOFF` | SymPy / Lean 4 symbolic algebra verification pipeline operationalizing Vector 2 (Application), verifying expression equivalence, and detecting algebraic step fallacies ($\le 500\text{ms}$ SLA). Specification v2.0 complete (`docs/math_verification.md`); software implementation 0%. |
| **Module 11: Anti-Cheat Prompt Evaluation Suite** | 100% | **0%** | `READY_FOR_KICKOFF` | Automated verifier test harness executing ~200 adversarial prompts across 8 attack categories (prompt injection, answer extraction, sycophancy). Specification v2.0 complete (`docs/pedagogical_spec.md`); software implementation 0%. |
| **Module 12: Dual-Tier Adaptive PWA & Low-Bandwidth Transport** | 100% | **0%** | `READY_FOR_KICKOFF` | Vite dynamic chunking into Mobile Lite ($\le 150\text{ KB}$) and Desktop Studio ($\sim 1.2\text{ MB}$) based on multi-signal hardware/network detection. Unified IndexedDB caching of local Living Evidence Graph and Protobuf sync ($\le 1.2\text{ KB}$) for 256 kbps. Specification v2.0 complete; software implementation 0%. |
| **Module 13: Evidence-Backed Capability Profile Engine & DigiLocker Setu Gateway** | 100% | **0%** | `READY_FOR_KICKOFF` | JSON-LD capability profile generator (W3C VC v2.0 / OB3.0 wrapping 7-vector Capability Evidence Chains) and DigiLocker API Setu async HMAC-SHA256 webhook integration pushing profiles to 700M+ student APAAR IDs. Specification v2.0 complete; software implementation 0%. |
| **Module 14: Employer Semantic Capability Query API & Stripe Fiat Monetization Gateway** | 100% | **0%** | `READY_FOR_KICKOFF` | Production Stripe billing API integration for subscription management and natural language Employer Semantic Capability Query API over the Living Evidence Graph ($t_{\text{query}} \le 150\text{ms}$). Specification v2.0 complete; software implementation 0%. |
| **Module 15: Efficacy Study Execution Harness** | 100% | **0%** | `READY_FOR_KICKOFF` | Small-N (30–50 student) SRI Khanmigo-style study protocol harness measuring pre/post learning gain scores ($g \ge 0.35$) and Cohen's $d$ effect size across the 7 evidence vectors. Specification v2.0 complete (`docs/efficacy_study_protocol.md`); software implementation 0%. |
| **Module 16: Verification Gates Subsystem** | 100% | **0%** | `READY_FOR_KICKOFF` | Automated build pipeline verification gates checking file existence (`verify_files_exist.py`) and SHA-256 content hashes (`verify_content_hashes.py`). Specification v2.0 complete; software implementation 0%. |
| **Module 17: Living Evidence Graph Engine (Skill Vault)** | 100% | **0%** | `READY_FOR_KICKOFF` | Graph data structures tracking capability nodes across $(v_1, \dots, v_7)$, managing terminal state transitions to 'Demonstrated Competence', and assembling cryptographic Capability Evidence Chains. Specification v2.0 complete; software implementation 0%. |

---

## 2. Architectural Component Readiness Matrix

```
┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│                             ARCHITECTURAL COMPONENT MATRIX v2.0                                   │
├──────────────────────────┬─────────────────────────────────┬──────────────────────────────────────┤
│ Component Name           │ Specified Technology (v2.0)     │ Verification State                   │
├──────────────────────────┼─────────────────────────────────┼──────────────────────────────────────┤
│ Monorepo Scaffold & Stubs│ Python/Rust/Cairo/Terraform     │ IMPLEMENTED_AND_VERIFIED (100%)      │
│ LLM Inference Engine     │ GPU Pool (Qwen2.5-32B INT4 AWQ) │ SPEC_APPROVED (0% Implementation)    │
│ ZK Proof Enclave         │ GCP Confidential Space SEV-SNP  │ SPEC_APPROVED (0% Implementation)    │
│ TEE-ZKP Attestation      │ Stwo M31 Cairo Public Input     │ SPEC_APPROVED (0% Implementation)    │
│ Agent Orchestrator       │ LangGraph Checkpoints & Reducers│ SPEC_APPROVED (0% Implementation)    │
│ Vector Database          │ Milvus Cluster + Log₀ Adapter   │ SPEC_APPROVED (0% Implementation)    │
│ Proving Substrate        │ Stwo M31 Circle STARK (Mersenne)│ SPEC_APPROVED (0% Implementation)    │
│ Consent Architecture     │ DPDP Act 2023 VPC & Privacy     │ SPEC_APPROVED (0% Implementation)    │
│ Capability Tracing       │ pyKT (7 Evidence Vectors)       │ SPEC_APPROVED (0% Implementation)    │
│ Dialogue Monitoring      │ NTKT Sycophantic Drift Score    │ SPEC_APPROVED (0% Implementation)    │
│ Math Verification        │ SymPy / Lean 4 Symbolic CAS     │ SPEC_APPROVED (0% Implementation)    │
│ Anti-Cheat Suite         │ ~200 Prompt Adversarial Bench   │ SPEC_APPROVED (0% Implementation)    │
│ Low-Bandwidth Client     │ Single Adaptive PWA (Dual-Tier) │ SPEC_APPROVED (0% Implementation)    │
│ Evidence Profiles        │ W3C VC v2.0 / OB3.0 (7 Vectors) │ SPEC_APPROVED (0% Implementation)    │
│ Identity Gateway         │ OAuth 2.0 & DigiLocker Setu     │ SPEC_APPROVED (0% Implementation)    │
│ Employer Product & SaaS  │ Semantic Query API & Stripe     │ SPEC_APPROVED (0% Implementation)    │
│ Efficacy Protocol        │ 30-50 Student SRI Study (7-Vec) │ SPEC_APPROVED (0% Implementation)    │
│ Verification Gates       │ File Existence & SHA-256 Hashes │ SPEC_APPROVED (0% Implementation)    │
│ Living Evidence Graph    │ 7-Vector Capability DAG (Vault) │ SPEC_APPROVED (0% Implementation)    │
│ Terminal Node State      │ Demonstrated Competence         │ SPEC_APPROVED (0% Implementation)    │
└──────────────────────────┴─────────────────────────────────┴──────────────────────────────────────┘
```

---

## 3. Deferred V2 Subsystem Register

The following components have been relocated from V1 production scope to the V2 Appendix and are marked as `DEFERRED_TO_V2`.

| Subsystem Component | Status | Target Phase | Rationale & Strategic Alignment |
| :--- | :---: | :---: | :--- |
| **SKP Tokenomics & SKP NFTs** | `DEFERRED_TO_V2` | V2 Appendix A.1 | Replaced in V1 by standard Stripe fiat SaaS billing to eliminate crypto token volatility and legal/regulatory friction. |
| **Cross-Chain Employer Escrows** | `DEFERRED_TO_V2` | V2 Appendix A.2 | Replaced in V1 by Stripe fiat escrow APIs and standard B2B employer subscriptions. |
| **Gensyn Verde RepOps PoL** | `DEFERRED_TO_V2` | V2 Appendix A.3 | Replaced in V1 by GCP managed GPU infrastructure for deterministic operational SLAs. |
| **Bittensor Subnets (SN59 & SN42)** | `DEFERRED_TO_V2` | V2 Appendix A.3 | Decentralized agent arena and web scraping deferred to experimental V2 research track. |
| **Learner Data DAO** | `DEFERRED_TO_V2` | V2 Appendix A.4 | Telemetry pooling and data dividend distribution deferred to V2 protocol governance. |
| **Open Campus ID DID Federation** | `DEFERRED_TO_V2` | V2 Appendix A.4 | Replaced in V1 by standard OAuth 2.0 and DigiLocker Setu identity verification. |
| **FHE Linear Activation Probing** | `DEFERRED_TO_V2` | V2 Appendix A.4 | Encrypted model activation probing deferred to future homomorphic research phase. |
| **TLSNotary MPC Provenance** | `DEFERRED_TO_V2` | V2 Appendix A.4 | 3-party web transcript notarization deferred to V2 web proof track. |

---

## 4. Context State Log

### Version 2.0 State Transitions & Decision Log
1. **2026-08-08 (18:00 UTC)**: Major Version 2.0 Architectural Cleanup & De-Risking executed.
2. **Decoupled TEE/GPU Architecture (R1)**: Decoupled LLM inference from hardware TEE enclaves. Heavy 32B model inference (28.00 GB total VRAM) maps to 80GB GCP GPU pools (`a2-highgpu-1g` A100 80GB / H100 80GB) or multi-GPU, while single 24GB L4 GPUs (`g2-standard-8`) host lighter workloads, vector embeddings, and speculative N-gram lookup. TEE enclaves (GCP Confidential Space AMD SEV-SNP) are reserved strictly for capability attestation generation (Stwo M31) and evidence-backed capability profile signing.
3. **Blockchain & Tokenomics Relocation (R2)**: Removed all Web3, smart contract (`ISKPTokenomics.sol`, `EmployerEscrowVault.sol`), token buyback/burn, Gensyn RepOps, Bittensor Subnet (59, 42), Data DAO, and Open Campus ID DID elements from V1 production main bodies. All Web3 features relocated to V2 Appendices. V1 monetization set strictly to Stripe fiat SaaS pricing; identity set to OAuth 2.0 and DigiLocker Setu.
4. **Milvus + Hyperbolic Projection Layer (R3)**: Replaced HyperspaceDB/HyEm with Milvus as the primary vector store across all specifications. Retained hyperbolic geometry (Poincaré distance, conformal scaling, `Log₀` tangent-space mapping) as a custom preprocessing projection layer prior to Milvus HNSW indexing.
5. **pyKT & NTKT Alignment (R4)**: Adopted pyKT library models (DKT/AKT) as the primary capability and demonstrated competence signal across the 7 evidence vectors. Scoped NTKT strictly to student dialogue transcript perplexity monitoring and Sycophantic Drift Score ($\text{SDS}_t$) computation.
6. **2026-08-08**: Authored 4 standalone v2.0 specification documents in `docs/` (`consent_architecture.md`, `pedagogical_spec.md`, `math_verification.md`, `efficacy_study_protocol.md`) covering DPDP compliance, pedagogical RL/ZPD models, symbolic CAS verification, and small-N efficacy research protocols.
7. **Offline Support & Verification Gates (R9a, R10)**: Integrated Offline-First PWA architecture with 256 kbps bandwidth budget and hard build pipeline verification gates (`verify_files_exist.py`, `verify_content_hashes.py`).
8. **System Readiness Index Reset**: Reset System Readiness Index from fictitious 95%–98% scores to **0% implementation readiness** across all unbuilt software modules, establishing a clean, honest engineering baseline for Phase 1 code implementation.
9. **2026-08-14**: Integrated Timed-Reflection / Timed-Feynman Mode Extension (Decision 17 / CLM-017), establishing dual-tier recalibration UX and distinct Redpanda telemetry logging.
10. **2026-08-16 (08:00 UTC)**: Architectural Pivot to Living Evidence Graph of Human Capability (Decision 18). Universally superseded "proof of knowledge", static certificates, and binary "mastery" (`MASTERED`) with continuous capability tracking over the 7 Evidence Vectors (Questioning, Application, Transfer, Explanation, Failure, Recovery, Time), terminal node state `Demonstrated Competence`, the Skill Vault as a Living Evidence Graph, Evidence-Backed Capability Profiles, and the Employer Semantic Capability Query API.
11. **2026-08-18 (05:30 UTC)**: TASK-001 Polyglot Monorepo Scaffolding Completed & Verified.
    - Scaffolded full multi-language directory hierarchy (`src/api`, `src/components`, `src/engines`, `src/schemas`, `src/services`, `src/store`, `src/telemetry`, `src/types`, `src/hyperbolic`, `src/tracing`, `src/verification`, `src/consent`, `src/credentials`, `src/core`, `src/db`).
    - Configured root Rust workspace `Cargo.toml` and Cairo 1.0 `Scarb.toml` manifests.
    - Created cloud infrastructure modules in `infra/terraform/`.
    - Authored and verified `scripts/verify_scaffold.py` ensuring zero missing modules or broken imports.
12. **2026-08-18 (06:10 UTC)**: TASK-002 Next.js Frontend Core Scaffolding Completed & Verified.
    - Scaffolded `frontend/` directory with Next.js 14.2.15 App Router, React 18.3.1, TypeScript 5.4.5, Tailwind CSS v3.4.14, and `next-themes`.
    - Authored 4 curated, sophisticated design theme palettes in `src/app/globals.css` (Light Ivory, Dark Obsidian, Solarized Deep Teal, Tokyo Night).
    - Defined strict TypeScript domain models for 7 Evidence Vectors ($v_1 \dots v_7$), 12 Capability Nodes, 3 Candidate Profiles, Dialectic Socratic Chat, and Ebbinghaus Recall items in `src/types/index.ts`.
    - Implemented full mock datasets in `src/data/mockData.ts`.
    - Implemented UI primitives and layout: `ThemeProvider.tsx`, `ThemeSwitcher.tsx`, `Navbar.tsx`, `DecayPopQuizDrawer.tsx`, and root `layout.tsx`.
13. **2026-08-18 (06:15 UTC)**: TASK-002b Next.js Frontend Interactive Flows, Animated Components & Routes Completed & Verified.
    - Implemented `ThinkingSkeleton.tsx` (animated shimmer/pulse skeleton showing Socratic inquiry reasoning steps).
    - Implemented `WaveformVisualizer.tsx` (16-bar animated audio waveform reacting dynamically during simulated AI speech with play/pause and speeds).
    - Implemented `FeynmanModeModal.tsx` (timed-reflection / Feynman reverse-teaching interactive modal with 60s/120s timer, reflection prompt, PoTI scoring, and confetti).
    - Implemented `SocraticChat.tsx` (full interactive Socratic dialectic chat with streaming text simulation, preset inquiry prompts, speech synthesis toggle, and Feynman trigger).
    - Implemented `NodeDetailModal.tsx` (expanding modal showing deep capability breakdown with 7 Evidence Vectors radar/bars, Demonstrated Competence badge, Stwo M31 STARK hash, and W3C VC export).
    - Implemented `SkillGraph.tsx` (interactive SVG DAG with >=10 capability nodes, domain color-coding, prerequisite links, search/filter controls, and node selection).
    - Implemented `CandidateCard.tsx` (match score, capability badges, 7-vector sparkline, and view dossier button).
    - Implemented `CandidateDossierModal.tsx` (complete candidate capability dossier with living evidence graph inspector, assessment conditions, and cryptographic attestation seals).
    - Implemented `EmployerSearch.tsx` (natural language search bar with query suggestions, filter presets, interactive multi-vector threshold sliders, and matching candidate list for Alice, Bob, Elena).
    - Implemented `DecayPopQuizDrawer.tsx` (spring-animated slide-over drawer with `backdrop-blur-md bg-background/80`, 20s active-recall timer, multiple choice questions, instant feedback, and interactive Ebbinghaus decay curve rebound visualization $\Delta S = +0.35$).
    - Implemented Page Routes: `/` (Landing & Socratic Chat Hub), `/learner` (Learner Socratic Dialectic), `/graph` (Interactive Skill Graph), `/employer` (Employer Semantic Search).
    - Successfully compiled production build (`next build`) and passed all ESLint checks with 0 errors and 0 warnings.

---
*End of State.md v2.0*

