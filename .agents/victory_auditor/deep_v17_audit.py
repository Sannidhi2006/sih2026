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

print("=== DEEP AUDIT OF v1.7.0 SPECIFICATIONS ===")

# 1. Nexus zkVM Check
print("\n--- 1. NEXUS ZKVM AUDIT ---")
nexus_active_count = 0
for f in target_files:
    path = os.path.join(project_root, f)
    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()
        for idx, line in enumerate(lines, 1):
            if "nexus" in line.lower():
                is_deprecation = any(word in line.lower() for word in [
                    "deprecat", "eliminat", "replace", "removed", "former", "redundant", "legacy", "no longer", "supersed", "remove"
                ])
                status = 'DEPRECATION NOTE' if is_deprecation else 'ACTIVE REF?!'
                print(f"[{status}] {f}:{idx} -> {line.strip()[:120]}")
                if not is_deprecation:
                    nexus_active_count += 1

print(f"\nTotal Active Nexus zkVM references: {nexus_active_count}")

# 2. SealPIR / OnionPIR Check
print("\n--- 2. SEALPIR / ONIONPIR AUDIT ---")
pir_active_count = 0
for f in target_files:
    path = os.path.join(project_root, f)
    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()
        for idx, line in enumerate(lines, 1):
            if any(word in line.lower() for word in ["sealpir", "onionpir"]):
                is_deprecation = any(word in line.lower() for word in [
                    "deprecat", "eliminat", "replace", "removed", "legacy", "violation", "14-75s", "former", "supersed", "replac"
                ])
                status = 'DEPRECATION NOTE' if is_deprecation else 'ACTIVE REF?!'
                print(f"[{status}] {f}:{idx} -> {line.strip()[:120]}")
                if not is_deprecation:
                    pir_active_count += 1

print(f"\nTotal Active SealPIR/OnionPIR references: {pir_active_count}")

# 3. 70B AWQ in 32GB RAM Myth Check
print("\n--- 3. 70B MODEL MYTH & TEE COMPUTE AUDIT ---")
for f in target_files:
    path = os.path.join(project_root, f)
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()
        if "70b" in content.lower():
            print(f"\n--- Mentions of 70B in {f} ---")
            for idx, line in enumerate(content.splitlines(), 1):
                if "70b" in line.lower():
                    print(f"  Line {idx}: {line.strip()[:130]}")

# 4. Bittensor Subnet 42 vs Subnet 59 Audit
print("\n--- 4. BITTENSOR SUBNET 42 vs 59 AUDIT ---")
for f in target_files:
    path = os.path.join(project_root, f)
    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()
        for idx, line in enumerate(lines, 1):
            if "subnet 42" in line.lower() or "sn42" in line.lower():
                print(f"  SN42 in {f}:{idx} -> {line.strip()[:120]}")

# 5. DigiLocker 700M+ Audit
print("\n--- 5. DIGILOCKER USER COUNT AUDIT ---")
for f in target_files:
    path = os.path.join(project_root, f)
    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()
        for idx, line in enumerate(lines, 1):
            if "digilocker" in line.lower():
                print(f"  DigiLocker in {f}:{idx} -> {line.strip()[:120]}")

# 6. ABC Integration Audit
print("\n--- 6. ABC INTEGRATION AUDIT ---")
for f in target_files:
    path = os.path.join(project_root, f)
    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()
        for idx, line in enumerate(lines, 1):
            if "abc" in line.lower() and any(k in line.lower() for k in ["portal", "accreditation", "white-label", "adapter", "b2b"]):
                print(f"  ABC B2B in {f}:{idx} -> {line.strip()[:120]}")
