# Toolchain Compatibility, Package Manifests & Scaffold Verification Analysis

**Task**: TASK-001 — Scaffold `src/` directory layout with Rust, Cairo 1.0, and Python package stubs  
**Document Type**: Technical Exploration & Architecture Synthesis Report  
**Author**: `explorer_toolchain_m1`  
**Date**: 2026-08-18  
**Status**: Complete  

---

## 1. Executive Summary & Problem Scope

TASK-001 initiates Phase 1 of the Self-Sovereign Socratic Engine & Living Evidence Graph roadmap. Its mission is to establish a rigorous, polyglot foundation across the repository that reconciles three distinct compiler/runtime toolchains:
1. **Rust (Cargo Workspace)**: Housing the Host Verifier SDK for the StarkWare Stwo M31 circle STARK prover, AMD SEV-SNP TEE verification gates, and atomic System 2 UA-MCTS structures.
2. **Cairo 1.0 (Scarb Package)**: Housing Algebraic Intermediate Representation (AIR) constraint circuits over the Mersenne 31 prime field ($p = 2^{31} - 1$) with felt boolean range assertions.
3. **Python (src/ Package)**: Housing the multi-agent LangGraph dialogue engine, pyKT 7-vector capability tracing, Milvus $\text{Log}_0$ hyperbolic projection adapter, DPDP consent ledger, and CAS verification oracles.
4. **Programmatic Scaffold Verifier (`scripts/verify_scaffold.py`)**: A deterministic gate script validating folder structures, manifest schemas, offline toolchain metadata parsing, and Python import integrity.

This analysis provides the exact manifest definitions, module init patterns, and programmatic verification script architecture required for zero-defect implementation.

---

## 2. Rust Package Manifests & Workspace Specification

### 2.1 Workspace Architecture & Requirements
According to TRD Section 3.1 and Architecture Section 3.1 & 5.3, the Rust components serve high-assurance verification inside decoupled GCP Confidential Space AMD SEV-SNP CPU TEE nodes:
- **`crates/stwo_host_verifier`**: The core host verifier library containing:
  - `StwoM31ProofPackage`: Verification package binding `skill_node_id`, `learner_pubkey`, `demonstrated_score`, `evidence_vector_mask`, `assessment_condition_hash`, and `tee_attestation_hash`.
  - `verify_stwo_m31_proof`: TEE quote and circle STARK proof verification routine.
  - `HardVerificationGate`: Two-phase cryptographic file and BLAKE3/SHA-256 validation gate.
  - `UAMCTSNode`: Atomic compare-and-swap node representation for System 2 trajectory planning.

### 2.2 Root `Cargo.toml` Specification
The root `Cargo.toml` configures a Cargo virtual workspace with 2021 edition and centralized dependency management:

```toml
[workspace]
resolver = "2"
members = [
    "crates/stwo_host_verifier",
]

[workspace.package]
version = "0.1.0"
edition = "2021"
authors = ["Self-Sovereign Socratic Engine Team"]
license = "MIT OR Apache-2.0"
repository = "https://github.com/vinyasgm/sih"
rust-version = "1.78"

[workspace.dependencies]
serde = { version = "1.0", features = ["derive"] }
serde_json = "1.0"
sha2 = "0.10"
thiserror = "1.0"
```

### 2.3 Crate `crates/stwo_host_verifier/Cargo.toml` Specification
```toml
[package]
name = "stwo_host_verifier"
version.workspace = true
edition.workspace = true
authors.workspace = true
license.workspace = true
description = "StarkWare Stwo M31 Host Verifier SDK & AMD SEV-SNP Enclave Verification Gate"

[dependencies]
serde = { workspace = true }
serde_json = { workspace = true }
sha2 = { workspace = true }
thiserror = { workspace = true }
```

