import os
import re
import sys
from pathlib import Path

# Ensure UTF-8 output on Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

ROOT_DIR = Path(__file__).resolve().parent.parent

EXCLUDE_DIRS = {'.git', '.agents', '__pycache__', 'node_modules', '.venv', 'venv', 'target', '.next'}
EXCLUDE_FILES = {'verify_terminology_invariants.py', 'benchmark_results.json'}

def get_all_target_files():
    scanned_files = []
    for root, dirs, files in os.walk(ROOT_DIR):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        for f in files:
            if f in EXCLUDE_FILES:
                continue
            file_path = Path(root) / f
            scanned_files.append(file_path)
    return scanned_files

def analyze_codebase():
    files = get_all_target_files()
    
    findings = {
        "files_scanned": len(files),
        "file_list": [f.relative_to(ROOT_DIR).as_posix() for f in files],
        "proof_of_knowledge": [],
        "proof_of_competence": [],
        "certificate_wallet": [],
        "certificate_occurrences": [],
        "mastered_state_enum": [],
        "all_mastered_words": [],
        "skill_vault_definitions": [],
        "demonstrated_competence_formulations": [],
    }

    # Regex patterns
    re_pok = re.compile(r'proof\s+of\s+knowledge', re.IGNORECASE)
    re_poc = re.compile(r'proof\s+of\s+competence', re.IGNORECASE)
    re_cw = re.compile(r'certificate\s+wallet', re.IGNORECASE)
    re_cert = re.compile(r'\bcertificat(e|es|ion|ions|ed)\b', re.IGNORECASE)
    re_mastered_word = re.compile(r'\b(mastered|mastery|master)\b', re.IGNORECASE)
    re_mastered_enum = re.compile(r'(\bMASTERED\b|state\s*[:=]\s*["\']?MASTERED["\']?|status\s*[:=]\s*["\']?MASTERED["\']?|\.MASTERED\b)', re.IGNORECASE)
    re_skill_vault = re.compile(r'skill\s+vault', re.IGNORECASE)
    re_dc = re.compile(r'demonstrated\s+competence', re.IGNORECASE)
    re_exact_dc_def = re.compile(r'Evidence that the learner successfully demonstrated defined capabilities under the stated assessment conditions', re.IGNORECASE)
    re_exact_sv_def = re.compile(r'living evidence graph of human capability', re.IGNORECASE)

    for fpath in files:
        rel_path = fpath.relative_to(ROOT_DIR).as_posix()
        try:
            content = fpath.read_text(encoding='utf-8', errors='ignore')
        except Exception as e:
            continue

        lines = content.splitlines()
        for idx, line in enumerate(lines, start=1):
            line_str = line.strip()
            
            # 1. Prohibited terms
            if re_pok.search(line):
                findings["proof_of_knowledge"].append({"file": rel_path, "line": idx, "text": line_str})
            if re_poc.search(line):
                findings["proof_of_competence"].append({"file": rel_path, "line": idx, "text": line_str})
            if re_cw.search(line):
                findings["certificate_wallet"].append({"file": rel_path, "line": idx, "text": line_str})
                
            # Certificate mentions
            if re_cert.search(line):
                findings["certificate_occurrences"].append({"file": rel_path, "line": idx, "text": line_str})

            # MASTERED words and enum check
            if re_mastered_word.search(line):
                findings["all_mastered_words"].append({"file": rel_path, "line": idx, "text": line_str})
            if "MASTERED" in line:
                findings["mastered_state_enum"].append({"file": rel_path, "line": idx, "text": line_str})

            # Skill Vault
            if re_skill_vault.search(line):
                has_legit_def = bool(re_exact_sv_def.search(line) or re_exact_sv_def.search(content))
                findings["skill_vault_definitions"].append({
                    "file": rel_path,
                    "line": idx,
                    "text": line_str,
                    "defines_living_evidence_graph": has_legit_def
                })

            # Demonstrated Competence
            if re_dc.search(line):
                has_exact_def = bool(re_exact_dc_def.search(line) or re_exact_dc_def.search(content))
                findings["demonstrated_competence_formulations"].append({
                    "file": rel_path,
                    "line": idx,
                    "text": line_str,
                    "contains_exact_definition": has_exact_def
                })

    return findings

if __name__ == "__main__":
    findings = analyze_codebase()
    
    print("=" * 80)
    print(f"TERMINOLOGY & INVARIANT ADVERSARIAL SCAN REPORT")
    print(f"Total Non-Agent Target Files Scanned: {findings['files_scanned']}")
    print("=" * 80)

    # 1. Prohibited term: 'proof of knowledge'
    print(f"\n[CHECK 1A] 'proof of knowledge' matches: {len(findings['proof_of_knowledge'])}")
    for m in findings['proof_of_knowledge']:
        print(f"  {m['file']}:{m['line']} -> {m['text']}")

    # 2. Prohibited term: 'proof of competence'
    print(f"\n[CHECK 1B] 'proof of competence' matches: {len(findings['proof_of_competence'])}")
    for m in findings['proof_of_competence']:
        print(f"  {m['file']}:{m['line']} -> {m['text']}")

    # 3. Prohibited term: 'certificate wallet'
    print(f"\n[CHECK 1C] 'certificate wallet' matches: {len(findings['certificate_wallet'])}")
    for m in findings['certificate_wallet']:
        print(f"  {m['file']}:{m['line']} -> {m['text']}")

    # 4. Prohibited term / Usage: 'certificate' / 'certificates'
    print(f"\n[CHECK 1D] 'certificate*' matches: {len(findings['certificate_occurrences'])}")
    for m in findings['certificate_occurrences']:
        print(f"  {m['file']}:{m['line']} -> {m['text']}")

    # 5. Obsolete state enum: 'MASTERED'
    print(f"\n[CHECK 1E] 'MASTERED' uppercase occurrences: {len(findings['mastered_state_enum'])}")
    for m in findings['mastered_state_enum']:
        print(f"  {m['file']}:{m['line']} -> {m['text']}")

    # 6. Skill Vault definition
    print(f"\n[CHECK 2] 'Skill Vault' occurrences: {len(findings['skill_vault_definitions'])}")
    for m in findings['skill_vault_definitions']:
        print(f"  {m['file']}:{m['line']} (Valid Def in File: {m['defines_living_evidence_graph']}) -> {m['text']}")

    # 7. Demonstrated Competence exact formulation
    print(f"\n[CHECK 3] 'Demonstrated Competence' occurrences: {len(findings['demonstrated_competence_formulations'])}")
    for m in findings['demonstrated_competence_formulations']:
        print(f"  {m['file']}:{m['line']} (Exact Def in File: {m['contains_exact_definition']}) -> {m['text']}")
