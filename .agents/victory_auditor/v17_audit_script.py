import os
import re

project_root = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"
target_files = [
    "validation_report.md",
    "review_analysis.md",
    "PRD.md",
    "TRD.md",
    "architecture.md",
    "Roadmap.md",
    "State.md",
    "context.md"
]

print("=== PHASE A: TIMELINE & DELIVERABLE VERIFICATION ===")
file_existence = {}
version_checks = {}

for f in target_files:
    full_path = os.path.join(project_root, f)
    exists = os.path.exists(full_path)
    file_existence[f] = exists
    if exists:
        with open(full_path, "r", encoding="utf-8") as file:
            content = file.read()
            # check version v1.7.0 in first 20 lines
            lines = content.splitlines()[:25]
            v_match = re.search(r"v?1\.7\.0", "\n".join(lines), re.IGNORECASE)
            version_checks[f] = v_match.group(0) if v_match else "NOT FOUND in header"
    else:
        version_checks[f] = "FILE MISSING"

print("File Existence:")
for f, ex in file_existence.items():
    print(f"  {f}: {'EXISTS' if ex else 'MISSING'}")

print("\nVersion Header Checks:")
for f, ver in version_checks.items():
    print(f"  {f}: {ver}")

print("\n=== PHASE B: REQUIREMENT & ACCEPTANCE CRITERIA AUDIT ===")

# 1. Validation Report 25 Claims Audit
val_report_path = os.path.join(project_root, "validation_report.md")
claims_found = {}
if os.path.exists(val_report_path):
    with open(val_report_path, "r", encoding="utf-8") as f:
        val_text = f.read()
    
    for i in range(1, 26):
        # search for claim i header or item
        patterns = [
            f"Improvement {i}[:\\s]",
            f"Claim {i}[:\\s]",
            f"### {i}\\.",
            f"### Improvement {i}",
            f"### Claim {i}",
            f"\\| {i} \\|"
        ]
        found = False
        for p in patterns:
            if re.search(p, val_text, re.IGNORECASE):
                found = True
                break
        claims_found[i] = found

print(f"validation_report.md 25 Improvements Coverage: {sum(claims_found.values())}/25 found")
missing_claims = [i for i, f in claims_found.items() if not f]
if missing_claims:
    print(f"  Missing claims: {missing_claims}")

# Check verdicts & citations in validation_report.md
verdicts_in_val = len(re.findall(r"(VERIFIED|PARTIALLY VERIFIED|UNVERIFIED|FALSE)", val_text))
citations_in_val = len(re.findall(r"(CVE-\d+-\d+|http|arXiv|GitHub|RFC|Paper|Documentation|Official)", val_text, re.IGNORECASE))
print(f"Verdicts found in validation_report.md: {verdicts_in_val}")
print(f"Citations found in validation_report.md: {citations_in_val}")

# 2. Nexus zkVM Deprecation
nexus_active_refs = []
for f in target_files:
    full_path = os.path.join(project_root, f)
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as file:
            content = file.read()
            for line_idx, line in enumerate(content.splitlines(), 1):
                if "nexus" in line.lower():
                    # check if active or deprecated note
                    if not any(k in line.lower() for k in ["deprecated", "deprecate", "replaced", "former", "was nexus", "stwo m31 only", "superseded"]):
                        nexus_active_refs.append((f, line_idx, line.strip()))

print(f"\nActive Nexus zkVM References: {len(nexus_active_refs)}")
for ref in nexus_active_refs:
    print(f"  {ref[0]}:{ref[1]} -> {ref[2]}")

# 3. SealPIR / OnionPIR Deprecation
pir_active_refs = []
for f in target_files:
    full_path = os.path.join(project_root, f)
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as file:
            content = file.read()
            for line_idx, line in enumerate(content.splitlines(), 1):
                if any(k in line.lower() for k in ["sealpir", "onionpir"]):
                    if not any(k in line.lower() for k in ["deprecated", "deprecate", "replaced", "former", "slas violation", "14-75s", "tee-oram", "superseded"]):
                        pir_active_refs.append((f, line_idx, line.strip()))

print(f"\nActive SealPIR/OnionPIR References: {len(pir_active_refs)}")
for ref in pir_active_refs:
    print(f"  {ref[0]}:{ref[1]} -> {ref[2]}")

# 4. 70B in 32GB RAM Myth Correction
print("\nChecking 70B Myth Corrections across docs:")
for f in target_files:
    full_path = os.path.join(project_root, f)
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as file:
            content = file.read()
            if "70b" in content.lower() and "32gb" in content.lower():
                print(f"  {f} mentions 70B and 32GB")

# 5. Bittensor Subnet 42 vs 59
print("\nChecking Bittensor Subnet 59 and 42 usage:")
for f in target_files:
    full_path = os.path.join(project_root, f)
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as file:
            content = file.read()
            sn42 = len(re.findall(r"subnet\s*42|sn42", content, re.IGNORECASE))
            sn59 = len(re.findall(r"subnet\s*59|sn59", content, re.IGNORECASE))
            print(f"  {f}: SN42 mentions={sn42}, SN59 mentions={sn59}")

# 6. DigiLocker 700M+
print("\nChecking DigiLocker user count:")
for f in target_files:
    full_path = os.path.join(project_root, f)
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as file:
            content = file.read()
            dl_300m = len(re.findall(r"300\s*m", content, re.IGNORECASE))
            dl_700m = len(re.findall(r"700\s*m", content, re.IGNORECASE))
            print(f"  {f}: '300M' mentions={dl_300m}, '700M' mentions={dl_700m}")

# 7. ABC B2B Portal
print("\nChecking ABC Integration Strategy:")
for f in target_files:
    full_path = os.path.join(project_root, f)
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as file:
            content = file.read()
            if "abc" in content.lower():
                b2b = "white-label" in content.lower() or "b2b" in content.lower() or "accreditation" in content.lower()
                print(f"  {f}: ABC present, B2B/white-label portal mentioned: {b2b}")
