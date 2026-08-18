# Handoff Report: Polyglot Monorepo Directory Layout Investigation (TASK-001)

**Agent**: `explorer_layout_m1`  
**Working Directory**: `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\.agents\explorer_layout_m1`  
**Target Milestone**: Phase 1 Sprint 1 TASK-001 (Monorepo Directory Layout)  
**Date**: 2026-08-18  

---

## 1. Observation

1. **Existing Filesystem State**:
   - `list_dir` on workspace root revealed `src/`, `scripts/`, `tests/`, `docs/`, `PRD.md`, `TRD.md`, `architecture.md`, `Roadmap.md`, `ToDo.md`, `State.md`, `context.md`, `idea.md`, `validation_report.md`.
   - `find_by_name` for extensions `rs`, `cairo`, `tf`, `toml` confirmed that **zero Rust (`.rs`), Cairo (`.cairo`), Terraform (`.tf`), `Cargo.toml`, or `Scarb.toml` files currently exist** in the repository.
   - `src/` currently contains:
     - `src/api/routes/reflection.py` (FastAPI route handlers for Timed-Feynman reflection)
     - `src/components/feynman/` (React UI components for Timed-Feynman)
     - `src/engines/poti_evaluator.py` & `src/engines/retention_decay.py`
     - `src/schemas/feynman.py`
     - `src/services/feynmanApi.ts` & `src/store/feynmanStore.ts` & `src/types/feynman.ts`
     - `src/telemetry/event_logger.py` & `src/telemetry/events.py`
   - `tests/` currently contains:
     - `tests/test_mcts_empirical_gate.py`
     - `tests/test_mcts_stress_adversarial.py`
   - `scripts/` contains:
     - `scripts/benchmark_mcts.py`
     - `scripts/benchmark_results.json`
     - `scripts/test_terminology_suite.py`
     - `scripts/verify_terminology_invariants.py`

2. **Architectural & Technical Requirements**:
   - `architecture.md` (Lines 8–12, 20–25, 239–274, 356–366, 528–543) specifies:
     - Hard verification gates in Rust (`HardVerificationGate` with file existence & SHA-256 / BLAKE3 check).
     - Lock-Free Async UA-MCTS in Rust (`UAMCTSNode` with `AtomicU32`, `AtomicF64`, `AtomicPtr<UAMCTSNode>`, atomic `CAS`).
     - Stwo M31 Circle STARK Prover in Cairo 1.0 (`IStwoM31DemonstratedCompetenceVerifier` in `demonstrated_competence.cairo`).
     - Origin Tangent Space Hyperbolic Mapping $\text{Log}_0(u) = \text{artanh}(\|u\|) \frac{u}{\|u\|}$ with $f64$ Poincaré distance reconstruction.
     - Single Adaptive PWA serving Mobile Lite ($\le 150\text{ KB}$) and Desktop Studio ($\sim 1.2\text{ MB}$) over 256 kbps envelope.
   - `TRD.md` (Lines 278–306, 310–339) specifies:
     - Rust Stwo M31 Host Verifier SDK (`StwoM31ProofPackage`, `verify_stwo_m31_proof`).
     - Python LangGraph `SocraticDialogueState` TypedDict with `typing.Annotated[Sequence[BaseMessage], add_messages]`.
   - `PRD.md` (Lines 116–200) specifies:
     - Features F1 through F17 spanning Decoupled TEE/GPU, Multi-Agent LangGraph, Milvus + $\text{Log}_0$ adapter, pyKT (BKT/DKT/AKT) 7 Evidence Vectors, Lobotomized Turing Novice, Timed-Feynman Mode, DigiLocker API Setu HMAC-SHA256 callbacks, DPDP Act 2023 consent, CAS Symbolic Math verification, and Employer Semantic Capability Query API.
   - `Roadmap.md` (Lines 205–216) and `ToDo.md` (Lines 208–216) define:
     - Sprint 1 P0 Task `TASK-001`: "Scaffold `src/` directory layout with Rust, Cairo 1.0, and Python package stubs".
     - Task `TASK-002`: "Author Terraform modules for GPU pools & GCP Confidential Space".
     - Task `TASK-003`: "Deploy Milvus vector database Docker container & author Python `Log₀` tangent mapping adapter".
     - Task `TASK-004`: "Setup StarkWare Stwo M31 CLI and build test Cairo 1.0 AIR felt boolean circuit".
   - `scripts/verify_terminology_invariants.py` enforces:
     - Zero occurrences of prohibited terms: *"proof of knowledge"*, *"proof of competence"*, *"certificate wallet"*, `"MASTERED"`.
     - 100% adherence to **Demonstrated Competence** (*"Evidence that the learner successfully demonstrated defined capabilities under the stated assessment conditions"*) and **Living Evidence Graph** (Skill Vault).

