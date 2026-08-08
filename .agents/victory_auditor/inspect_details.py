import os
import re

BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"

files_to_check = [
    "PRD.md",
    "TRD.md",
    "architecture.md",
    "Roadmap.md",
    "ToDo.md",
    "State.md",
    "context.md"
]

prohibited = ["SKP", "Bittensor", "Gensyn", "Learner Data DAO", "EmployerEscrow", "did:polygon", "did:ocid", "Human Passport"]

out = []

out.append("=== PLACEHOLDER LOCATIONS IN ARCHITECTURE.MD ===")
arch_path = os.path.join(BASE_DIR, "architecture.md")
with open(arch_path, "r", encoding="utf-8") as f:
    for line_num, line in enumerate(f, 1):
        if "TODO" in line or "TBD" in line:
            out.append(f"architecture.md:{line_num}: {line.strip()}")

out.append("\n=== PROHIBITED TERM LOCATIONS ACROSS CORE DOCS ===")
for rel_path in files_to_check:
    full_path = os.path.join(BASE_DIR, rel_path)
    with open(full_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    # Find headers to see where V2 Appendix starts
    appendix_line = len(lines) + 1
    for idx, line in enumerate(lines, 1):
        if re.search(r"^#+\s*(?:Appendix|V2\s*Appendix|Section\s*\d+:?\s*V2|V2\s*/\s*Future\s*Work)", line, re.IGNORECASE):
            appendix_line = idx
            break

    out.append(f"\n--- {rel_path} (V2 Appendix starts at line {appendix_line}) ---")
    for idx, line in enumerate(lines, 1):
        for term in prohibited:
            if re.search(r"\b" + re.escape(term) + r"\b", line, re.IGNORECASE):
                location_type = "MAIN BODY (V1)" if idx < appendix_line else "APPENDIX (V2)"
                out.append(f"  [{location_type}] Line {idx}: {term} -> {line.strip()[:120]}")

with open(os.path.join(BASE_DIR, ".agents", "victory_auditor", "prohibited_terms_detail.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out))

print("Detailed inspection written to prohibited_terms_detail.txt")
