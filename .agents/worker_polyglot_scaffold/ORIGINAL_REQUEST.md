## 2026-08-18T05:24:35Z
You are worker_polyglot_scaffold.
Your working directory is c:\Users\Vinyas G M\OneDrive\Desktop\SIH\.agents\worker_polyglot_scaffold.
Workspace root: c:\Users\Vinyas G M\OneDrive\Desktop\SIH.

MANDATORY INTEGRITY WARNING:
DO NOT CHEAT. All implementations must be genuine. DO NOT hardcode test results, create dummy/facade implementations, or circumvent the intended task. A Forensic Auditor will independently verify your work. Integrity violations WILL be detected and your work WILL be rejected.

Mission: Scaffold all polyglot monorepo directories, package manifests, and code stubs for TASK-001.

Refer to blueprints:
- c:\Users\Vinyas G M\OneDrive\Desktop\SIH\.agents\explorer_layout_m1\analysis.md
- c:\Users\Vinyas G M\OneDrive\Desktop\SIH\.agents\explorer_toolchain_m1\analysis.md

Tasks:
1. Rust Workspace:
   - Create root `Cargo.toml`:
     [workspace]
     resolver = "2"
     members = ["crates/stwo_host_verifier"]
   - Create `crates/stwo_host_verifier/Cargo.toml` with package metadata (name = "stwo_host_verifier", version = "0.1.0", edition = "2021", serde = "1.0", sha2 = "0.10").
   - Create `crates/stwo_host_verifier/src/lib.rs` implementing `StwoM31ProofPackage`, `verify_stwo_m31_proof`, `HardVerificationGate`, and `UAMCTSNode` struct layouts matching TRD.md and architecture.md specifications.

2. Cairo 1.0 Packages:
   - Create `contracts/Scarb.toml` and `cairo/Scarb.toml` (package name = "demonstrated_competence", version = "0.1.0", edition = "2024_07", dependencies starknet = ">=2.0.0").
   - Create `contracts/src/lib.cairo` and `cairo/src/lib.cairo` (implementing `IStwoM31DemonstratedCompetenceVerifier` trait, `DemonstratedCompetenceWitness`, event `DemonstratedCompetenceEvaluated`, and functions with explicit felt boolean constraints `assert witness.correct_i * (1 - witness.correct_i) == 0`).
   - Create `contracts/src/demonstrated_competence.cairo`.

3. Python Package Stubs & Root Config:
   - Create root `pyproject.toml` configuring setuptools/packages.
   - Create `__init__.py` files for all Python directories under `src/`:
     - `src/__init__.py`
     - `src/api/__init__.py`, `src/api/routes/__init__.py`
     - `src/engines/__init__.py`
     - `src/schemas/__init__.py`
     - `src/telemetry/__init__.py`
     - `src/hyperbolic/__init__.py` (and `adapter.py` stub)
     - `src/tracing/__init__.py` (and `tracer.py` stub)
     - `src/verification/__init__.py` (and `gate.py` stub)
     - `src/consent/__init__.py` (and `engine.py` stub)
     - `src/credentials/__init__.py` (and `models.py` stub)
     - `src/core/__init__.py`
     - `src/db/__init__.py`

4. Terraform Infrastructure:
   - Create `infra/terraform/` directory structure with:
     - `modules/gpu_pools/` (`main.tf`, `variables.tf`, `outputs.tf`)
     - `modules/confidential_space/` (`main.tf`, `variables.tf`, `outputs.tf` - with AMD SEV-SNP, SMT=0 `threads_per_core = 1`, and CET shadow stacks)
     - `modules/milvus_cluster/` (`main.tf`, `variables.tf`, `outputs.tf`)
     - `modules/event_streaming/` (`main.tf`, `variables.tf`, `outputs.tf`)
     - `modules/networking/` (`main.tf`, `variables.tf`, `outputs.tf`)
     - `environments/dev/` (`main.tf`, `variables.tf`, `outputs.tf`)
     - `environments/prod/` (`main.tf`, `variables.tf`, `outputs.tf`)
     - Root `infra/terraform/main.tf`, `variables.tf`, `outputs.tf`

5. Verify your changes:
   - Run `cargo metadata --no-deps` if cargo is available.
   - Run `scarb metadata --no-deps` if scarb is available.
   - Test python package imports.

Write a complete handoff report to `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\.agents\worker_polyglot_scaffold\handoff.md` and send a message back when complete.