---

## 2. Logic Chain

1. **Polyglot Monorepo Organization**:
   - The project spans 4 distinct core languages/toolchains: Python (FastAPI/LangGraph), Rust (Cargo workspace), Cairo 1.0 (Scarb package), and Terraform (HCL modules), alongside frontend TypeScript (Vite/React PWA).
   - Standard language tooling expects clean separation:
     - Rust tooling (`cargo`) requires a workspace manifest (`Cargo.toml`) at repository root or dedicated sub-workspace containing individual crates in `crates/`.
     - Cairo tooling (`scarb`) expects a `Scarb.toml` root in `contracts/` with `src/lib.cairo` and Cairo contract files.
     - Terraform expects modular directories (`infra/terraform/modules/` and `infra/terraform/environments/`).
     - Python expects importable modules under `src/` (with `__init__.py` files) and tests under `tests/`.
     - Frontend TypeScript PWA is co-located in `src/components/`, `src/services/`, `src/store/`, `src/types/`, and `src/workers/` with root `package.json`, `tsconfig.json`, and `vite.config.ts`.

2. **Component Mapping to Architectural Requirements**:
   - **Rust Crates (`crates/`)**:
     - `crates/stwo_host_verifier`: Directly fulfills TRD Section 3.1 & Roadmap D1.3 for AMD SEV-SNP enclave proof verification.
     - `crates/zkp_attestation`: Fulfills Architecture Section 1.4 & Roadmap D1.4 for TPM 2.0 PCR attestation, AMD SEV-SNP quote parsing, and Poseidon hashing.
     - `crates/uamcts`: Fulfills Architecture Section 5.3 & PRD F2.3 for atomic CAS lock-free trajectory planning ($\text{Depth} \le 2, \text{Width} \le 2, T \le 230\text{ms}$).
     - `crates/hyperbolic_math`: Fulfills Architecture Section 2.2 & TRD Section 2.3 for $\text{Log}_0$ projection, $\text{Exp}_0$ mapping, and $f64$ Poincaré distance calculation.
     - `crates/verification_gate`: Fulfills Architecture Section 3.1 & Roadmap D8.2 for two-phase Hard Verification Gates.
   - **Cairo 1.0 Contracts (`contracts/`)**:
     - `contracts/src/demonstrated_competence.cairo`: Implements `IStwoM31DemonstratedCompetenceVerifier` (Architecture A3.2) with strict felt boolean assertions (`assert witness.correct_i * (1 - witness.correct_i) == 0`).
     - `contracts/src/competence_verifier.cairo`: Implements 7 Evidence Vector evaluation constraints.
     - `contracts/src/evidence_chain.cairo`: Implements cryptographic evidence chaining.
     - `contracts/src/types.cairo`: Implements Cairo structs.
   - **Terraform Infrastructure (`infra/terraform/`)**:
     - `modules/gpu_pools`: GCP GPU VM pools (A100/H100/L4) for vLLM / SGLang inference.
     - `modules/confidential_space`: GCP AMD SEV-SNP Confidential Space VMs (`n2d-standard-8` 32GB) with `threads_per_core = 1` (`SMT = 0`) for StackWarp mitigation and CET shadow stacks.
     - `modules/milvus_cluster`: Milvus HNSW vector database infrastructure.
     - `modules/event_streaming`: Redpanda C++ Kafka event bus.
     - `modules/networking`: VPC, subnets, mTLS security groups, Cloud Load Balancer.
     - `environments/dev` and `environments/prod`: Multi-environment deployment root configurations.
   - **Python Backend (`src/`)**:
     - `src/api/routes/`: `reflection.py`, `socratic.py`, `competence.py`, `digilocker.py`, `consent.py`, `employer.py`, `math_verification.py`, `health.py`.
     - `src/engines/`: `poti_evaluator.py`, `retention_decay.py`, `pykt_engine.py`, `socratic_agent.py`, `turing_novice.py`, `uamcts_planner.py`, `hyperbolic_adapter.py`, `math_cas_oracle.py`, `consent_engine.py`, `red_team.py`, `evidence_graph.py`.
     - `src/schemas/`: `feynman.py`, `dialogue.py`, `competence.py`, `sync.py`, `consent.py`, `credentials.py`, `employer.py`.
     - `src/telemetry/`: `event_logger.py`, `events.py`, `redpanda_producer.py`, `metrics.py`.
     - `src/core/`: `config.py`, `constants.py`, `security.py`.
     - `src/db/`: `milvus_client.py`, `pgvector_client.py`, `redis_checkpointer.py`.