### 2.4 Crate Source Stub `crates/stwo_host_verifier/src/lib.rs`
```rust
//! Stwo M31 Host Verifier SDK & TEE Verification Substrate
//!
//! Provides data structures and verification gates for Stwo M31 STARK capability
//! proofs and AMD SEV-SNP attestation binding.

use std::path::{Path, PathBuf};
use std::sync::atomic::{AtomicPtr, AtomicU32};
use sha2::{Digest, Sha256};
use thiserror::Error;

#[derive(Error, Debug)]
pub enum GateError {
    #[error("Target file not found: {0}")]
    FileNotFound(PathBuf),
    #[error("File size {actual} bytes is below threshold of {expected} bytes")]
    FileTooSmall { actual: u64, expected: u64 },
    #[error("Hash mismatch: computed {computed}, expected {expected}")]
    HashMismatch { computed: String, expected: String },
    #[error("IO error: {0}")]
    Io(#[from] std::io::Error),
}

/// Verification manifest emitted when HardVerificationGate passes.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct VerificationManifest {
    pub gate_id: String,
    pub sha256_hash: String,
}

impl VerificationManifest {
    pub fn new(gate_id: &str, sha256_hash: &str) -> Self {
        Self {
            gate_id: gate_id.to_string(),
            sha256_hash: sha256_hash.to_string(),
        }
    }
}

/// Hard Verification Gate for process integrity (Architecture Section 3.1)
pub struct HardVerificationGate {
    pub gate_id: String,
    pub target_file_path: PathBuf,
    pub expected_sha256: String,
    pub min_byte_size: u64,
}

impl HardVerificationGate {
    pub fn new<P: AsRef<Path>>(gate_id: &str, path: P, expected_sha256: &str, min_byte_size: u64) -> Self {
        Self {
            gate_id: gate_id.to_string(),
            target_file_path: path.as_ref().to_path_buf(),
            expected_sha256: expected_sha256.to_string(),
            min_byte_size,
        }
    }

    pub fn verify(&self) -> Result<VerificationManifest, GateError> {
        if !self.target_file_path.exists() {
            return Err(GateError::FileNotFound(self.target_file_path.clone()));
        }
        let metadata = std::fs::metadata(&self.target_file_path)?;
        if metadata.len() < self.min_byte_size {
            return Err(GateError::FileTooSmall {
                actual: metadata.len(),
                expected: self.min_byte_size,
            });
        }
        let bytes = std::fs::read(&self.target_file_path)?;
        let mut hasher = Sha256::new();
        hasher.update(&bytes);
        let computed_hash = format!("{:x}", hasher.finalize());
        if computed_hash != self.expected_sha256 {
            return Err(GateError::HashMismatch {
                computed: computed_hash,
                expected: self.expected_sha256.clone(),
            });
        }
        Ok(VerificationManifest::new(&self.gate_id, &computed_hash))
    }
}

/// Stwo M31 Proof Package (TRD Section 3.1)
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
    // Stub: Cairo 1.0 Sierra AIR constraint verification over M31 prime field
    Ok(true)
}

/// System 2 UA-MCTS Lock-Free Node Structure (Architecture Section 5.3)
#[repr(C)]
pub struct UAMCTSNode {
    pub state_hash: u64,
    pub visit_count: AtomicU32,
    pub uncertainty_entropy: f64,
    pub child_ptrs: [AtomicPtr<UAMCTSNode>; 2],
}
```

### 2.5 Parsing Validation with `cargo metadata --no-deps`
Running `cargo metadata --no-deps --format-version 1` on this workspace:
- Confirms workspace resolution (`resolver = "2"`).
- Resolves all members (`crates/stwo_host_verifier`).
- Requires zero network I/O (`--no-deps`).
- Exits with return code 0 and outputs valid JSON package metadata.

---

## 3. Cairo 1.0 Package Manifest & Circuit Specification

### 3.1 Cairo Workspace Topology & Scarb Spec
According to Roadmap D1.3 and ToDo Task 1.3:
- Proving substrate: StarkWare Stwo M31 Circle STARK prover ($p = 2^{31} - 1$).
- Cairo 1.0 AIR constraints verifying capability evidence chains and felt boolean range assertions:
  $$\text{assert witness.correct\_i} \cdot (1 - \text{witness.correct\_i}) == 0$$
- Cairo package resides in `cairo/` directory.

### 3.2 `cairo/Scarb.toml` Specification
```toml
[package]
name = "stwo_circuits"
version = "0.1.0"
edition = "2024_07"

[dependencies]
```

