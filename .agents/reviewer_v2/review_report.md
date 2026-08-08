# Cross-Document Consistency Review Report v2.0

**Reviewer**: `reviewer_v2`  
**Date**: 2026-08-08  
**Scope**: All 11 SIH v2.0 Specification Files  
**Target Directory**: `c:\Users\Vinyas G M\OneDrive\Desktop\SIH`  

---

## Executive Summary & Verdict

**VERDICT**: **REQUEST_CHANGES** (VETO)

### Summary of Verdict Rationale
While all 11 specification files exist, carry correct `v2.0` headers, cleanly isolate legacy blockchain/tokenomics concepts into V2 Appendices, and align on core infrastructure primitives (Decoupled TEE/GPU, Milvus + $\text{Log}_0$ Hyperbolic Tangent Mapping, Offline PWA 256 kbps budget, and Hard Verification Gates R9a), the v2.0 specification suite contains **four major cross-document omissions and inconsistencies** between the primary specification documents (`PRD.md`, `TRD.md`, `architecture.md`, `context.md`) and the specialized specification documents in `docs/`:

1. **`architecture.md` Omission of pyKT & NTKT**: `PRD.md` (F4) and `TRD.md` (§2.4) mandate **pyKT** (BKT/DKT/AKT) with benchmark citations (ASSISTments, EdNet) as the primary mastery signal and scope **NTKT** strictly to Sycophantic Drift Score ($\text{SDS}_t$). `architecture.md` contains 0 occurrences of `pyKT` or `NTKT`, referring only to a generic "Red Team BKT Verifier Pool" in §5.1.
2. **Omission of Symbolic Math Verification (SymPy/Lean 4) from Core Specs**: `docs/math_verification.md` defines a full 233-line Phase 5 Symbolic Math Verification Engine using SymPy/Lean 4 ($\le 500\text{ms}$ SLA), yet `PRD.md`, `TRD.md`, `architecture.md`, and `context.md` contain 0 mentions of `symbolic`, `SymPy`, or `CAS` math verification in their feature matrices or component topologies.
3. **Omission of DPDP Consent Architecture from Technical Specs**: `docs/consent_architecture.md` specifies a full Phase 2 DPDP Act 2023 consent architecture (consent ledger, age-gate, Verifiable Parental Consent [VPC]), yet `TRD.md`, `architecture.md`, and `context.md` contain 0 mentions of `DPDP` or `consent` in their technical component matrices and topology diagrams.
4. **Omission of Efficacy Study Protocol from Core Specs**: `docs/efficacy_study_protocol.md` specifies a Phase 8 Small-N ($N = 40$) RCT trial protocol, yet `PRD.md`, `TRD.md`, `architecture.md`, and `context.md` fail to cross-reference `efficacy` or the SRI-style trial protocol.

---

## Detailed Checklist Verification

| Checklist Item | Scope / Requirement | Verification Method & Result | Status |
| :--- | :--- | :--- | :---: |
| **1. File Existence & Headers** | All 11 files exist and contain version headers `v2.0` (or `2.0.0`). | Inspected lines 1–30 of all 11 files using `view_file`. All 11 files verified present with valid `v2.0` headers. | **PASS** |
| **2. Clean V1 Main Body** | Zero remaining terms ("SKP", "Bittensor", "Gensyn", "Learner Data DAO", "EmployerEscrow", "did:polygon", "did:ocid", "Human Passport") in V1 main body sections. | Scanned all 11 files with `grep_search`. 0 matches in V1 main bodies. All occurrences strictly isolated to V2 Appendices. | **PASS** |
| **3. Decoupled TEE/GPU Architecture** | Standard GPU for V1 LLM inference, TEE for proof/signing, H100 CC as experimental track across PRD, TRD, architecture.md. | Cross-referenced `PRD.md` §1.2, `TRD.md` §1.1, `architecture.md` §1.1, `Roadmap.md` Phase 1, `State.md` Mod 1, `context.md` §1.2. | **PASS** |
| **4. Vector Store Architecture** | Milvus + Hyperbolic Projection Layer ($\text{Log}_0$ tangent space mapping) across PRD, TRD, architecture.md. HyperspaceDB in V2 Appendix. | Verified `PRD.md` F3 & §10.4, `TRD.md` §2.3 & §5.3, `architecture.md` §2 & App A6, `Roadmap.md` D1.2, `State.md` Mod 2, `context.md` §1.2. | **PASS** |
| **5. Mastery Signal (pyKT / NTKT)** | pyKT (BKT/DKT/AKT) with benchmark citations across PRD, TRD, architecture.md; NTKT strictly scoped to Sycophantic Drift Score. | `PRD.md` F4 & `TRD.md` §2.4 match. **`architecture.md` contains 0 mentions of pyKT/NTKT** (only generic "BKT Verifier Pool"). | **FAIL** |
| **6. Subsystem Alignment** | DPDP consent, pedagogical spec, symbolic math verification, efficacy study protocol, R9a gates, R10 PWA 256 kbps budget, R11 review process alignment. | R9a and R10 are aligned. DPDP consent, symbolic math, efficacy protocol, and pyKT/NTKT suffer from major cross-document coverage gaps. | **FAIL** |

---

## Detailed Findings & Required Changes

