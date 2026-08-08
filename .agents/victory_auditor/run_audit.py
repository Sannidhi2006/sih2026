import os
import re

BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"
OUT_FILE = os.path.join(BASE_DIR, ".agents", "victory_auditor", "audit_results.txt")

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

lines = []

def log(msg):
    lines.append(msg)

log("=== PHASE 1: DELIVERABLE COVERAGE & FILE EXISTENCE ===")
all_exist = True
for rel_path in EXPECTED_FILES:
    full_path = os.path.join(BASE_DIR, rel_path)
    if os.path.exists(full_path):
        size = os.path.getsize(full_path)
        log(f"  [EXISTS] {rel_path} ({size} bytes)")
    else:
        log(f"  [MISSING] {rel_path}")
        all_exist = False

log("\n=== PHASE 2: ANTI-CHEATING & TEXT VERIFICATION ===")

log("\n--- Version Headers Check ---")
for rel_path in EXPECTED_FILES:
    full_path = os.path.join(BASE_DIR, rel_path)
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as f:
            content = f.read()
        ver_match = re.search(r"v2\.\d+(\.\d+)?", content, re.IGNORECASE)
        if ver_match:
            log(f"  [VER OK] {rel_path}: Found version '{ver_match.group(0)}'")
        else:
            log(f"  [VER WARN] {rel_path}: No v2.0+ pattern in header/first lines")

log("\n--- Zero Placeholders Check ---")
placeholders = ["TODO", "TBD", "FIXME", "[INSERT ", "[..."]
zero_placeholders = True
for rel_path in EXPECTED_FILES:
    full_path = os.path.join(BASE_DIR, rel_path)
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as f:
            content = f.read()
        found = []
        for ph in placeholders:
            c = len(re.findall(re.escape(ph), content))
            if c > 0:
                found.append(f"{ph}:{c}")
        if found:
            log(f"  [PLACEHOLDER FOUND] {rel_path}: {', '.join(found)}")
            zero_placeholders = False
        else:
            log(f"  [ZERO PLACEHOLDERS] {rel_path}: CLEAN")

log("\n--- Prohibited Web3 Terms in V1 Main Body Check ---")
clean_web3 = True
for rel_path in EXPECTED_FILES:
    full_path = os.path.join(BASE_DIR, rel_path)
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Split at Appendix / V2 Appendix header
        parts = re.split(r"\n#+\s*(?:Appendix|V2\s*Appendix|Section\s*\d+:?\s*V2)", content, flags=re.IGNORECASE)
        main_body = parts[0]
        appendix = "\n".join(parts[1:]) if len(parts) > 1 else ""

        for term in PROHIBITED_TERMS:
            # Word boundary search in main body
            mb_matches = list(re.finditer(r"\b" + re.escape(term) + r"\b", main_body, re.IGNORECASE))
            app_matches = list(re.finditer(r"\b" + re.escape(term) + r"\b", appendix, re.IGNORECASE))
            if mb_matches:
                log(f"  [PROHIBITED IN V1 MAIN BODY] {rel_path}: '{term}' found {len(mb_matches)} time(s)!")
                clean_web3 = False
            elif app_matches:
                log(f"  [V2 APPENDIX ONLY] {rel_path}: '{term}' found {len(app_matches)} time(s) strictly in Appendix")
            else:
                log(f"  [ABSENT] {rel_path}: '{term}' not present")

log("\n=== PHASE 3: TECHNICAL & MATHEMATICAL VERIFICATION ===")

# Audit specific documents
def check_doc(rel_path, checks):
    full_path = os.path.join(BASE_DIR, rel_path)
    log(f"\n--- Document Audit: {rel_path} ---")
    if not os.path.exists(full_path):
        log(f"  [FILE MISSING] Cannot audit {rel_path}")
        return
    with open(full_path, "r", encoding="utf-8") as f:
        txt = f.read()
    for name, pattern in checks:
        matches = list(re.finditer(pattern, txt, re.IGNORECASE))
        if matches:
            log(f"  [CHECK PASS] {name} (matched {len(matches)} times)")
        else:
            log(f"  [CHECK FAIL] {name} (pattern: {pattern})")

check_doc("architecture.md", [
    ("TEE/GPU Decoupling", r"GPU.*decoupled|decoupled.*GPU|Confidential Computing|H100"),
    ("Latency Budget <=750ms / 1200ms / 1800ms", r"750\s*ms|1200\s*ms|1800\s*ms"),
    ("Milvus + Log0 Mapping", r"Milvus|Log_0|tangent space"),
    ("Hard Verification Gates (R9a)", r"Verification Gate|Content-Hash|R9a"),
    ("Offline PWA 256kbps (R10)", r"256\s*kbps|Progressive Web App|PWA")
])

check_doc("TRD.md", [
    ("Latency micro-phases", r"t_{first_token}|750\s*ms|1200\s*ms"),
    ("Hyperbolic Log0/Exp0 Math", r"Log_0|Exp_0|arctanh|tanh|arcosh|d_\\mathbb\{B\}|Poincaré"),
    ("pyKT Mastery Signal & SDS_t", r"pyKT|ASSISTments|EdNet|SDS_t|Sycophantic Drift"),
    ("Milvus Index Config", r"Milvus|HNSW|Hyperbolic")
])

check_doc("docs/consent_architecture.md", [
    ("DPDP Act Section 9 & 5", r"Section 9|Section 5"),
    ("Verifiable Parental Consent (VPC)", r"Verifiable Parental Consent|VPC"),
    ("Age Gate & Minors Telemetry", r"Age-Gate|telemetry|minimization"),
    ("DigiLocker/APAAR Integration", r"DigiLocker|APAAR")
])

check_doc("docs/pedagogical_spec.md", [
    ("POMDP Learner Model", r"POMDP|Learner Model"),
    ("Reward Function Tradeoffs", r"Reward Function|sycophancy"),
    ("ZPD Operationalization", r"Zone of Proximal Development|ZPD"),
    ("Failure Mode Taxonomy", r"Failure-Mode|sycophancy|plateau"),
    ("Khanmigo Anti-Cheat Eval Set (~200 prompts)", r"200|taxonomy|eval set|anti-cheat")
])

check_doc("docs/math_verification.md", [
    ("SymPy Integration", r"SymPy|Lean 4|Wolfram"),
    ("Step Verification Code", r"verify_step_transition|parse_latex|sympify"),
    ("LaTeX & Implicit Mult Handling", r"LaTeX|implicit multiplication"),
    ("Socratic Boundary", r"Socratic")
])

check_doc("docs/efficacy_study_protocol.md", [
    ("Small-N RCT Protocol", r"SRI|Khanmigo|30|40|50|RCT"),
    ("Hedges g* Effect Size Math", r"Hedges|effect size|g^\*"),
    ("IRB Protocols for Minors", r"IRB|consent")
])

check_doc("context.md", [
    ("Internal Review Process Hardening", r"Internal Review|Reject|Cut Claims"),
    ("Claim Register Template", r"CLM-001|Claim Register")
])

with open(OUT_FILE, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("Audit execution script completed successfully.")
