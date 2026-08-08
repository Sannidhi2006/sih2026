# Original User Request

## 2026-08-07T12:40:32Z

You are the Project Orchestrator. Your mission is to execute the comprehensive evaluation of the external architectural review for the Self-Sovereign Socratic Engine and update all project specification documents.

Reference request: c:\Users\Vinyas G M\OneDrive\Desktop\SIH\.agents\ORIGINAL_REQUEST.md
Working directory: c:\Users\Vinyas G M\OneDrive\Desktop\SIH

Key Tasks:
1. Conduct independent 2026 web research and fact-checking for all claims in R1 (RuVector 61µs/GNN, HyperspaceDB, Stwo prover M31/Cairo 1.0, Gitcoin/Human Passport, APAAR/ABC/DigiLocker API Setu, UA-MCTS papers, Agentic BKT 57% accuracy source, W3C VC/Open Badges 3.0 adoption, CVE-2025-29943 StackWarp patch status, LangGraph DeltaChannels, NTKT residual stream probing papers, FHE timeline).
2. Evaluate all 13 proposal categories in R2 against hardened architecture v1.4.0 decisions, rendering clear ADOPT / REJECT / DEFER / MODIFY verdicts with evidence-based reasoning.
3. Update `architecture.md` to v1.5.0 incorporating adopted proposals, updating modified sections, preserving un-superseded content, and adding §15 documenting evaluation results.
4. Synchronize all companion documents: `PRD.md` (v1.4.0), `TRD.md` (v1.4.0), `State.md` (v1.5.0), `context.md` (v1.5.0), and `Roadmap.md` (v1.3.0). Ensure all cross-references match.
5. Create `review_analysis.md` at root containing the complete R1 fact-check table and R2 evaluation verdicts with reasoning.
6. When all work is verified and complete, report victory back to Sentinel so the Victory Auditor can be dispatched.

Establish your working directory at c:\Users\Vinyas G M\OneDrive\Desktop\SIH\.agents\orchestrator and maintain progress in `progress.md` and `plan.md`.

## 2026-08-08T18:10:37Z

Major specification cleanup and de-risking of the Self-Sovereign Socratic Engine & Human Capital Economic Protocol (SIH project). The project has extensive v1.7.0 specs (PRD, TRD, architecture, roadmap, etc.) that are over-engineered with blockchain, unvalidated custom models, and ungrounded claims. This revision grounds the specs in proven technology, removes V1 scope bloat, and adds missing foundational documents (pedagogical spec, consent architecture, efficacy study, math verification).

Working directory: c:\Users\Vinyas G M\OneDrive\Desktop\SIH
Integrity mode: development

## Requirements

### R1. TEE/GPU Architecture De-Risking
Revise the TEE/GPU architecture across PRD.md, TRD.md, and architecture.md to resolve the latency mismatch between AMD SEV-SNP CPU enclaves and the GPU-dependent LLM inference (Qwen2.5-32B). The current specs claim ≤1.0s first-token latency and ≤1.8s turn SLA inside CPU-only TEE enclaves running a 32B parameter model — this is likely infeasible.

The revision must:
- Document NVIDIA H100 Confidential Computing mode as an experimental track for GPU-backed confidential inference.
- For V1, decouple LLM inference from TEE: run inference on standard GPU, use TEE only for proof generation and credential signing.
- Update all latency budgets, component diagrams, and data flow sections to reflect this split.
- Clearly mark GPU-inside-TEE as "V2 / Experimental" wherever it appears.

### R2. Blockchain / Tokenomics Removal to V2 Appendix
Move ALL blockchain, tokenomics, and decentralized compute elements out of the main V1 spec body into a clearly labeled "V2 / Future Work" appendix in each affected document. Elements to relocate:
- SKP token, SKP NFTs, `ISKPTokenomics.sol`, 3.0% buyback/burn
- Cross-chain Employer Escrow Vaults (`EmployerEscrowVault.sol`, Solana `employer_escrow.rs`, Aptos)
- Bittensor Subnet 59 (Agent Arena) and Subnet 42 (Masa)
- Gensyn Verde RepOps Proof-of-Learning
- Learner Data DAO (`ILearnerDataDAO.sol`, dividend calculations)
- Open Campus ID DID federation (`did:polygon`, `did:ocid`, `IOpenCampusDIDRegistry.sol`)
- Human Passport / Gitcoin Sybil resistance gateway
- All Cairo/STARK on-chain verification (keep ZK proofs for local/server-side verification only)

