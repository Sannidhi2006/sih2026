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

print("=== MATHEMATICAL FORMULAS AUDIT ===")

keywords = [
    "2^{31}", "2147483647", "stwo", "rabitq", "poincaré", "arctanh", "log_0",
    "path-oram", "ring-oram", "deltachannels", "m_total", "kv_cache", "n2d-standard-16"
]

for f in target_files:
    path = os.path.join(project_root, f)
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()
        print(f"\n==================== {f} ====================")
        lines = content.splitlines()
        for idx, line in enumerate(lines, 1):
            if any(k in line.lower() for k in keywords) or ("$" in line and any(m in line for m in ["2^{31}", "p =", "O(", "Log", "norm"])):
                print(f"Line {idx}: {line.strip()[:140]}")