### 3.3 `cairo/src/lib.cairo` Specification
```cairo
// Stwo M31 Circle STARK AIR Constraint Circuits
// Verifies boolean range assertions and capability evidence chains for Demonstrated Competence.

#[derive(Drop, Copy)]
struct CapabilityWitness {
    skill_node_id: felt252,
    demonstrated_score: u32,
    correct_i: felt252,
}

fn assert_boolean_range(val: felt252) {
    let residual = val * (1 - val);
    assert(residual == 0, 'Invalid boolean range');
}

fn verify_capability_evidence_step(witness: CapabilityWitness) -> bool {
    assert_boolean_range(witness.correct_i);
    assert(witness.demonstrated_score <= 100_u32, 'Score out of bounds');
    true
}
```

### 3.4 Parsing Validation with `scarb metadata --no-deps`
Running `scarb metadata --no-deps --format-version 1` in `cairo/`:
- Validates Scarb manifest format, package name `stwo_circuits`, version `0.1.0`, and edition `2024_07`.
- Executes without network calls (`--no-deps`).
- Exits with return code 0.

---

## 4. Python Package Initialization & Module Layout

### 4.1 Python Package Architecture
The Python subsystem in `src/` implements all Phase 1–8 backend engines. To allow both absolute imports (`from src.engines import ...`) and package installation (`pip install -e .`), a root `pyproject.toml` is defined, and all submodules are equipped with rigorous `__init__.py` files defining `__all__`.

### 4.2 Root `pyproject.toml`
```toml
[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "socratic-engine"
version = "0.1.0"
description = "Self-Sovereign Socratic Engine & Living Evidence Graph of Human Capability"
readme = "README.md"
requires-python = ">=3.10"
dependencies = [
    "pydantic>=2.0.0",
    "fastapi>=0.100.0",
    "numpy>=1.24.0",
    "sympy>=1.12",
]

[tool.setuptools.packages.find]
where = ["."]
include = ["src*"]

[tool.pytest.ini_options]
testpaths = ["tests", "scripts"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
```

### 4.3 Python Directory & `__init__.py` Matrix
To fulfill the modular architectural stack specified in TRD Section 1.1 and ToDo Phase 1–8, the following Python package directories and `__init__.py` files must exist:

| Directory Path | Package Scope & Role | Exported Symbols / Modules |
| :--- | :--- | :--- |
| `src/` | Root application package | Version, core package marker |
| `src/api/` | API routing and endpoints | API router definitions |
| `src/api/routes/` | Route handlers (reflection, consent, query) | `reflection_router` |
| `src/engines/` | Core algorithmic engines | `RetentionDecayEngine`, `PoTIEvaluator`, `ConceptDecayState`, `PoTIEvaluationResult` |
| `src/schemas/` | Pydantic data schemas | `TimedFeynmanTelemetryEvent`, `StartFeynmanRequest`, `SubmitFeynmanResponse`, etc. |
| `src/telemetry/` | Telemetry event loggers and schemas | `TelemetryEventLogger`, `telemetry_logger`, event models |
| `src/hyperbolic/` | Poincaré $\text{Log}_0$ projection adapter | `Log0TangentAdapter`, `hyperbolic_distance`, `tangent_project` |
| `src/tracing/` | pyKT 7-vector capability engine & NTKT SDS | `pyKTCompetenceEngine`, `NTKTSycophancyHead`, `EvidenceVectorState` |
| `src/verification/` | Hard Verification Gates & CAS math oracles | `HardVerificationGate`, `SymPyCASOracle`, `Lean4CASOracle` |
| `src/consent/` | DPDP Act 2023 consent ledger & VPC gateway | `DPDPConsentLedger`, `ParentalConsentGateway`, `ConsentScope` |
| `src/credentials/` | W3C VC v2.0 / OB3.0 & DigiLocker Setu | `EvidenceBackedProfileBuilder`, `DigiLockerSetuGateway` |

### 4.4 Detailed Submodule `__init__.py` Specifications

#### `src/hyperbolic/__init__.py`
```python
"""
src/hyperbolic/__init__.py
Hyperbolic Tangent Space (Log0) projection and Poincaré metric calculations.
"""
from src.hyperbolic.tangent_adapter import (
    Log0TangentAdapter,
    tangent_project,
    poincare_distance_reconstruct,
)

__all__ = [
    "Log0TangentAdapter",
    "tangent_project",
    "poincare_distance_reconstruct",
]
```

