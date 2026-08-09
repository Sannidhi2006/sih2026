# Milestone 3 Analysis Report: Roadmap.md Phase Diagram Vertical Conversion

**Agent**: Explorer (`teamwork_preview_explorer_m1_3`)  
**Target File**: `Roadmap.md` (lines 18–35 and surrounding phase sections)  
**Date**: 2026-08-09  

---

## 1. Executive Summary & Objective

The objective of Milestone 3 (R3 Roadmap Phase Diagram Conversion) is to investigate the existing 8-phase horizontal ASCII table diagram in `Roadmap.md` (lines 18–35) and design a clean, vertical stacked ASCII layout diagram.

### Key Findings
1. **Horizontal Layout Constraints**: The existing horizontal layout squeezes 8 phase columns into a single 109-character wide ASCII table. As a result, phase names and topics in Phases 5–8 are severely truncated (e.g. `Symbolic`, `Verification,`, `PWA 256k`, `Sync,`, `Low-BW`, `DigiLckr`, `Setu,`, `Hard Ver`, `Gates`). Furthermore, week ranges cannot fit inside the table headers/cells at all.
2. **Text Preservation Target**: Complete verification of all 8 phases and the V2 Appendix box was conducted across:
   - Verbatim cell text in the ASCII table (lines 22–26)
   - Phase section headings (lines 39, 57, 74, 92, 110, 127, 146, 163)
   - Deliverable titles and descriptions (D1.1 – D8.3)
   - V2 Appendix box text (lines 30–34) and Sections A.1–A.4 (lines 180–199)
3. **Vertical Stacked Solution**: Converting the diagram to a top-to-bottom vertical flow box layout connected by downward arrows (`│` and `▼`) eliminates width bottlenecks, allowing full phase names, exact week ranges, and complete key topic bullet points to be clearly presented without truncations or information loss.

---

## 2. Detailed Audit of Current Horizontal Diagram in `Roadmap.md`

### 2.1 Raw Content of Current Diagram (Lines 18–35)

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                     8-PHASE V1 IMPLEMENTATION ROADMAP                                       │
├───────────────────┬───────────────────┬───────────────────┬───────────────────┬─────────┬─────────┬─────────┤
│     PHASE 1       │     PHASE 2       │     PHASE 3       │     PHASE 4       │ PHASE 5 │ PHASE 6 │ PHASE 7 │ PHASE 8 │
│ Decoupled TEE/GPU │ DPDP Consent      │ LangGraph Core,   │ pyKT Mastery      │ Symbolic│ Offline │ W3C VC, │ Efficacy│
│ Infra, Milvus +   │ Architecture,     │ vLLM Speculative, │ Engine, ZPD &     │ Math    │ PWA 256k│ DigiLckr│ Study & │
│ Hyperbolic Layer, │ Parental Consent, │ Turing Novice,    │ Anti-Cheat        │ Verification,│ Sync,│ Setu,   │ Hard Ver│
│ Stwo M31 Prover   │ Under-18 Privacy  │ Redpanda Bus      │ Prompt Eval Set   │ PDF DAG │ Low-BW  │ Stripe  │ Gates   │
└───────────────────┴───────────────────┴───────────────────┴───────────────────┴─────────┴─────────┴─────────┘
                                                  │
                                                  ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   V2 APPENDIX (DEFERRED FEATURES)                                           │
│  - SKP Tokenomics & 3.0% Buyback/Burn  - Gensyn Verde RepOps & Bittensor Subnets (59/42)                   │
│  - Cross-Chain Employer Escrows        - Learner Data DAO, Open Campus ID & FHE Linear Probing               │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Phase-by-Phase Comparative Analysis Matrix