---

## 3. Caveats

1. **Hardware-Specific Tooling in Development**: Stwo prover acceleration uses AVX-512 SIMD instructions; fallback implementations in scalar Rust must be maintained for developer workstations lacking AVX-512 extensions.
2. **Network Mode Constraint**: We are operating in `CODE_ONLY` network mode, so no external package downloads (`cargo install`, `pip install`, `scarb`) can be performed directly during analysis turns; scaffolded files are self-contained stubs.
3. **No Unrequested Implementations**: This investigation report provides complete directory layout structures, module signatures, and dependency manifests without writing production source code directly into `src/`, `crates/`, `contracts/`, or `infra/` (which is the responsibility of Implementer agents in TASK-001).

---

## 4. Conclusion

The exact polyglot directory layout for TASK-001 has been completely determined and documented in `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\.agents\explorer_layout_m1\analysis.md`. The design cleanly decouples:
1. **Python** under `src/` (api, engines, schemas, telemetry, core, db) with tests in `tests/`.
2. **Rust** under `crates/` (5 workspace crates: `stwo_host_verifier`, `zkp_attestation`, `uamcts`, `hyperbolic_math`, `verification_gate`) with root `Cargo.toml`.
3. **Cairo 1.0** under `contracts/` (`Scarb.toml`, `src/lib.cairo`, `src/demonstrated_competence.cairo`, `src/competence_verifier.cairo`, `src/evidence_chain.cairo`, `src/types.cairo`, `tests/`).
4. **Terraform** under `infra/terraform/` (5 reusable modules: `gpu_pools`, `confidential_space`, `milvus_cluster`, `event_streaming`, `networking`, and 2 environments: `dev`, `prod`).
5. **Adaptive PWA** under `src/components/`, `src/services/`, `src/store/`, `src/types/`, `src/workers/` with root `package.json`, `tsconfig.json`, `vite.config.ts`.
6. **Task Automation & CI/CD** via root `Makefile` and `.github/workflows/ci.yml`.

All terminology strictly adheres to the **Living Evidence Graph** and **Demonstrated Competence** invariants.

---

## 5. Verification Method

To independently verify this layout once implemented by Implementers:
1. **Terminology Invariants**:
   ```powershell
   python scripts/verify_terminology_invariants.py
   ```
   *Expected*: 0 prohibited matches ("proof of knowledge", "proof of competence", "certificate wallet", "MASTERED").
2. **Python Test Suite**:
   ```powershell
   pytest tests/ -v
   ```
3. **Rust Workspace Compilation & Test Suite**:
   ```powershell
   cargo check --workspace
   cargo test --workspace
   ```
4. **Cairo 1.0 Contract Build & Test**:
   ```powershell
   cd contracts; scarb build; scarb test
   ```
5. **Terraform Syntax & Validation**:
   ```powershell
   cd infra/terraform/environments/dev; terraform validate
   cd infra/terraform/environments/prod; terraform validate
   ```
6. **Hard Verification Gate Verification**:
   ```powershell
   python scripts/verify_files_exist.py
   python scripts/verify_content_hashes.py
   ```
