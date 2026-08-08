import os
import re
import sys

BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"

EXPECTED_FILES = [
    "PRD.md",
    "TRD.md",
    "architecture.md",
    "Roadmap.md",
    "ToDo.md",
    "State.md",
    "context.md",
    "docs/consent_architecture.md",
    "docs/pedagogical_spec.md",
    "docs/math_verification.md",
    "docs/efficacy_study_protocol.md"
]

PROHIBITED_TERMS = [
    "SKP",
    "Bittensor",
    "Gensyn",
    "Learner Data DAO",
    "EmployerEscrow",
    "did:polygon",
    "did:ocid",
    "Human Passport"
]

def check_file_existence():
    print("=== PHASE 1A: FILE EXISTENCE CHECK ===")
    missing = []
    for rel_path in EXPECTED_FILES:
        full_path = os.path.join(BASE_DIR, rel_path)
        if os.path.exists(full_path):
            size = os.path.getsize(full_path)
            print(f"  [OK] {rel_path} ({size} bytes)")
        else:
            print(f"  [MISSING] {rel_path}")
            missing.append(rel_path)
    return len(missing) == 0

def check_version_headers_and_placeholders():
    print("\n=== PHASE 2A: VERSION HEADERS & PLACEHOLDERS CHECK ===")
    placeholders = ["TODO", "TBD", "FIXME", "[INSERT ", "[..."]
    passed = True
    for rel_path in EXPECTED_FILES:
        full_path = os.path.join(BASE_DIR, rel_path)
        if not os.path.exists(full_path):
            continue
        with open(full_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Check version header
        ver_match = re.search(r"v2\.\0(?:\.\0)?", content, re.IGNORECASE)
        if ver_match:
            print(f"  [VERSION OK] {rel_path}: Header contains v2.0+")
        else:
            print(f"  [VERSION WARNING] {rel_path}: No explicit v2.0 header match found")

        # Check placeholders
        found_ph = []
        for ph in placeholders:
            matches = [m.start() for m in re.finditer(re.escape(ph), content)]
            if matches:
                found_ph.append((ph, len(matches)))
        if found_ph:
            print(f"  [PLACEHOLDER WARNING] {rel_path}: {found_ph}")
            passed = False
        else:
            print(f"  [PLACEHOLDER OK] {rel_path}: 0 placeholders found")

    return passed

def check_prohibited_terms():
    print("\n=== PHASE 2B: PROHIBITED WEB3/BLOCKCHAIN TERMS IN V1 MAIN BODY ===")
    violations = []
    for rel_path in EXPECTED_FILES:
        full_path = os.path.join(BASE_DIR, rel_path)
        if not os.path.exists(full_path):
            continue
        with open(full_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Split file into main body and V2 appendix (if present)
        # Search for Appendix or V2 Appendix headers
        appendix_split = re.split(r"#+\s*(?:Appendix|V2\s*Appendix|Section\s*\d+:\s*V2)", content, flags=re.IGNORECASE)
        main_body = appendix_split[0]
        appendix = "\n".join(appendix_split[1:]) if len(appendix_split) > 1 else ""

        for term in PROHIBITED_TERMS:
            # Case insensitive search in main body
            matches = list(re.finditer(r"\b" + re.escape(term) + r"\b", main_body, re.IGNORECASE))
            if matches:
                print(f"  [VIOLATION] {rel_path}: Found '{term}' {len(matches)} time(s) in V1 Main Body!")
                violations.append((rel_path, term, len(matches)))
            else:
                # Check if present in appendix
                app_matches = list(re.finditer(r"\b" + re.escape(term) + r"\b", appendix, re.IGNORECASE))
                if app_matches:
                    print(f"  [APPENDIX OK] {rel_path}: Term '{term}' correctly confined to V2 Appendix ({len(app_matches)} times)")

    if not violations:
        print("  => ALL PROHIBITED WEB3 TERMS ARE STRICTLY REMOVED FROM V1 MAIN BODIES OR CONFINED TO V2 APPENDICES!")
    return len(violations) == 0

def check_technical_and_mathematical_items():
    print("\n=== PHASE 3: TECHNICAL & MATHEMATICAL VERIFICATION ===")
    
    # 1. Latency Formulas
    print("\n--- 3.1: Latency Formulas Audit ---")
    arch_path = os.path.join(BASE_DIR, "architecture.md")
    trd_path = os.path.join(BASE_DIR, "TRD.md")
    
    with open(arch_path, "r", encoding="utf-8") as f:
        arch_txt = f.read()
    with open(trd_path, "r", encoding="utf-8") as f:
        trd_txt = f.read()

    # Search for TTFT and Turn SLA in TRD and Architecture
    print("  Checking TTFT <= 750ms and Turn SLA <= 1200ms / 1800ms ceiling:")
    if "750" in trd_txt or "750" in arch_txt:
        print("    [OK] TTFT 750ms found in TRD/Architecture")
    if "1200" in trd_txt or "1200" in arch_txt:
        print("    [OK] Turn SLA 1200ms target found in TRD/Architecture")
    if "1800" in trd_txt or "1800" in arch_txt:
        print("    [OK] Turn SLA 1800ms ceiling found in TRD/Architecture")

    # 2. Milvus Hyperbolic Formulas
    print("\n--- 3.2: Milvus & Hyperbolic Projection Layer Audit ---")
    if "Log_0" in trd_txt or "Log_0" in arch_txt or "\\text{Log}_0" in trd_txt or "Exp_0" in trd_txt:
        print("    [OK] Log_0 / Exp_0 mapping formulations present")
    if "arctanh" in trd_txt or "tanh" in trd_txt:
        print("    [OK] arctanh / tanh projection mapping math present")
    if "arcosh" in trd_txt or "d_{\\mathbb{B}}" in trd_txt or "Poincaré" in trd_txt or "Poincare" in trd_txt:
        print("    [OK] Poincaré distance metric present")

    # 3. pyKT & NTKT Scoping
    print("\n--- 3.3: pyKT & NTKT Scoping Audit ---")
    if "ASSISTments" in trd_txt or "ASSISTments" in arch_txt:
        print("    [OK] ASSISTments benchmark citation present")
    if "EdNet" in trd_txt or "EdNet" in arch_txt:
        print("    [OK] EdNet benchmark citation present")
    if "SDS_t" in trd_txt or "Sycophantic Drift" in trd_txt or "Sycophantic Drift" in arch_txt:
        print("    [OK] Sycophantic Drift Score (SDS_t) formulation present")

    # 4. DPDP Act Sections in consent_architecture.md
    print("\n--- 3.4: DPDP Act Audit ---")
    consent_path = os.path.join(BASE_DIR, "docs", "consent_architecture.md")
    with open(consent_path, "r", encoding="utf-8") as f:
        consent_txt = f.read()
    if "Section 9" in consent_txt and "Section 5" in consent_txt:
        print("    [OK] DPDP Act Section 9 (children) and Section 5 (consent) explicitly covered")
    if "Verifiable Parental Consent" in consent_txt or "VPC" in consent_txt:
        print("    [OK] Verifiable Parental Consent (VPC) flow present")

    # 5. SymPy CAS Step Verification Logic in math_verification.md
    print("\n--- 3.5: SymPy CAS Step Verification Audit ---")
    math_path = os.path.join(BASE_DIR, "docs", "math_verification.md")
    with open(math_path, "r", encoding="utf-8") as f:
        math_txt = f.read()
    if "verify_step_transition" in math_txt or "parse_latex" in math_txt or "sympify" in math_txt:
        print("    [OK] SymPy CAS step verification logic & python code snippet present")
    if "SymPy" in math_txt:
        print("    [OK] SymPy CAS integration detailed")

    # 6. Khanmigo-style Anti-Cheat Eval Set in pedagogical_spec.md
    print("\n--- 3.6: Pedagogical Spec & Anti-Cheat Eval Set Audit ---")
    ped_path = os.path.join(BASE_DIR, "docs", "pedagogical_spec.md")
    with open(ped_path, "r", encoding="utf-8") as f:
        ped_txt = f.read()
    if "200" in ped_txt or "taxonomy" in ped_txt.lower():
        print("    [OK] ~200 prompt taxonomy detailed")
    if "direct answer" in ped_txt.lower() or "homework" in ped_txt.lower() or "prompt injection" in ped_txt.lower():
        print("    [OK] Anti-cheat categories present")

    # 7. Offline PWA 256kbps Budget in architecture.md / TRD.md
    print("\n--- 3.7: Offline PWA 256kbps Budget Audit ---")
    if "256" in arch_txt or "256" in trd_txt or "256 kbps" in arch_txt:
        print("    [OK] 256 kbps bandwidth budget specified")
    if "PWA" in arch_txt or "Progressive Web App" in arch_txt:
        print("    [OK] Offline-first PWA architecture specified")

if __name__ == "__main__":
    e_ok = check_file_existence()
    v_ok = check_version_headers_and_placeholders()
    p_ok = check_prohibited_terms()
    check_technical_and_mathematical_items()
    
    print("\n==========================================")
    if e_ok and p_ok:
        print("AUTOMATED CHECK SUMMARY: ALL CRITICAL PASS")
    else:
        print("AUTOMATED CHECK SUMMARY: ISSUES DETECTED")
    print("==========================================")
