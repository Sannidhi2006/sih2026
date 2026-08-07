import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

docs = {
    "architecture.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md",
    "PRD.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md",
    "TRD.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md",
    "Roadmap.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\Roadmap.md",
    "State.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\State.md",
    "context.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\context.md",
    "review_analysis.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\review_analysis.md"
}

contents = {}
for name, path in docs.items():
    with open(path, 'r', encoding='utf-8') as f:
        contents[name] = f.read()

print("================================================================================")
print("COMPREHENSIVE SLA & METRIC EXTRACTOR ACROSS ALL 7 DOCUMENTS")
print("================================================================================")

# List of target SLA metrics we want to analyze:
# 1. t_first_token
# 2. PoTI
# 3. d_grad
# 4. M(t)
# 5. Turn SLA (turn execution time, dialogue latency)
# 6. MCTS timeout
# 7. SealPIR / PIR SLA
# 8. FHE probing SLA / overhead
# 9. TLSNotary SLA
# 10. DigiLocker API Setu SLA
# 11. Stwo M31 proving time SLA
# 12. Nexus zkVM proving time SLA
# 13. HyperspaceDB vector query SLA
# 14. SKP Royalty / Token % (gamma_skp)
# 15. Availability / Uptime / Latency SLAs

target_metrics = [
    ("t_first_token", r't_first_token|first-token|first token'),
    ("PoTI", r'PoTI|Proof of Socratic|Socratic Turn Index'),
    ("d_grad", r'd_grad|d_{\\text{grad}}|gradient drift'),
    ("M(t)", r'M\(t\)|Misinformation'),
    ("Turn SLA", r'turn\s+sla|\b1\.8s\b|\b1\.8\s*sec'),
    ("UA-MCTS Timeout", r'400ms|mcts[^\n]*timeout'),
    ("PIR Query SLA", r'65ms|sealpir[^\n]*sla|pir[^\n]*sla'),
    ("FHE Probe SLA", r'150ms|50ms[^\n]*probe|fhe[^\n]*sla'),
    ("TLSNotary SLA", r'3\.5s|tlsnotary[^\n]*sla'),
    ("DigiLocker SLA", r'500ms|digilocker[^\n]*sla'),
    ("Stwo STARK SLA", r'stwo[^\n]*sla|\b2\.0s\b|\b1\.8s\b[^\n]*stwo'),
    ("Nexus zkVM SLA", r'nexus[^\n]*sla|\b15\.0s\b|15s'),
    ("HyperspaceDB SLA", r'hyperspacedb[^\n]*sla|\b15\.0ms\b|15ms'),
    ("SKP Token %", r'gamma_{\text{skp}}|\b3\.0%\b|\b2\.5%\b')
]

sla_table = {}

for label, pattern in target_metrics:
    sla_table[label] = {}
    for doc_name, text in contents.items():
        sla_table[label][doc_name] = []
        for idx, line in enumerate(text.splitlines(), 1):
            if re.search(pattern, line, re.IGNORECASE):
                sla_table[label][doc_name].append((idx, line.strip()))

for label in sla_table:
    print(f"\n================================================================================")
    print(f"METRIC / SLA: {label}")
    print(f"================================================================================")
    for doc_name in docs:
        entries = sla_table[label][doc_name]
        if entries:
            print(f"  [{doc_name}] ({len(entries)} occurrences):")
            for idx, line_str in entries:
                print(f"    L{idx}: {line_str}")
        else:
            print(f"  [{doc_name}]: None found")

