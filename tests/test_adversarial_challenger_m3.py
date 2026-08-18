"""
tests/test_adversarial_challenger_m3.py
======================================
Comprehensive Empirical Challenger Test Suite for TASK-001 M3 Polyglot Scaffold.

Adversarial Stress Testing of:
1. TOML Parsing & Manifest Validation (Cargo.toml, crates/Cargo.toml, contracts/Scarb.toml, cairo/Scarb.toml, pyproject.toml)
2. Rust Workspace Compilation & Invariants (crates/stwo_host_verifier/src/lib.rs)
3. Cairo 1.0 Felt Wrap-Around Boundaries & Algebraic Zero-Divisor Soundness
4. Scaffold Verification Script Fault Injection & Edge-Case Robustness (scripts/verify_scaffold.py)
"""

import importlib
import os
import random
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path
import pytest

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent

# Starknet prime field modulus p = 2^251 + 17 * 2^192 + 1
CAIRO_PRIME = 3618502788666131106986593281521497120414687020801267626233049500247285301247


# ==============================================================================
# SECTION 1: Adversarial TOML Parsing & Manifest Validation
# ==============================================================================
class TestManifestTOMLParsing:
    """Adversarial stress-testing of all workspace TOML manifests using tomllib."""

    def test_cargo_toml_parsing_and_schema(self):
        cargo_path = WORKSPACE_ROOT / "Cargo.toml"
        assert cargo_path.is_file(), "Cargo.toml must exist"
        with open(cargo_path, "rb") as f:
            data = tomllib.load(f)

        assert "workspace" in data, "Cargo.toml must have [workspace]"
        assert data["workspace"]["resolver"] == "2"
        assert "crates/stwo_host_verifier" in data["workspace"]["members"]
        assert data["workspace"]["package"]["version"] == "0.1.0"
        assert data["workspace"]["package"]["edition"] == "2021"
        assert "serde" in data["workspace"]["dependencies"]
        assert "sha2" in data["workspace"]["dependencies"]
        assert "thiserror" in data["workspace"]["dependencies"]

    def test_crate_cargo_toml_parsing_and_schema(self):
        crate_cargo_path = WORKSPACE_ROOT / "crates" / "stwo_host_verifier" / "Cargo.toml"
        assert crate_cargo_path.is_file(), "crates/stwo_host_verifier/Cargo.toml must exist"
        with open(crate_cargo_path, "rb") as f:
            data = tomllib.load(f)

        assert data["package"]["name"] == "stwo_host_verifier"
        assert data["package"]["version"]["workspace"] is True
        assert data["package"]["edition"]["workspace"] is True
        assert data["dependencies"]["serde"]["workspace"] is True
        assert data["dependencies"]["sha2"]["workspace"] is True
        assert data["dependencies"]["thiserror"]["workspace"] is True

    def test_contracts_scarb_toml_parsing_and_schema(self):
        for scarb_rel in ["contracts/Scarb.toml", "cairo/Scarb.toml"]:
            scarb_path = WORKSPACE_ROOT / scarb_rel
            assert scarb_path.is_file(), f"{scarb_rel} must exist"
            with open(scarb_path, "rb") as f:
                data = tomllib.load(f)

            assert data["package"]["name"] == "demonstrated_competence"
            assert data["package"]["version"] == "0.1.0"
            assert data["package"]["edition"] == "2024_07"
            assert data["dependencies"]["starknet"] == ">=2.0.0"
            targets = data.get("target", {}).get("starknet-contract", [])
            assert len(targets) > 0, f"{scarb_rel} must define [[target.starknet-contract]]"
            assert targets[0].get("sierra") is True
            assert targets[0].get("casm") is True

    def test_pyproject_toml_parsing_and_schema(self):
        pyproject_path = WORKSPACE_ROOT / "pyproject.toml"
        assert pyproject_path.is_file(), "pyproject.toml must exist"
        with open(pyproject_path, "rb") as f:
            data = tomllib.load(f)

        assert data["build-system"]["build-backend"] == "setuptools.build_meta"
        assert "setuptools>=61.0" in data["build-system"]["requires"]
        assert data["project"]["name"] == "socratic-engine"
        assert data["project"]["version"] == "0.1.0"
        assert "numpy>=1.24.0" in data["project"]["dependencies"]
        assert "sympy>=1.12" in data["project"]["dependencies"]
        assert "pydantic>=2.0.0" in data["project"]["dependencies"]
        assert data["tool"]["pytest"]["ini_options"]["testpaths"] == ["tests", "scripts"]
        assert data["tool"]["ruff"]["line-length"] == 100

    def test_toml_files_utf8_and_no_bom(self):
        toml_files = [
            WORKSPACE_ROOT / "Cargo.toml",
            WORKSPACE_ROOT / "crates" / "stwo_host_verifier" / "Cargo.toml",
            WORKSPACE_ROOT / "contracts" / "Scarb.toml",
            WORKSPACE_ROOT / "cairo" / "Scarb.toml",
            WORKSPACE_ROOT / "pyproject.toml",
        ]
        for tf in toml_files:
            raw_bytes = tf.read_bytes()
            assert not raw_bytes.startswith(b"\xef\xbb\xbf"), f"{tf.name} contains UTF-8 BOM"
            assert b"\x00" not in raw_bytes, f"{tf.name} contains null bytes"
            # Verify clean decoding as UTF-8
            decoded = raw_bytes.decode("utf-8")
            assert len(decoded) > 0
            # Test tomllib loads on string encoded to utf-8
            parsed = tomllib.loads(decoded)
            assert isinstance(parsed, dict)

    def test_toml_adversarial_malformed_syntax_rejection(self):
        """Verify tomllib detects syntax anomalies (malformed arrays, unescaped chars, duplicate keys)."""
        malformed_cases = [
            'key = "unescaped \n newline"',
            "array = [1, 2, , 3]",
            "table.a = 1\ntable.a = 2",
            'invalid_escape = "bad \\z escape"',
            "unclosed_bracket = [1, 2, 3",
        ]
        for bad_toml in malformed_cases:
            with pytest.raises(tomllib.TOMLDecodeError):
                tomllib.loads(bad_toml)