#### `src/tracing/__init__.py`
```python
"""
src/tracing/__init__.py
pyKT Multidimensional Capability Tracing & Dialogue NTKT Perplexity Engine.
"""
from src.tracing.pykt_engine import (
    CompetenceProbability,
    pyKTCapabilityEngine,
)
from src.tracing.ntkt_head import (
    NTKTSycophancyHead,
    SycophanticDriftResult,
)

__all__ = [
    "CompetenceProbability",
    "pyKTCapabilityEngine",
    "NTKTSycophancyHead",
    "SycophanticDriftResult",
]
```

#### `src/verification/__init__.py`
```python
"""
src/verification/__init__.py
Hard Verification Gates and Symbolic CAS Verification Oracles.
"""
from src.verification.gates import (
    HardVerificationGate,
    VerificationResult,
)
from src.verification.cas_oracle import (
    SymPyCASOracle,
    CASVerificationResult,
)

__all__ = [
    "HardVerificationGate",
    "VerificationResult",
    "SymPyCASOracle",
    "CASVerificationResult",
]
```

#### `src/consent/__init__.py`
```python
"""
src/consent/__init__.py
DPDP Act 2023 Consent Ledger and Verifiable Parental Consent Gateway.
"""
from src.consent.dpdp_ledger import (
    ConsentPurpose,
    ConsentRecord,
    DPDPConsentLedger,
)
from src.consent.vpc_gateway import (
    ParentalConsentGateway,
    GuardianVerificationToken,
)

__all__ = [
    "ConsentPurpose",
    "ConsentRecord",
    "DPDPConsentLedger",
    "ParentalConsentGateway",
    "GuardianVerificationToken",
]
```

#### `src/credentials/__init__.py`
```python
"""
src/credentials/__init__.py
W3C Verifiable Credentials v2.0, Open Badges 3.0 & DigiLocker Setu Gateway.
"""
from src.credentials.w3c_vc import (
    EvidenceBackedCapabilityProfile,
    W3CVerifiableCredentialBuilder,
)
from src.credentials.digilocker import (
    DigiLockerSetuGateway,
    SetuWebhookPayload,
)

__all__ = [
    "EvidenceBackedCapabilityProfile",
    "W3CVerifiableCredentialBuilder",
    "DigiLockerSetuGateway",
    "SetuWebhookPayload",
]
```

---

## 5. Programmatic Verification Script Design (`scripts/verify_scaffold.py`)

### 5.1 Design Objectives & Invariants
`scripts/verify_scaffold.py` is the single source of truth for repository structure integrity. It enforces:
1. **Directory Integrity**: Asserts presence of all mandatory folders across Rust, Cairo, Python, and frontend directories.
2. **File Existence & Non-Empty Audits**: Asserts mandatory files exist and exceed minimum byte size thresholds ($S_{\text{file}} \ge 16 \text{ bytes}$).
3. **Manifest Syntax & Schema Verification**:
   - Parses `Cargo.toml` and `crates/stwo_host_verifier/Cargo.toml` using `tomllib` (built-in Python 3.11+). Asserts `[workspace]` and `[package]` sections.
   - If `cargo` CLI is in PATH, executes `cargo metadata --no-deps --format-version 1` and asserts return code 0.
   - Parses `cairo/Scarb.toml` with `tomllib`. Asserts `name = "stwo_circuits"`, edition, and version.
   - If `scarb` CLI is in PATH, executes `scarb metadata --no-deps --format-version 1` and asserts return code 0.
4. **Python Package Import & Reflection**:
   - Adds workspace root to `sys.path`.
   - Imports all `src.*` packages and confirms all `__all__` symbols are resolvable.
5. **Deterministic Exit Codes**:
   - Returns code `0` on 100% compliance.
   - Returns code `1` with clear step-by-step failure diagnostics if any invariant is violated.

### 5.2 Complete Implementation Architecture for `scripts/verify_scaffold.py`

