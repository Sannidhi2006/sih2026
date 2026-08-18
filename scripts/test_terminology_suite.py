import os
import re
import sys
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
EXCLUDE_DIRS = {'.git', '.agents', '__pycache__', 'node_modules', '.venv', 'venv'}

# Production / documentation files to scan (exclude verification tool scripts in scripts/)
def get_target_files():
    files = []
    for root, dirs, filenames in os.walk(ROOT_DIR):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        for f in filenames:
            rel = (Path(root) / f).relative_to(ROOT_DIR).as_posix()
            # Only include real project files: root md, docs/**, src/**, tests/**, scripts/benchmark_mcts.py
            if rel.startswith("scripts/") and f != "benchmark_mcts.py":
                continue
            if f.endswith(('.md', '.py', '.ts', '.tsx', '.json', '.yaml', '.yml')):
                files.append(Path(root) / f)
    return files

class TestTerminologyInvariants(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = get_target_files()
        cls.file_contents = {}
        for f in cls.files:
            rel = f.relative_to(ROOT_DIR).as_posix()
            cls.file_contents[rel] = f.read_text(encoding='utf-8', errors='ignore')

    def test_01_no_active_claims_of_proof_of_knowledge(self):
        """Verify no active claims of 'proof of knowledge' exist across the repository."""
        pattern = re.compile(r'proof\s+of\s+knowledge', re.IGNORECASE)
        allowed_contexts = [
            "superseded", "replaces", "replace", "replacement", "obsolete", "epistemic fallacy"
        ]
        violations = []
        for path, text in self.file_contents.items():
            for idx, line in enumerate(text.splitlines(), start=1):
                if pattern.search(line):
                    is_allowed = any(kw in line.lower() for kw in allowed_contexts)
                    if not is_allowed:
                        violations.append(f"{path}:{idx} -> {line.strip()}")
        self.assertEqual(len(violations), 0, f"Found active claims of 'proof of knowledge': {violations}")

    def test_02_no_active_claims_of_proof_of_competence(self):
        """Verify no active claims of 'proof of competence' exist across the repository."""
        pattern = re.compile(r'proof\s+of\s+competence', re.IGNORECASE)
        allowed_contexts = [
            "superseded", "replaces", "replace", "replacement", "obsolete", "epistemic fallacy"
        ]
        violations = []
        for path, text in self.file_contents.items():
            for idx, line in enumerate(text.splitlines(), start=1):
                if pattern.search(line):
                    is_allowed = any(kw in line.lower() for kw in allowed_contexts)
                    if not is_allowed:
                        violations.append(f"{path}:{idx} -> {line.strip()}")
        self.assertEqual(len(violations), 0, f"Found active claims of 'proof of competence': {violations}")

    def test_03_no_active_claims_of_certificate_wallet(self):
        """Verify no active claims of 'certificate wallet' exist across the repository."""
        pattern = re.compile(r'certificate\s+wallet', re.IGNORECASE)
        allowed_contexts = [
            "superseded", "replaces", "replace", "replacement", "obsolete"
        ]
        violations = []
        for path, text in self.file_contents.items():
            for idx, line in enumerate(text.splitlines(), start=1):
                if pattern.search(line):
                    is_allowed = any(kw in line.lower() for kw in allowed_contexts)
                    if not is_allowed:
                        violations.append(f"{path}:{idx} -> {line.strip()}")
        self.assertEqual(len(violations), 0, f"Found active claims of 'certificate wallet': {violations}")

    def test_04_no_internal_static_certificate_issuance_model(self):
        """Verify certificates are only mentioned in rejection, wrapper, or pipeline integrity contexts."""
        pattern = re.compile(r'\bcertificat(e|es|ion|ions|ed)\b', re.IGNORECASE)
        allowed_phrases = [
            "self-certification", "static certificate", "rather than", "superseded", 
            "replacing", "replaces", "replace", "replacement", "eliminated", "eliminating",
            "open badges", "w3c vc", "certificate parsing"
        ]
        violations = []
        for path, text in self.file_contents.items():
            for idx, line in enumerate(text.splitlines(), start=1):
                if pattern.search(line):
                    is_allowed = any(kw in line.lower() for kw in allowed_phrases)
                    if not is_allowed:
                        violations.append(f"{path}:{idx} -> {line.strip()}")
        self.assertEqual(len(violations), 0, f"Found unauthorized certificate mentions: {violations}")

    def test_05_zero_active_mastered_state_enums(self):
        """Verify 0 occurrences of MASTERED as an active state enum across all files."""
        active_enum_pattern = re.compile(r'(\bstate\s*[:=]\s*["\']?MASTERED["\']?|\.MASTERED\b|enum\s*\{[^}]*MASTERED)', re.IGNORECASE)
        violations = []
        for path, text in self.file_contents.items():
            for idx, line in enumerate(text.splitlines(), start=1):
                if active_enum_pattern.search(line):
                    violations.append(f"{path}:{idx} -> {line.strip()}")
                elif "MASTERED" in line:
                    allowed_contexts = ["superseded", "deprecates", "deprecate", "replacing", "replaces", "replace", "replacement", "obsolete", "legacy"]
                    if not any(kw in line.lower() for kw in allowed_contexts):
                        violations.append(f"Unsanctioned MASTERED caps in {path}:{idx} -> {line.strip()}")
        self.assertEqual(len(violations), 0, f"Found active MASTERED state enums: {violations}")

    def test_06_skill_vault_explicit_definition(self):
        """Verify Skill Vault is defined as 'living evidence graph of human capability'."""
        pattern = re.compile(r'skill\s+vault', re.IGNORECASE)
        def_pattern = re.compile(r'living evidence graph of human capability', re.IGNORECASE)
        
        found_mentions = False
        for path, text in self.file_contents.items():
            if pattern.search(text):
                found_mentions = True
                if path in ["context.md", "idea.md", "Roadmap.md", "State.md"]:
                    self.assertTrue(def_pattern.search(text), f"Skill Vault in {path} lacks 'living evidence graph of human capability' definition")
        self.assertTrue(found_mentions, "Skill Vault was not mentioned anywhere")

    def test_07_demonstrated_competence_terminal_state_definition(self):
        """Verify Demonstrated Competence formulation and definition across key docs."""
        dc_pattern = re.compile(r'demonstrated\s+competence', re.IGNORECASE)
        exact_def_pattern = re.compile(
            r'evidence that the learner successfully demonstrated defined capabilities under the stated assessment conditions',
            re.IGNORECASE
        )
        
        core_docs = ["docs/pedagogical_spec.md", "context.md", "Roadmap.md", "validation_report.md", "idea.md"]
        for path in core_docs:
            if path in self.file_contents:
                text = self.file_contents[path]
                self.assertTrue(dc_pattern.search(text), f"{path} missing 'Demonstrated Competence'")
                self.assertTrue(exact_def_pattern.search(text), f"{path} missing exact definition of 'Demonstrated Competence'")

if __name__ == "__main__":
    unittest.main()