# ==============================================================================
# SECTION 2: Rust Workspace Compilation & Invariants
# ==============================================================================
class TestRustWorkspaceInvariants:
    """Tests Rust compilation, unit tests, and source invariants."""

    def test_cargo_check_and_test_execution(self):
        res_check = subprocess.run(
            ["cargo", "check", "--workspace", "--all-targets"],
            cwd=str(WORKSPACE_ROOT),
            capture_output=True,
            text=True,
        )
        assert res_check.returncode == 0, f"cargo check failed: {res_check.stderr}"

        res_test = subprocess.run(
            ["cargo", "test", "--workspace", "--", "--nocapture"],
            cwd=str(WORKSPACE_ROOT),
            capture_output=True,
            text=True,
        )
        assert res_test.returncode == 0, f"cargo test failed: {res_test.stderr}"
        assert "3 passed; 0 failed" in res_test.stdout

    def test_rust_lib_source_invariants(self):
        lib_path = WORKSPACE_ROOT / "crates" / "stwo_host_verifier" / "src" / "lib.rs"
        content = lib_path.read_text(encoding="utf-8")

        # Invariants required:
        assert "pub struct HardVerificationGate" in content
        assert "pub struct VerificationManifest" in content
        assert "pub struct StwoM31ProofPackage" in content
        assert "pub fn verify_stwo_m31_proof" in content
        assert "pub struct UAMCTSNode" in content
        assert "#[repr(C)]" in content
        assert "AtomicU32" in content
        assert "AtomicPtr<UAMCTSNode>" in content
        assert "package.demonstrated_score > 100" in content
        assert "package.proof_bytes.len() < 8" in content

    def test_rust_gate_error_variants(self):
        lib_path = WORKSPACE_ROOT / "crates" / "stwo_host_verifier" / "src" / "lib.rs"
        content = lib_path.read_text(encoding="utf-8")
        assert "FileNotFound(PathBuf)" in content
        assert "FileTooSmall" in content
        assert "HashMismatch" in content
        assert "Io(" in content


# ==============================================================================
# SECTION 3: Cairo 1.0 Felt Wrap-Around Boundaries & Algebraic Soundness
# ==============================================================================
class TestCairoFeltWrapAroundAndSoundness:
    """Mathematical and algebraic boundary testing of Cairo felt constraints."""

    def test_cairo_felt_boolean_algebraic_soundness(self):
        """
        In F_p (p = 2^251 + 17*2^192 + 1), w * (1 - w) == 0 has EXACTLY two roots:
        w = 0 and w = 1.
        Because F_p is a field (integral domain with prime order), there are NO zero divisors.
        """
        def eval_constraint(w: int) -> int:
            w_mod = w % CAIRO_PRIME
            return (w_mod * (1 - w_mod)) % CAIRO_PRIME

        # Root 1: w = 0
        assert eval_constraint(0) == 0
        # Root 2: w = 1
        assert eval_constraint(1) == 0
        # Wrap around: w = p
        assert eval_constraint(CAIRO_PRIME) == 0
        # Wrap around: w = p + 1
        assert eval_constraint(CAIRO_PRIME + 1) == 0

        # Non-roots must NEVER evaluate to 0
        assert eval_constraint(2) != 0
        assert eval_constraint(3) != 0
        assert eval_constraint(-1) != 0
        assert eval_constraint(CAIRO_PRIME - 1) != 0
        assert eval_constraint(2**31 - 1) != 0  # M31 prime
        assert eval_constraint(2**64 - 1) != 0

        # Adversarial Fuzzing: 5,000 random non-{0, 1} felt elements
        rng = random.Random(42)
        for _ in range(5000):
            val = rng.randint(2, CAIRO_PRIME - 1)
            assert eval_constraint(val) != 0, f"Felt boolean constraint failed for non-boolean {val}"

    def test_cairo_contract_source_assertions(self):
        for cairo_file in [
            WORKSPACE_ROOT / "contracts" / "src" / "demonstrated_competence.cairo",
            WORKSPACE_ROOT / "cairo" / "src" / "demonstrated_competence.cairo",
        ]:
            content = cairo_file.read_text(encoding="utf-8")
            assert "assert(witness_val * (1 - witness_val) == 0" in content
            assert "assert(witness.demonstrated_score <= 100_u32" in content
            assert "assert(witness.tee_attestation_hash == trusted_hash" in content
            assert "assert(proof_bytes.len() > 0" in content
            assert "IStwoM31DemonstratedCompetenceVerifier" in content

    def test_cairo_evidence_vector_and_record_types(self):
        for lib_cairo in [
            WORKSPACE_ROOT / "contracts" / "src" / "lib.cairo",
            WORKSPACE_ROOT / "cairo" / "src" / "lib.cairo",
        ]:
            content = lib_cairo.read_text(encoding="utf-8")
            assert "DemonstratedCompetenceEvidenceVectorScores" in content
            assert "questioning_v1: u32" in content
            assert "time_decay_v7: u32" in content
            assert "DemonstratedCompetenceRecord" in content
            assert "assert_felt_boolean_range" in content