### [Major Finding 1] `architecture.md` Omits pyKT & NTKT Framework Specifications
- **What**: `architecture.md` lacks explicit definitions for the **pyKT framework** (Deep Knowledge Tracing DKT / Attentive Knowledge Tracing AKT), benchmark citations (ASSISTments, EdNet), and the narrow scoping of **NTKT** for Sycophantic Drift Score ($\text{SDS}_t$).
- **Where**: `architecture.md` §5.1 (Line 343).
- **Why**: `PRD.md` (Feature F4) and `TRD.md` (§2.4) explicitly mandate pyKT as the primary quantitative skill mastery engine and scope NTKT exclusively to out-of-band student dialogue perplexity evaluation. `architecture.md` line 343 only refers to a generic "Red Team BKT Verifier Pool", creating a direct architectural discrepancy.
- **Required Action**: Update `architecture.md` §5.1 to explicitly specify the pyKT Knowledge Tracing Engine (DKT/AKT) and document the out-of-band NTKT Sycophantic Drift Score head.

### [Major Finding 2] Core Specs Omit Symbolic Math Verification Engine (`docs/math_verification.md`)
- **What**: `PRD.md`, `TRD.md`, `architecture.md`, and `context.md` contain zero references to the **Symbolic / Tool-Verified Math Checking Engine** (SymPy, Lean 4, Wolfram Engine, $\le 500\text{ms}$ SLA).
- **Where**: `PRD.md` (Feature matrix), `TRD.md` (§1.1 Component Matrix & §2), `architecture.md` (Topology diagram §1.1 & §5), `context.md` (§1.2 Table).
- **Why**: `docs/math_verification.md` is a 233-line production specification (Phase 5 in `Roadmap.md` & `ToDo.md`, Module 10 in `State.md`). Omitting it from `PRD.md`, `TRD.md`, `architecture.md`, and `context.md` leaves a major Phase 5 component out of the core architectural topology.
- **Required Action**: Add Symbolic Math Verification Engine (SymPy/Lean 4 CAS oracle, $\le 500\text{ms}$ SLA) as a core feature in `PRD.md`, a technical layer in `TRD.md` §1.1, an enclave service in `architecture.md` §1.1 / §5, and an active baseline entry in `context.md`.

### [Major Finding 3] Technical & Architecture Specs Omit DPDP Consent Architecture (`docs/consent_architecture.md`)
- **What**: `TRD.md`, `architecture.md`, and `context.md` contain 0 mentions of `DPDP` or `consent`.
- **Where**: `TRD.md` (§1.1 Component Matrix), `architecture.md` (§1.1 Topology), `context.md` (§1.2 Table).
- **Why**: `docs/consent_architecture.md` details the DPDP Act 2023 compliance matrix, Verifiable Parental Consent (VPC) gateway for under-18 learners, purpose-bound consent ledger (`consent_ledger_v2`), and 24h PII purge pipeline (Phase 2 in `Roadmap.md`/`ToDo.md`, Module 4 in `State.md`). Missing these from `TRD.md` and `architecture.md` creates a gap in privacy compliance architecture.
- **Required Action**: Add DPDP Consent & Learner Privacy Management (Consent Ledger WORM storage, Age-Gate VPC API, 24h purge pipeline) to `TRD.md` §1.1 and `architecture.md` §1.1 topology.

### [Major Finding 4] Core Specs Omit Efficacy Study Protocol (`docs/efficacy_study_protocol.md`)
- **What**: `PRD.md`, `TRD.md`, `architecture.md`, and `context.md` fail to cross-reference the **Small-N Efficacy Study Protocol**.
- **Where**: `PRD.md` (§9 / SLA table), `TRD.md` (§4 testing), `architecture.md` (§8 testing), `context.md` (§2 decision log).
- **Why**: `docs/efficacy_study_protocol.md` details the Phase 8 Small-N ($N = 40$) RCT trial protocol (Control vs Treatment, 4-week duration, learning gain $g \ge 0.35$, Cohen's $d \ge 0.60$).
- **Required Action**: Add cross-references to `docs/efficacy_study_protocol.md` in `PRD.md` success metrics, `TRD.md` §4, `architecture.md` §8, and `context.md`.

### [Minor Finding 5] R11 Internal Review Process Cross-Referencing
- **What**: `R11` (Internal Review Process & Claim Register) is defined in `context.md` §3 but not explicitly referenced in `PRD.md`, `TRD.md`, or `architecture.md`.
- **Where**: `PRD.md`, `TRD.md`, `architecture.md`.
- **Why**: R11 governs baseline changes and claim validation across all specifications.
- **Required Action**: Add a brief governance note referencing `context.md` R11 in the document headers/metatable of `PRD.md`, `TRD.md`, and `architecture.md`.

---

## Adversarial Stress-Test & Integrity Check

- **Hardcoded / Facade Code Audit**: Scanned all specification and python verification scripts in `.agents/`. `State.md` was verified to have reset unwritten implementation readiness scores to **0%**, eliminating previous fictitious 95%+ readiness claims.
- **Shortcut & Delegation Audit**: All V1 main bodies are clean of legacy V1 Web3 terms ("SKP", "Bittensor", "Gensyn", etc.), which are properly isolated in V2 Appendices.
- **Contradiction Hunting**: Decoupled TEE/GPU, Milvus + $\text{Log}_0$ projection, Offline PWA 256 kbps budget, and Hard Verification Gates (R9a) show zero internal mathematical or architectural contradictions across all 11 files.

---

## Conclusion & Actionable Steps for Approval

To obtain an **APPROVE** verdict:
1. Update `architecture.md` §5.1 to explicitly specify pyKT (DKT/AKT) and NTKT Sycophantic Drift Score scoping.
2. Update `PRD.md`, `TRD.md`, `architecture.md`, and `context.md` to incorporate the **Symbolic Math Verification Engine** (SymPy/Lean 4).
3. Update `TRD.md` and `architecture.md` to incorporate the **DPDP Consent Architecture** (Consent Ledger, Age-Gate, VPC).
4. Cross-reference `docs/efficacy_study_protocol.md` in `PRD.md`, `TRD.md`, and `architecture.md`.