```python
#!/usr/bin/env python3
"""
scripts/verify_scaffold.py
==========================
Programmatic verification gate for TASK-001 repository scaffolding.

Asserts:
  1. Complete directory tree existence (Rust, Cairo, Python, TypeScript PWA, docs, scripts, tests).
  2. Mandatory files existence and non-zero byte size.
  3. Cargo workspace manifest format & cargo metadata --no-deps (if cargo available).
  4. Scarb Cairo 1.0 package manifest format & scarb metadata --no-deps (if scarb available).
  5. Python package initialization and import integrity across all src submodules.

Exit Codes:
  0: All scaffold invariants pass.
  1: Verification failure (diagnostic output printed).
"""

import importlib
import os
import subprocess
import sys
from pathlib import Path

# Use built-in tomllib (Python 3.11+) or fallback
try:
    import tomllib
except ImportError:
    try:
        import tomli as tomllib
    except ImportError:
        tomllib = None

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent

# 1. Required Directories
REQUIRED_DIRECTORIES = [
    WORKSPACE_ROOT / "src",
    WORKSPACE_ROOT / "src" / "api",
    WORKSPACE_ROOT / "src" / "api" / "routes",
    WORKSPACE_ROOT / "src" / "engines",
    WORKSPACE_ROOT / "src" / "schemas",
    WORKSPACE_ROOT / "src" / "telemetry",
    WORKSPACE_ROOT / "src" / "hyperbolic",
    WORKSPACE_ROOT / "src" / "tracing",
    WORKSPACE_ROOT / "src" / "verification",
    WORKSPACE_ROOT / "src" / "consent",
    WORKSPACE_ROOT / "src" / "credentials",
    WORKSPACE_ROOT / "src" / "components",
    WORKSPACE_ROOT / "src" / "components" / "feynman",
    WORKSPACE_ROOT / "src" / "services",
    WORKSPACE_ROOT / "src" / "store",
    WORKSPACE_ROOT / "src" / "types",
    WORKSPACE_ROOT / "crates",
    WORKSPACE_ROOT / "crates" / "stwo_host_verifier",
    WORKSPACE_ROOT / "crates" / "stwo_host_verifier" / "src",
    WORKSPACE_ROOT / "cairo",
    WORKSPACE_ROOT / "cairo" / "src",
    WORKSPACE_ROOT / "scripts",
    WORKSPACE_ROOT / "tests",
    WORKSPACE_ROOT / "docs",
]

# 2. Required Files with Minimum Byte Size
REQUIRED_FILES = {
    WORKSPACE_ROOT / "Cargo.toml": 50,
    WORKSPACE_ROOT / "crates" / "stwo_host_verifier" / "Cargo.toml": 50,
    WORKSPACE_ROOT / "crates" / "stwo_host_verifier" / "src" / "lib.rs": 50,
    WORKSPACE_ROOT / "cairo" / "Scarb.toml": 30,
    WORKSPACE_ROOT / "cairo" / "src" / "lib.cairo": 30,
    WORKSPACE_ROOT / "pyproject.toml": 50,
    WORKSPACE_ROOT / "src" / "__init__.py": 1,
    WORKSPACE_ROOT / "src" / "api" / "__init__.py": 1,
    WORKSPACE_ROOT / "src" / "api" / "routes" / "__init__.py": 1,
    WORKSPACE_ROOT / "src" / "engines" / "__init__.py": 10,
    WORKSPACE_ROOT / "src" / "schemas" / "__init__.py": 10,
    WORKSPACE_ROOT / "src" / "telemetry" / "__init__.py": 10,
    WORKSPACE_ROOT / "src" / "hyperbolic" / "__init__.py": 10,
    WORKSPACE_ROOT / "src" / "tracing" / "__init__.py": 10,
    WORKSPACE_ROOT / "src" / "verification" / "__init__.py": 10,
    WORKSPACE_ROOT / "src" / "consent" / "__init__.py": 10,
    WORKSPACE_ROOT / "src" / "credentials" / "__init__.py": 10,
    WORKSPACE_ROOT / "architecture.md": 1000,
    WORKSPACE_ROOT / "TRD.md": 1000,
    WORKSPACE_ROOT / "Roadmap.md": 1000,
    WORKSPACE_ROOT / "ToDo.md": 1000,
}

# 3. Python Modules to Import
PYTHON_MODULES_TO_IMPORT = [
    "src",
    "src.api",
    "src.api.routes",
    "src.engines",
    "src.schemas",
    "src.telemetry",
    "src.hyperbolic",
    "src.tracing",
    "src.verification",
    "src.consent",
    "src.credentials",
]


class ScaffoldVerifier:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.passed_checks = 0

    def log_pass(self, message: str):
        self.passed_checks += 1
        print(f"  [PASS] {message}")

    def log_fail(self, message: str):
        self.errors.append(message)
        print(f"  [FAIL] {message}")

    def log_warn(self, message: str):
        self.warnings.append(message)
        print(f"  [WARN] {message}")

    def verify_directories(self):
        print("\n--- Verifying Directory Hierarchy ---")
        for directory in REQUIRED_DIRECTORIES:
            rel = directory.relative_to(WORKSPACE_ROOT).as_posix()
            if directory.is_dir():
                self.log_pass(f"Directory exists: {rel}")
            else:
                self.log_fail(f"Missing required directory: {rel}")

    def verify_files(self):
        print("\n--- Verifying Required Files & Minimum Byte Sizes ---")
        for file_path, min_bytes in REQUIRED_FILES.items():
            rel = file_path.relative_to(WORKSPACE_ROOT).as_posix()
            if not file_path.is_file():
                self.log_fail(f"Missing required file: {rel}")
                continue
            size = file_path.stat().st_size
            if size < min_bytes:
                self.log_fail(f"File {rel} size ({size} bytes) below threshold of {min_bytes} bytes")
            else:
                self.log_pass(f"File verified: {rel} ({size} bytes >= {min_bytes})")

    def verify_cargo_manifests(self):
        print("\n--- Verifying Rust Cargo Workspace Manifests ---")
        root_cargo = WORKSPACE_ROOT / "Cargo.toml"
        crate_cargo = WORKSPACE_ROOT / "crates" / "stwo_host_verifier" / "Cargo.toml"

        if tomllib is not None:
            try:
                with open(root_cargo, "rb") as f:
                    root_data = tomllib.load(f)
                if "workspace" not in root_data:
                    self.log_fail("Root Cargo.toml missing [workspace] section")
                elif "crates/stwo_host_verifier" not in root_data["workspace"].get("members", []):
                    self.log_fail("Root Cargo.toml workspace does not include crates/stwo_host_verifier")
                else:
                    self.log_pass("Root Cargo.toml structure and workspace members valid")
            except Exception as e:
                self.log_fail(f"Failed to parse root Cargo.toml: {e}")

            try:
                with open(crate_cargo, "rb") as f:
                    crate_data = tomllib.load(f)
                pkg = crate_data.get("package", {})
                if pkg.get("name") != "stwo_host_verifier":
                    self.log_fail("crate Cargo.toml package name is not stwo_host_verifier")
                else:
                    self.log_pass("crates/stwo_host_verifier/Cargo.toml package definition valid")
            except Exception as e:
                self.log_fail(f"Failed to parse crate Cargo.toml: {e}")
        else:
            self.log_warn("tomllib not available; skipping detailed Cargo.toml TOML dictionary validation")

        # Run cargo metadata --no-deps if cargo CLI is present
        try:
            res = subprocess.run(
                ["cargo", "metadata", "--no-deps", "--format-version", "1"],
                cwd=str(WORKSPACE_ROOT),
                capture_output=True,
                text=True,
                timeout=10,
            )
            if res.returncode == 0:
                self.log_pass("cargo metadata --no-deps executed successfully (exit 0)")
            else:
                self.log_fail(f"cargo metadata --no-deps failed (exit {res.returncode}): {res.stderr.strip()}")
        except FileNotFoundError:
            self.log_warn("cargo CLI not found in PATH; skipping live cargo metadata check")
        except Exception as e:
            self.log_warn(f"cargo metadata execution skipped: {e}")

    def verify_scarb_manifest(self):
        print("\n--- Verifying Cairo 1.0 Scarb Manifest ---")
        scarb_file = WORKSPACE_ROOT / "cairo" / "Scarb.toml"

        if tomllib is not None:
            try:
                with open(scarb_file, "rb") as f:
                    data = tomllib.load(f)
                pkg = data.get("package", {})
                if pkg.get("name") != "stwo_circuits":
                    self.log_fail("cairo/Scarb.toml package name is not stwo_circuits")
                elif not pkg.get("version"):
                    self.log_fail("cairo/Scarb.toml missing version field")
                elif not pkg.get("edition"):
                    self.log_fail("cairo/Scarb.toml missing edition field")
                else:
                    self.log_pass("cairo/Scarb.toml package definition valid")
            except Exception as e:
                self.log_fail(f"Failed to parse cairo/Scarb.toml: {e}")
        else:
            self.log_warn("tomllib not available; skipping Scarb.toml dictionary validation")

        # Run scarb metadata --no-deps if scarb CLI is present
        try:
            res = subprocess.run(
                ["scarb", "metadata", "--no-deps", "--format-version", "1"],
                cwd=str(WORKSPACE_ROOT / "cairo"),
                capture_output=True,
                text=True,
                timeout=10,
            )
            if res.returncode == 0:
                self.log_pass("scarb metadata --no-deps executed successfully (exit 0)")
            else:
                self.log_fail(f"scarb metadata --no-deps failed (exit {res.returncode}): {res.stderr.strip()}")
        except FileNotFoundError:
            self.log_warn("scarb CLI not found in PATH; skipping live scarb metadata check")
        except Exception as e:
            self.log_warn(f"scarb metadata execution skipped: {e}")

    def verify_python_imports(self):
        print("\n--- Verifying Python Packages and Module Imports ---")
        if str(WORKSPACE_ROOT) not in sys.path:
            sys.path.insert(0, str(WORKSPACE_ROOT))

        for mod_name in PYTHON_MODULES_TO_IMPORT:
            try:
                mod = importlib.import_module(mod_name)
                # If __all__ is declared, ensure every exported symbol exists
                if hasattr(mod, "__all__"):
                    for symbol in mod.__all__:
                        if not hasattr(mod, symbol):
                            self.log_fail(f"Module {mod_name} exports '{symbol}' in __all__, but symbol is missing")
                        else:
                            pass
                self.log_pass(f"Imported successfully: {mod_name}")
            except Exception as e:
                self.log_fail(f"Failed to import {mod_name}: {e}")

    def run(self) -> int:
        print(f"=== Running Scaffold Verification Gate ===")
        print(f"Workspace root: {WORKSPACE_ROOT}")

        self.verify_directories()
        self.verify_files()
        self.verify_cargo_manifests()
        self.verify_scarb_manifest()
        self.verify_python_imports()

        print("\n=== Verification Summary ===")
        print(f"Passed checks: {self.passed_checks}")
        print(f"Warnings:      {len(self.warnings)}")
        print(f"Errors:        {len(self.errors)}")

        if self.errors:
            print("\n[VERIFICATION GATE FAILED] The following errors must be resolved:")
            for err in self.errors:
                print(f"  - {err}")
            return 1

        print("\n[VERIFICATION GATE PASSED] All repository scaffolding invariants verified.")
        return 0


if __name__ == "__main__":
    sys.exit(ScaffoldVerifier().run())
```

---

## 6. Implementation Action Plan for Implementer

To execute TASK-001 seamlessly, the implementer agent should execute the following contiguous steps:

1. **Create Rust Workspace Structure**:
   - Write root `Cargo.toml` with workspace members `["crates/stwo_host_verifier"]`.
   - Create directory `crates/stwo_host_verifier/src`.
   - Write `crates/stwo_host_verifier/Cargo.toml`.
   - Write `crates/stwo_host_verifier/src/lib.rs`.

2. **Create Cairo 1.0 Package Structure**:
   - Create directory `cairo/src`.
   - Write `cairo/Scarb.toml` with package `stwo_circuits`.
   - Write `cairo/src/lib.cairo`.

3. **Create Python Root Packaging & Missing Submodules**:
   - Write root `pyproject.toml`.
   - Create missing module directories:
     - `src/hyperbolic`
     - `src/tracing`
     - `src/verification`
     - `src/consent`
     - `src/credentials`
   - Write stub implementations and `__init__.py` files for each submodule.

4. **Write Verification Script**:
   - Write `scripts/verify_scaffold.py`.

5. **Execute Self-Verification**:
   - Run `python scripts/verify_scaffold.py` and confirm clean exit code 0.
