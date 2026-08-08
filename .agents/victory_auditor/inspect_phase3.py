import os
import re

BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"

def extract_section(file_path, keyword, max_lines=40):
    full_path = os.path.join(BASE_DIR, file_path)
    if not os.path.exists(full_path):
        return f"FILE MISSING: {file_path}"
    with open(full_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    matching_idx = []
    for idx, line in enumerate(lines):
        if re.search(keyword, line, re.IGNORECASE):
            matching_idx.append(idx)
            
    if not matching_idx:
        return f"KEYWORD '{keyword}' NOT FOUND IN {file_path}"
        
    res = []
    for m_idx in matching_idx[:3]: # first 3 matches
        start = max(0, m_idx - 2)
        end = min(len(lines), m_idx + max_lines)
        res.append(f"--- Match around line {m_idx+1} in {file_path} ---")
        res.extend(lines[start:end])
        res.append("\n" + "="*50 + "\n")
    return "".join(res)

out = []

out.append("=== 1. TEE/GPU SPLIT LATENCY BREAKDOWN AUDIT ===")
out.append(extract_section("architecture.md", "Micro-Phase Latency Breakdown|SLA Budget", max_lines=35))
out.append(extract_section("TRD.md", "t_{first_token}|Turn SLA", max_lines=35))

out.append("=== 2. MILVUS HYPERBOLIC PROJECTION FORMULAS AUDIT ===")
out.append(extract_section("TRD.md", "Log_0|Exp_0|Poincar", max_lines=35))
out.append(extract_section("architecture.md", "Log_0|Exp_0|Poincar", max_lines=35))

out.append("=== 3. PYKT & NTKT SCOPING AUDIT ===")
out.append(extract_section("TRD.md", "pyKT|ASSISTments|SDS_t", max_lines=35))
out.append(extract_section("architecture.md", "pyKT|ASSISTments|SDS_t", max_lines=35))

out.append("=== 4. DPDP ACT SECTIONS AUDIT ===")
out.append(extract_section("docs/consent_architecture.md", "Section 9|Section 5|VPC", max_lines=35))

out.append("=== 5. SYMPY CAS STEP VERIFICATION LOGIC AUDIT ===")
out.append(extract_section("docs/math_verification.md", "verify_step_transition|parse_latex|def verify", max_lines=50))

out.append("=== 6. ANTI-CHEAT EVAL SET TAXONOMY AUDIT ===")
out.append(extract_section("docs/pedagogical_spec.md", "200|Anti-Cheat|refusal|taxonomy", max_lines=45))

out.append("=== 7. OFFLINE PWA 256KBPS BUDGET AUDIT ===")
out.append(extract_section("architecture.md", "256 kbps|PWA|bandwidth budget", max_lines=35))

with open(os.path.join(BASE_DIR, ".agents", "victory_auditor", "phase3_deep_inspection.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out))

print("Phase 3 deep inspection written to phase3_deep_inspection.txt")
