# Active Context & Decision Log — SIH v2.0

## Active Decisions
1. **TEE/GPU Architecture (R1)**: LLM inference (Qwen2.5-32B) is decoupled from TEE and runs on standard GPUs in V1. TEE enclaves (AMD SEV-SNP) are used strictly for proof generation and credential signing. NVIDIA H100 Confidential Computing mode is documented as an experimental V2 track.
2. **Blockchain & Tokenomics Relocation (R2)**: All SKP tokens, SKP NFTs, Smart Contracts (`ISKPTokenomics.sol`, `EmployerEscrowVault.sol`), Bittensor Subnets (59, 42), Gensyn Verde RepOps, Learner Data DAO, Open Campus ID DIDs, Human Passport / Gitcoin Sybil, and Cairo/STARK on-chain verification are removed from V1 main bodies and relocated to V2 Appendices. V1 monetization is Stripe-only fiat billing; V1 identity is OAuth 2.0 / DigiLocker federation only.
3. **Vector Database & Projection Layer (R3)**: HyperspaceDB is replaced by Milvus across all specs. Hyperbolic geometry (Poincaré distance, conformal scaling, `Log₀` tangent mapping) is retained as a preprocessing projection layer before Milvus indexing. HyperspaceDB is moved to V2 Appendix.
4. **Knowledge Tracing Architecture (R4)**: pyKT models (DKT/AKT) are adopted as the primary knowledge tracing and mastery signal with benchmark citations. NTKT is scoped strictly to dialogue monitoring and sycophancy detection (Sycophantic Drift Score).
5. **New Standalone Specifications**:
   - `docs/consent_architecture.md` (R5): DPDP Act 2023 compliance, parental consent, under-18 telemetry minimization.
   - `docs/pedagogical_spec.md` (R6 & R9b): Learner Model, Reward Function, ZPD operationalization, Failure-Mode Taxonomy, Metacognition, Anti-Cheat Eval Set (~200 prompts taxonomy + 10-15 example prompts).
   - `docs/math_verification.md` (R7): CAS symbolic verification oracle pipeline (SymPy/Lean 4/Wolfram).
   - `docs/efficacy_study_protocol.md` (R8): Small-N (30-50 student) SRI Khanmigo style study protocol.
6. **Verification & Low-Bandwidth (R9a, R10, R11)**:
   - R9a: Hard Verification Gates (file-existence check and content-hash verification) added to architecture.md.
   - R10: Offline-first PWA architecture with local caching, 256 kbps bandwidth budget, multi-language/vernacular to V2.
   - R11: Internal Review Process Hardening added to context.md with claim register template (accepted / deferred / rejected).
7. **Document Synchronization (R12)**: All 11 output files updated/created with v2.0 version headers and synchronized cross-references.

## Artifact Index
- `PRD.md` — Product Requirements Document (v2.0)
- `TRD.md` — Technical Requirements Document (v2.0)
- `architecture.md` — System Architecture (v2.0)
- `Roadmap.md` — Implementation Roadmap (v2.0)
- `ToDo.md` — Task List (v2.0)
- `State.md` — System Readiness Index (v2.0)
- `context.md` — Active Context & Decision Log (v2.0)
- `docs/consent_architecture.md` — DPDP Consent Architecture (v2.0)
- `docs/pedagogical_spec.md` — Pedagogical Specification (v2.0)
- `docs/math_verification.md` — Symbolic Math Verification Spec (v2.0)
- `docs/efficacy_study_protocol.md` — Efficacy Study Protocol (v2.0)