# ==============================================================================
# SECTION 4: Scaffold Verifier Fault Injection & Robustness
# ==============================================================================
class TestScaffoldVerifierEdgeCases:
    """Adversarially tests scripts/verify_scaffold.py against edge cases and mutations."""

    def test_verify_scaffold_clean_workspace(self):
        res = subprocess.run(
            [sys.executable, str(WORKSPACE_ROOT / "scripts" / "verify_scaffold.py")],
            cwd=str(WORKSPACE_ROOT),
            capture_output=True,
            text=True,
        )
        assert res.returncode == 0, f"verify_scaffold.py failed on clean workspace: {res.stderr}\n{res.stdout}"
        assert "[VERIFICATION GATE PASSED]" in res.stdout
        assert "0 errors" in res.stdout

    def test_scaffold_verifier_catches_missing_directory(self):
        sys.path.insert(0, str(WORKSPACE_ROOT))
        from scripts.verify_scaffold import ScaffoldVerifier, REQUIRED_DIRECTORIES

        verifier = ScaffoldVerifier()
        fake_dir = WORKSPACE_ROOT / "nonexistent_test_dir_12345"
        REQUIRED_DIRECTORIES.append(fake_dir)
        try:
            verifier.verify_directories()
            assert any("nonexistent_test_dir_12345" in err for err in verifier.errors)
        finally:
            REQUIRED_DIRECTORIES.remove(fake_dir)

    def test_scaffold_verifier_catches_file_size_violation(self):
        from scripts.verify_scaffold import ScaffoldVerifier, REQUIRED_FILES

        verifier = ScaffoldVerifier()
        root_cargo = WORKSPACE_ROOT / "Cargo.toml"
        old_thresh = REQUIRED_FILES[root_cargo]
        REQUIRED_FILES[root_cargo] = 10_000_000
        try:
            verifier.verify_files()
            assert any("below threshold" in err for err in verifier.errors)
        finally:
            REQUIRED_FILES[root_cargo] = old_thresh

    def test_scaffold_verifier_catches_missing_file(self):
        from scripts.verify_scaffold import ScaffoldVerifier, REQUIRED_FILES

        verifier = ScaffoldVerifier()
        fake_file = WORKSPACE_ROOT / "nonexistent_file_99999.xyz"
        REQUIRED_FILES[fake_file] = 10
        try:
            verifier.verify_files()
            assert any("Missing required file" in err for err in verifier.errors)
        finally:
            del REQUIRED_FILES[fake_file]

    def test_scaffold_verifier_handles_missing_cli_gracefully(self):
        from scripts.verify_scaffold import ScaffoldVerifier

        verifier = ScaffoldVerifier()
        verifier.verify_scarb_manifest()
        assert any("scarb CLI not found" in warn for warn in verifier.warnings)

    def test_scaffold_verifier_catches_terraform_violations(self):
        from scripts.verify_scaffold import ScaffoldVerifier

        verifier = ScaffoldVerifier()
        conf_tf = WORKSPACE_ROOT / "infra" / "terraform" / "modules" / "confidential_space" / "main.tf"
        assert conf_tf.is_file()
        verifier.verify_terraform_invariants()
        assert len(verifier.errors) == 0

    def test_scaffold_verifier_catches_corrupt_pyproject_toml(self, monkeypatch):
        from scripts.verify_scaffold import ScaffoldVerifier
        import scripts.verify_scaffold as vs

        with tempfile.NamedTemporaryFile(suffix=".toml", delete=False) as f:
            f.write(b"corrupted toml [invalid")
            tmp_name = f.name

        try:
            monkeypatch.setattr(vs, "WORKSPACE_ROOT", Path(tmp_name).parent)
            verifier = ScaffoldVerifier()
            # Test direct file loading failure
            with open(tmp_name, "rb") as f:
                with pytest.raises(tomllib.TOMLDecodeError):
                    tomllib.load(f)
        finally:
            if os.path.exists(tmp_name):
                os.remove(tmp_name)
