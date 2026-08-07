import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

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

print("=== CROSS-DOCUMENT CONSISTENCY AUDIT ===")

# Check Deferred Items (NTKT residual stream probing, FHE timelines)
print("\n--- 1. DEFERRED ITEMS CONSISTENCY ---")
for f in target_files:
    path = os.path.join(project_root, f)
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()
        ntkt_deferred = "deferred" in content.lower() and "ntkt" in content.lower()
        fhe_deferred = "deferred" in content.lower() and "fhe" in content.lower()
        print(f"  {f}: NTKT deferred note: {ntkt_deferred}, FHE deferred note: {fhe_deferred}")

# Check Cairo / ZK Prover consistency
print("\n--- 2. PROVING SUBSTRATE CONSISTENCY ---")
for f in target_files:
    path = os.path.join(project_root, f)
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()
        stwo_present = "stwo" in content.lower() or "m31" in content.lower()
        nexus_active = False
        for line in content.splitlines():
            if "nexus" in line.lower() and not any(d in line.lower() for d in ["deprecat", "eliminat", "replace", "removed", "former", "redundant", "legacy", "no longer", "supersed"]):
                nexus_active = True
        print(f"  {f}: Stwo/M31 present: {stwo_present}, Active Nexus zkVM: {nexus_active}")

# Check PIR consistency
print("\n--- 3. PIR / TEE-ORAM CONSISTENCY ---")
for f in target_files:
    path = os.path.join(project_root, f)
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()
        oram_present = "oram" in content.lower()
        sealpir_active = False
        for line in content.splitlines():
            if any(p in line.lower() for p in ["sealpir", "onionpir"]) and not any(d in line.lower() for d in ["deprecat", "eliminat", "replace", "removed", "legacy", "violation", "14-75s", "former", "supersed"]):
                sealpir_active = True
        print(f"  {f}: TEE-ORAM present: {oram_present}, Active SealPIR/OnionPIR: {sealpir_active}")

# Check SLA Targets consistency
print("\n--- 4. SLA TARGETS CONSISTENCY ---")
slas = ["1.8s", "100ms", "2.0s"]
for f in target_files:
    path = os.path.join(project_root, f)
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()
        found_slas = [s for s in slas if s in content.lower()]
        print(f"  {f}: Key SLA targets present: {found_slas}")