V1 monetization should reference Stripe-only fiat billing. V1 identity should use standard OAuth 2.0 / DigiLocker federation only. Update Roadmap.md phases and ToDo.md task lists to remove or defer these to post-V1.

### R3. Replace HyperspaceDB with Milvus + Hyperbolic Projection Layer
Replace HyperspaceDB/HyEm (a custom, unbuilt vector database) with Milvus as the primary vector store across all specs. Add a thin custom hyperbolic-projection layer (the `Log₀` tangent-space mapping and scalar norm storage from the current Conformal RaBitQ design) as a preprocessing step before Milvus indexing.

Label HyperspaceDB as a "Research Track / V2" item. Keep the mathematical formulations (Poincaré distance, conformal scaling) but clarify they run as a projection layer, not a custom DB engine. Update architecture diagrams, API endpoints, and performance targets accordingly.

### R4. Adopt Validated Knowledge Tracing (pyKT) as Primary Mastery Signal
Replace the current "NTKT supersedes all traditional KT" claim with:
- A validated model from pyKT (BKT, DKT, or AKT) as the **primary** mastery signal, with specific justification for the chosen model.
- Scope NTKT narrowly: it should be used only as a sycophancy/drift detection signal (Sycophantic Drift Score), not as a primary knowledge tracer.
- Remove claims that NTKT "supersedes" DKT/AKT. Instead, position the architecture as: validated KT model for mastery → NTKT for dialogue quality monitoring → Agentic BKT for verification.
- Cite the pyKT benchmark results to justify model selection.

