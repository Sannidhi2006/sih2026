# Handoff Report: Toolchain Compatibility, Package Manifests & Scaffold Verification (TASK-001)

**Agent ID**: `explorer_toolchain_m1`  
**Recipient**: `orchestrator` / `implementer`  
**Date**: 2026-08-18  
**Task**: TASK-001 — Scaffold `src/` directory layout with Rust, Cairo 1.0, and Python package stubs  
**Handoff Type**: Hard (Complete Investigation)

---

## 1. Observation

1. **Repository Layout**:
   - The workspace root `c:\Users\Vinyas G M\OneDrive\Desktop\SIH` currently contains:
     - Specifications: `architecture.md`, `TRD.md`, `Roadmap.md`, `ToDo.md`, `State.md`, `PRD.md`.
     - Code: `src/` contains `api/`, `engines/`, `schemas/`, `telemetry/`, and frontend PWA TypeScript modules (`components/`, `services/`, `store/`, `types/`).
     - Tests & Scripts: `tests/` contains `test_mcts_empirical_gate.py` and `test_mcts_stress_adversarial.py`; `scripts/` contains `benchmark_mcts.py`, `test_terminology_suite.py`, and `verify_terminology_invariants.py`.
   - **Missing Directories / Files for TASK-001**:
     - Rust: Neither root `Cargo.toml` nor `crates/` directory exists.
     - Cairo: Neither `cairo/` directory nor `cairo/Scarb.toml` exists.
     - Python: Submodules `src/hyperbolic/`, `src/tracing/`, `src/verification/`, `src/consent/`, `src/credentials/` and root `pyproject.toml` do not yet exist.
     - Verifier: `scripts/verify_scaffold.py` does not yet exist.

2. **Architectural & Specification Alignment**:
   - `TRD.md` lines 278–306 specifies the Rust Host Verifier interface:
     ```rust
     pub struct StwoM31ProofPackage {
         pub skill_node_id: [u8; 32],
         pub learner_pubkey: [u8; 32],
         pub demonstrated_score: u32,
         pub evidence_vector_mask: u32,
         pub assessment_condition_hash: [u8; 32],
         pub tee_attestation_hash: [u8; 32],
         pub proof_bytes: Vec<u8>,
     }
     pub fn verify_stwo_m31_proof(...) -> Result<bool, String>
     ```
   - `architecture.md` lines 240–274 defines `HardVerificationGate` struct and two-phase verification logic.
   - `architecture.md` lines 357–365 defines `UAMCTSNode` lock-free node pointer layout.
   - `Roadmap.md` lines 127–128 (D1.3) & `ToDo.md` lines 43–48 (Task 1.3) mandate Cairo 1.0 AIR contracts over Stwo Mersenne 31 field ($p = 2^{31} - 1$) with felt boolean range assertions `assert witness.correct_i * (1 - witness.correct_i) == 0`.
   - `TRD.md` lines 310–339 defines `SocraticDialogueState` and related engine interfaces.

---

## 2. Logic Chain

1. **Rust Workspace Design**:
   - *Observation*: The system requires high-performance verification logic (`StwoM31ProofPackage`, `HardVerificationGate`, `UAMCTSNode`) in SEV-SNP enclaves.
   - *Inference*: A root virtual workspace `Cargo.toml` with `resolver = "2"` and members `["crates/stwo_host_verifier"]` allows clean multi-crate expansion while keeping dependency versions centralized.
   - *Validation*: `cargo metadata --no-deps` requires no external internet downloads, enabling strict offline and CODE_ONLY compliance while validating workspace syntax and crate member resolution.

2. **Cairo 1.0 Scarb Manifest Design**:
   - *Observation*: Cairo 1.0 circuits are built for Stwo M31 circle STARK proving with boolean range checks.
   - *Inference*: A dedicated `cairo/` directory with `cairo/Scarb.toml` (package `stwo_circuits`, edition `2024_07`, version `0.1.0`) and `cairo/src/lib.cairo` isolates Cairo compiler assets from Rust/Python packages while allowing standard Scarb tooling.
   - *Validation*: `scarb metadata --no-deps` parses the package manifest deterministically without fetching remote dependencies.

3. **Python Modular Architecture & Package Root**:
   - *Observation*: Existing `src/` modules import via `from src.engines import ...` and `from src.schemas import ...`.
   - *Inference*: Adding `pyproject.toml` with `setuptools.packages.find` and `src*` inclusion guarantees standard Python discovery for pytest and unittests. Creating the missing Phase 1–8 domain submodules (`hyperbolic`, `tracing`, `verification`, `consent`, `credentials`) with explicit `__all__` exports guarantees modular cohesion and prevents circular import errors.

4. **Programmatic Verification Gate (`scripts/verify_scaffold.py`)**:
   - *Observation*: Process integrity requires hard, deterministic gates rather than manual checks.
   - *Inference*: Designing `scripts/verify_scaffold.py` to assert directory hierarchy, file presence, minimum byte sizes, TOML manifest syntax (`tomllib`), CLI execution (`cargo metadata` & `scarb metadata` when installed), and dynamic Python package imports provides an automated pass/fail gate for TASK-001.

---

## 3. Caveats

- **External CLI Toolchain Availability**: In sandboxed or resource-constrained offline environments, `cargo` and `scarb` CLI binaries might not be present in `PATH`. Therefore, `scripts/verify_scaffold.py` is architected with dual-layer validation: it strictly parses and validates TOML structures via Python's built-in `tomllib`, and invokes `cargo metadata --no-deps` / `scarb metadata --no-deps` if and only if the executables are found.
- **Python Version**: `tomllib` is built-in in Python 3.11+. A fallback import for `tomli` is included for Python 3.10 environments.
- **Scope Restriction**: As an explorer in read-only mode, no files outside `.agents/explorer_toolchain_m1` have been modified. All proposed file specifications are documented in `analysis.md` and this handoff.

---

## 4. Conclusion

The manifest specifications, directory layouts, and verification designs for TASK-001 are fully specified and validated against the repository's architectural baselines. The implementer agent can proceed immediately to create:
1. `Cargo.toml` & `crates/stwo_host_verifier/` (`Cargo.toml`, `src/lib.rs`).
2. `cairo/` (`Scarb.toml`, `src/lib.cairo`).
3. `pyproject.toml` & Python package stubs (`src/hyperbolic/`, `src/tracing/`, `src/verification/`, `src/consent/`, `src/credentials/`).
4. `scripts/verify_scaffold.py`.

---

## 5. Verification Method

Once the implementer creates the scaffold files, the implementation can be independently verified using the following commands:

1. **Run Programmatic Scaffold Verification Gate**:
   ```bash
   python scripts/verify_scaffold.py
   ```
   *Expected Result*: Exit code 0, all directory/file/manifest/import assertions pass.

2. **Verify Python Unit Tests**:
   ```bash
   python -m unittest discover -s tests -p "test_*.py"
   ```
   *Expected Result*: All existing tests run and pass without import errors.

3. **Verify Rust Metadata (if `cargo` is installed)**:
   ```bash
   cargo metadata --no-deps --format-version 1
   ```
   *Expected Result*: Exit code 0, outputs valid workspace metadata JSON.

4. **Verify Scarb Metadata (if `scarb` is installed)**:
   ```bash
   cd cairo && scarb metadata --no-deps --format-version 1
   ```
   *Expected Result*: Exit code 0, outputs valid Cairo package metadata JSON.
