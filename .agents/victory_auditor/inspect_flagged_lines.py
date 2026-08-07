import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

project_root = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"

print("--- Inspecting 'nexus' lines in validation_report.md, review_analysis.md, TRD.md ---")
for f in ["validation_report.md", "review_analysis.md", "TRD.md"]:
    path = os.path.join(project_root, f)
    with open(path, "r", encoding="utf-8") as file:
        for idx, line in enumerate(file.readlines(), 1):
            if "nexus" in line.lower():
                print(f"{f}:{idx} -> {line.strip()}")

print("\n--- Inspecting 'sealpir' / 'onionpir' lines in validation_report.md, review_analysis.md, TRD.md, architecture.md ---")
for f in ["validation_report.md", "review_analysis.md", "TRD.md", "architecture.md"]:
    path = os.path.join(project_root, f)
    with open(path, "r", encoding="utf-8") as file:
        for idx, line in enumerate(file.readlines(), 1):
            if any(p in line.lower() for p in ["sealpir", "onionpir"]):
                print(f"{f}:{idx} -> {line.strip()}")