### R5. DPDP-Compliant Consent Architecture (New Standalone Document)
Create a new file `docs/consent_architecture.md` containing:
- Age-gate implementation spec (India's Digital Personal Data Protection Act 2023 requires verifiable parental consent for users under 18).
- Verifiable parental consent flow: how a parent/guardian provides and revokes consent, what data is collected during the flow, and how consent records are stored.
- Data minimization spec for under-18 telemetry: which data fields are collected, which are suppressed, retention periods, and deletion procedures.
- Mapping to DPDP Act sections (Section 9 on children's data, Section 5 on consent).
- Integration points with the existing DigiLocker/APAAR identity flow (APAAR IDs are assigned to school-age students).

### R6. Pedagogical Specification (New Standalone Document)
Create a new file `docs/pedagogical_spec.md` containing:
- **Learner Model**: What state variables represent a learner, how they're initialized, updated, and used. Connect to the POMDP state vector but make it pedagogically grounded (not just a math formulation).
- **Reward Function**: What the RL reward function optimizes for, with explicit tradeoffs (engagement vs. mastery vs. efficiency). Include failure modes of each reward design choice.
- **Zone of Proximal Development (ZPD) Operationalization**: How the system concretely determines ZPD boundaries, selects problems/questions at appropriate difficulty, and adjusts. Reference Vygotsky but operationalize it.
- **Failure-Mode Taxonomy**: Catalog of known failure modes (sycophancy, plateau, frustration loop, gaming, hint dependency, illusion of competence) with detection signals and mitigation strategies.
- **Metacognition Support**: How the system supports learner metacognition (self-assessment calibration, confidence tracking, study strategy recommendations).
- This should be a document a learning scientist can read and critique, not just a math spec.

### R7. Symbolic / Tool-Verified Math Checking Spec (New Standalone Document)
Create a new file `docs/math_verification.md` containing:
- Architecture for symbolic math verification that does NOT rely on the LLM's own correctness judgment for STEM problems.
- Integration of a computer algebra system (e.g., SymPy, Lean 4, or Wolfram Engine) as a verification oracle.
- Pipeline: LLM generates solution → symbolic checker verifies steps → discrepancies flagged for re-evaluation.
- Scope: which math domains are covered (algebra, calculus, linear algebra, discrete math), which are out of scope for V1.
- How this integrates with the Socratic evaluation flow (does the student see the verification? Is it used only for proof generation?).

### R8. Efficacy Study Protocol (New Standalone Document)
Create a new file `docs/efficacy_study_protocol.md` containing:
- A small-N (30-50 student) efficacy study design modeled on SRI International's Khanmigo evaluation methodology.
- Study design: control group (standard instruction) vs. treatment group (Socratic engine), pre/post assessments, domain selection.
- Outcome measures: learning gains, time-on-task, engagement, metacognitive calibration.
- Statistical analysis plan appropriate for small-N (effect sizes, confidence intervals, not just p-values).
- IRB/ethics considerations for involving minors (connects to R5 consent architecture).
- Timeline and resource requirements.

### R9. Verification Gates and Anti-Cheat
Two sub-deliverables:
**R9a. Hard Verification Gates**: Add a verification gate mechanism to the architecture and roadmap: before any process (build step, document generation, test suite) can self-certify "complete," it must pass a file-existence check and content-hash verification against expected outputs. Document this as a section in architecture.md.
**R9b. Anti-Cheat Eval Set**: Design a Khanmigo-style anti-cheat and refusal regression evaluation set of approximately 200 prompts. Document the eval set's taxonomy and structure as a section in the pedagogical spec (R6). Categories should include: direct answer requests, homework completion attempts, exam cheating, prompt injection, jailbreaks, and social engineering. Include 10-15 example prompts with expected model behavior.

### R10. Offline and Low-Bandwidth Support
Add a section to architecture.md and TRD.md specifying:
- Offline-first architecture for the actual DigiLocker-scale target audience (700M+ users, many on 2G/3G connections, low-end Android devices).
- Progressive Web App (PWA) or lightweight native client with local caching of curriculum DAGs and recent conversation state.
- Sync protocol for when connectivity returns.
- Bandwidth budget per session (target: functional on 256 kbps).
- Move vernacular/multi-language support to a "V2 / Future Work" section, noting it as a priority research item.

### R11. Internal Review Process Hardening
Add a section to context.md specifying an internal review process that can **reject and cut claims**, not just fact-check them. Define:
- Review criteria: feasibility, evidence basis, scope appropriateness for V1.
- Escalation process for unresolved disagreements.
- A "claim register" template that tracks each architectural claim, its evidence basis, and its review status (accepted / deferred / rejected).

### R12. Update Roadmap, ToDo, and State Documents
After all other requirements are complete, update Roadmap.md, ToDo.md, and State.md to reflect the revised V2.0 architecture:
- Remove/defer blockchain phases (Phase 6, parts of Phase 5 and 7).
- Add new phases/tasks for: consent architecture implementation, pedagogical spec validation, math verification integration, efficacy study execution, offline support.
- Update the System Readiness Index to reflect actual readiness (many items should drop from "95-98% VERIFIED_HARDENED" since they were never built).
- Update context.md to reflect the new architectural decisions.

## Acceptance Criteria
### Document Completeness
- [ ] All 7 existing files (PRD.md, TRD.md, architecture.md, Roadmap.md, ToDo.md, State.md, context.md) are rewritten in-place with blockchain/tokenomics moved to V2 appendices.
- [ ] 4 new standalone documents exist: `docs/consent_architecture.md`, `docs/pedagogical_spec.md`, `docs/math_verification.md`, `docs/efficacy_study_protocol.md`.
- [ ] No blockchain/tokenomics/decentralized-compute elements remain in the V1 main body of any document (only in clearly marked V2 appendices).

### Technical Accuracy
- [ ] TEE architecture correctly separates GPU inference from TEE proof generation, with NVIDIA H100 CC documented as experimental.
- [ ] All latency budgets in TRD.md and architecture.md are updated to reflect the decoupled architecture (no claims of sub-second LLM inference inside CPU-only TEE).
- [ ] Knowledge tracing section references a specific pyKT model with benchmark citation. NTKT is scoped to sycophancy detection only.
- [ ] HyperspaceDB is replaced with Milvus in all architecture diagrams and specs. Hyperbolic projection layer is documented as a preprocessing step.

### New Document Quality
- [ ] Consent architecture references specific DPDP Act 2023 sections and includes a concrete parental consent flow diagram.
- [ ] Pedagogical spec includes all 5 required sections (learner model, reward function, ZPD, failure taxonomy, metacognition) and is readable by a non-engineer learning scientist.
- [ ] Math verification spec names a specific CAS tool and describes the verification pipeline.
- [ ] Efficacy study protocol includes study design, outcome measures, statistical plan, and ethics section.

### Consistency
- [ ] Roadmap phases are renumbered and realistic (no phases referencing removed V1 features).
- [ ] ToDo task list matches the new roadmap phases.
- [ ] State.md readiness percentages reflect actual implementation status (should be 0% for unbuilt components, not 95-98%).
- [ ] context.md architectural decisions list is updated to match the new architecture.

### Verification Gate
- [ ] A file-existence check confirms all 11 expected output files exist at their specified paths.
- [ ] Each rewritten file contains a version header indicating "v2.0" or later.
- [ ] No V2-appendix content appears in V1 main body sections (grep verification for key terms: "SKP", "Bittensor", "Gensyn", "Learner Data DAO", "EmployerEscrow", "did:polygon", "did:ocid", "Human Passport").