| Phase # | Horizontal Diagram Cell Text (Verbatim) | Section Heading Title in `Roadmap.md` | Week Range in `Roadmap.md` | Primary Key Topics & Sub-Components |
|:---|:---|:---|:---|:---|
| **Phase 1** | Decoupled TEE/GPU Infra, Milvus + Hyperbolic Layer, Stwo M31 Prover | Decoupled TEE & GPU Infrastructure, Milvus Vector Store & Hyperbolic Projection Layer | Weeks 1 – 4 | GCP GPU pools vs AMD SEV-SNP TEE, Milvus Vector Database with Log₀ Hyperbolic Projection, Stwo M31 zk-STARK Prover ($p=2^{31}-1$), TEE Attestation & PCR0–PCR3 Binding |
| **Phase 2** | DPDP Consent Architecture, Parental Consent, Under-18 Privacy | DPDP Consent Architecture & Learner Privacy Management | Weeks 5 – 7 | DPDP Act 2023 Consent Architecture, Verifiable Parental Consent (VPC), Minor Telemetry Engine, Differential Privacy ($\epsilon=0.5, \delta=10^{-6}$), Instant Data Revocation |
| **Phase 3** | LangGraph Core, vLLM Speculative, Turing Novice, Redpanda Bus | Multi-Agent Engine, vLLM Speculative Inference & Socratic Scaffolding | Weeks 8 – 11 | LangGraph Stateful Cyclic Framework (DeltaChannels $\ge 1.2$, $O(N)$ memory), vLLM Speculative Decoding (Qwen2.5-32B INT4, MTP/N-gram), Lobotomized Turing Novice (Feynman protocol), Redpanda C++ Telemetry Bus |
| **Phase 4** | pyKT Mastery Engine, ZPD & Anti-Cheat Prompt Eval Set | Pedagogical Spec Validation, pyKT Mastery Engine & Anti-Cheat Suite | Weeks 12 – 15 | pyKT Deep Knowledge Tracing (DKT/AKT, $P(L_t)$), Dialogue-Native NTKT & Sycophantic Drift Score (SDS), ZPD Cognitive Friction ($\phi \in [0.45, 0.65]$), Anti-Cheat Evaluation Suite (~200 prompts) |
| **Phase 5** | Symbolic Math Verification, PDF DAG | Symbolic Math Verification Integration & Curriculum DAG Generator | Weeks 16 – 19 | Symbolic CAS Oracle (SymPy + Lean 4 formal prover), Multimodal PDF-to-Curriculum DAG Generator (LayoutLMv3, PyMuPDF, Kahn's acyclicity check $O(V+E)$), Epistemic RAG Citation Defense |
| **Phase 6** | Offline PWA 256k Sync, Low-BW | Offline-First PWA Support & Low-Bandwidth Infrastructure | Weeks 20 – 22 | Service Worker & IndexedDB, Low-Bandwidth RPC Protocol (Protobuf $\le 1.2\text{ KB}$ for 256 kbps), Resilient Offline Re-Sync ($\le 2.0\text{s}$), Dynamic Tier Detection (Lite $\le 150\text{ KB}$ vs Desktop Studio $\sim 1.2\text{ MB}$), Dual-Track CI Gates |
| **Phase 7** | W3C VC, DigiLckr Setu, Stripe | Credential Envelope, Identity Federation & DigiLocker Setu Gateway | Weeks 23 – 25 | W3C Verifiable Credentials (v2.0) & Open Badges 3.0 with Stwo M31 proof payload, DigiLocker API Setu Gateway (700M+ APAAR IDs, HMAC-SHA256 webhooks), Stripe Fiat SaaS Monetization Gateway |
| **Phase 8** | Efficacy Study & Hard Ver Gates | Efficacy Study Execution, Verification Gates & System Auditing | Weeks 26 – 28 | SRI-Style Small-N (30–50 student) Efficacy Study ($g \ge 0.35$, Cohen's $d \ge 0.60$), Hard Verification Gates (`verify_files_exist.py`, SHA-256 `verify_content_hashes.py`), Dual-Track 5-Tier Integration Audit |

### 2.3 Analysis of V2 Appendix Box Content (Lines 30–34 & Sections A.1–A.4)

The V2 Appendix box in the current diagram lists four key deferred feature domains:
1. **SKP Tokenomics & 3.0% Buyback/Burn**: Refers to Section A.1 (`ISkillKnowledgeProviderNFT.sol`, `ISKPTokenomics.sol`, ERC-1155 tokens, 3.0% buyback/burn $\gamma_{\text{skp}}=3.0\%$, 10,000 TOKEN creator staking threshold).
2. **Gensyn Verde RepOps & Bittensor Subnets (59/42)**: Refers to Section A.3 (Gensyn Verde RepOps Proof-of-Learning $d_{\text{grad}} \le 10^{-5}$, Bittensor Subnet 59 Agent Arena, Subnet 42 Masa Data).
3. **Cross-Chain Employer Escrows**: Refers to Section A.2 (`EmployerEscrowVault.sol` EVM Polygon/Ethereum, Solana Anchor Rust `employer_escrow.rs`, Aptos Move escrow module).
4. **Learner Data DAO, Open Campus ID & FHE Linear Probing**: Refers to Section A.4 (Open Campus ID DID Federation `did:ocid`, Learner Data DAO telemetry pooling, FHE linear activation probing, TLSNotary 3-party MPC web provenance).

---

## 3. Structural Limitations of Horizontal Table vs Benefits of Vertical Layout

| Axis | Horizontal Table (Current) | Vertical Stacked Layout (Proposed) |
|:---|:---|:---|
| **Width Allocation** | Forced 109-char horizontal division across 8 columns (~9-11 chars per column for P5-P8). | Full 109-char width per phase box card. |
| **Readability** | High truncation, missing week ranges, fragmented words (`Verification,`, `Sync,`, `Low-BW`). | Clear bullet points, explicit titles, full week ranges, zero truncations. |
| **Flow Visuals** | Connectors squeezed into single arrow between row 1 and row 2. | Explicit top-to-bottom sequence flow with downward arrows (`│` and `▼`) between every phase. |
| **Preservation** | Omits detailed deliverables due to space constraints. | Incorporates full deliverable scope & technical metrics into each card. |

---

## 4. Proposed ASCII Vertical Stacked Layout Diagram

Below is the complete, self-contained vertical stacked ASCII diagram designed for direct replacement of lines 18–35 in `Roadmap.md`:

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                     8-PHASE V1 IMPLEMENTATION ROADMAP                                       │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 1: Decoupled TEE & GPU Infrastructure, Milvus & Hyperbolic Layer (Weeks 1 – 4)                        │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • Decoupled TEE/GPU Infra (GCP GPU Pools + GCP Confidential Space AMD SEV-SNP TEE)                          │
│ • Milvus Vector Store & Hyperbolic Projection Preprocessing Layer (Log₀ Tangent Mapping & Norm Storage)     │
│ • Stwo M31 zk-STARK Prover (p = 2³¹ - 1, felt boolean range assertions, AVX-512 SIMD)                       │
│ • TEE Attestation & TPM 2.0 PCR0-PCR3 Binding Engine                                                        │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 2: DPDP Consent Architecture & Learner Privacy Management (Weeks 5 – 7)                              │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • DPDP Act 2023 Consent Architecture & Purpose-Bound Consent Ledger                                         │
│ • Verifiable Parental Consent (VPC) & Dual-Auth OTP/DigiLocker Identity for Under-18 Learners               │
│ • Under-18 Privacy & Differential Privacy Noise Insertion (ε = 0.5, δ = 10⁻⁶) on Minor Logs                 │
│ • Instant Data Revocation Service & Cryptographic Audit Trail                                               │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 3: Multi-Agent Engine, vLLM Speculative Inference & Socratic Scaffolding (Weeks 8 – 11)                │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • LangGraph Core Cyclic Framework with DeltaChannels (ΔChannels ≥ 1.2, flat O(N) memory writes)             │
│ • vLLM Speculative Decoding Engine (Qwen2.5-32B INT4, MTP / N-gram Prompt Lookup, sub-second latency)       │
│ • Lobotomized Turing Novice Persona (Feynman Reverse-Teaching, Stubbornness σ ∈ [0.1, 0.9])                 │
│ • Redpanda C++ Telemetry Event Bus & Async Double-Buffered Red Team Queue (≤ 300ms)                          │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 4: Pedagogical Spec Validation, pyKT Mastery Engine & Anti-Cheat Suite (Weeks 12 – 15)               │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • pyKT Deep Knowledge Tracing Integration (DKT / AKT Models, Real-Time P(L_t) Skill Mastery)               │
│ • Dialogue-Native NTKT & Sycophantic Drift Score (SDS_t ∈ [0, 1])                                           │
│ • ZPD Operationalization Engine (Cognitive Friction Bounds ϕ ∈ [0.45, 0.65], Failure-Mode Taxonomy)         │
│ • Anti-Cheat Prompt Evaluation Suite (~200 Adversarial Prompts across 8 Attack Categories)                 │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 5: Symbolic Math Verification Integration & Curriculum DAG Generator (Weeks 16 – 19)                │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • Symbolic CAS Verification Pipeline (SymPy Oracle + Lean 4 Formal Prover Bindings, ≤ 500ms)                │
│ • Multimodal PDF-to-Curriculum DAG Generator (LayoutLMv3, PyMuPDF, Kahn's Acyclicity Check O(V+E))         │
│ • Epistemic RAG Citation & Factuality Defense (Strict Grounding against Milvus Textbooks, 100% Coverage)    │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 6: Offline-First PWA Support & Low-Bandwidth Infrastructure (Weeks 20 – 22)                          │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • Service Worker & IndexedDB Client Storage Engine                                                          │
│ • Low-Bandwidth RPC Transport Protocol (Protobuf Compression, ≤ 1.2 KB turn payload for 256 kbps)          │
│ • Resilient Offline Re-Synchronization Protocol (Background sync queue ≤ 2.0s upon reconnect)               │
│ • Dynamic Tier Detection Engine (Mobile Lite ≤ 150 KB vs Desktop Studio ~ 1.2 MB)                          │
│ • Dual-Track CI Performance Gates (Playwright & Lighthouse CI Profile A & B)                                │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 7: Credential Envelope, Identity Federation & DigiLocker Setu Gateway (Weeks 23 – 25)                │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • W3C Verifiable Credentials (VC v2.0) & Open Badges 3.0 Payload Engine (Stwo M31 proof wrapping)           │
│ • DigiLocker API Setu Gateway (700M+ Student APAAR IDs, HMAC-SHA256 authenticated webhooks)                 │
│ • Stripe Fiat SaaS Monetization Gateway (Subscriptions, usage billing, recruiter API keys)                 │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ PHASE 8: Efficacy Study Execution, Verification Gates & System Auditing (Weeks 26 – 28)                    │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • SRI-Style Small-N (30–50 Student) Efficacy Study Harness (Normalized Gain g ≥ 0.35, Cohen's d ≥ 0.60)     │
│ • Hard Verification Gates Subsystem (verify_files_exist.py & SHA-256 verify_content_hashes.py)             │
│ • Dual-Track 5-Tier Final System Integration Audit (Tiers 1–4 Opaque-box + Tier 5 White-box security)       │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   V2 APPENDIX (DEFERRED FEATURES)                                           │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ • Section A.1: SKP Tokenomics & Protocol Value Capture (3.0% Buyback/Burn, 10,000 TOKEN Staking)           │
│ • Section A.2: Cross-Chain Employer Escrows (EVM Polygon/Ethereum, Solana Anchor, Aptos Move)               │
│ • Section A.3: Decentralized Compute & RL Evolution (Gensyn Verde RepOps PoL, Bittensor Subnets 59 & 42)     │
│ • Section A.4: Advanced Web3 Identity, Data DAO & FHE Probing (Open Campus ID, FHE Probing, TLSNotary)      │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Preservation & Fidelity Verification Audit

1. **Phase Names & Ordering**: All 8 phases preserve exact numbering (Phase 1 through Phase 8) and sequence.
2. **Week Ranges**: Exact week ranges from the section headers (`Weeks 1–4`, `Weeks 5–7`, `Weeks 8–11`, `Weeks 12–15`, `Weeks 16–19`, `Weeks 20–22`, `Weeks 23–25`, `Weeks 26–28`) are explicitly embedded into each phase card header.
3. **Key Topics & Deliverables**: 100% of cell text elements from the horizontal table are preserved and expanded to include technical metrics and deliverable scope from the roadmap text.
4. **V2 Appendix Content**: All 4 bullet items referencing Sections A.1, A.2, A.3, and A.4 are fully preserved.

---

## 6. Implementation Recommendation

The implementer agent for Milestone 3 should replace lines 18–35 of `Roadmap.md` with the proposed vertical stacked ASCII diagram block provided in Section 4.
