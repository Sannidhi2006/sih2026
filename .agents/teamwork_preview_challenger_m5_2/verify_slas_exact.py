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
print("CHECK 3: SLA FIGURES AND QUANTITATIVE METRIC VERIFICATION")
print("================================================================================")

sla_definitions = {
    "t_first_token": [r't_first_token[^\n]*', r'first-token[^\n]*', r'first token[^\n]*'],
    "PoTI": [r'PoTI[^\n]*', r'proof of socratic[^\n]*'],
    "d_grad": [r'd_grad[^\n]*', r'd_{\\text{grad}}[^\n]*', r'gradient drift[^\n]*'],
    "M(t)": [r'M\(t\)[^\n]*', r'misinformation[^\n]*'],
    "Turn SLA": [r'turn sla[^\n]*', r'1\.8s[^\n]*', r'turn interaction[^\n]*'],
    "MCTS Timeout": [r'timeout[^\n]*400ms[^\n]*', r'400ms[^\n]*', r'mcts[^\n]*ms[^\n]*'],
    "PIR Query SLA": [r'sealpir[^\n]*', r'pir[^\n]*65ms[^\n]*', r'65ms[^\n]*'],
    "FHE Probe SLA": [r'fhe[^\n]*150ms[^\n]*', r'150ms[^\n]*', r'50ms[^\n]*probe[^\n]*'],
    "TLSNotary SLA": [r'tlsnotary[^\n]*3\.5s[^\n]*', r'3\.5s[^\n]*'],
    "DigiLocker SLA": [r'digilocker[^\n]*500ms[^\n]*', r'500ms[^\n]*'],
    "Stwo STARK SLA": [r'stwo[^\n]*2\.0s[^\n]*', r'stwo[^\n]*1\.8s[^\n]*'],
    "Nexus zkVM SLA": [r'nexus[^\n]*15\.0s[^\n]*', r'15\.0s[^\n]*'],
    "HyperspaceDB SLA": [r'hyperspacedb[^\n]*15\.0ms[^\n]*', r'15\.0ms[^\n]*'],
    "SKP Token %": [r'\bgamma_{\text{skp}}[^\n]*', r'3\.0%[^\n]*', r'skp token[^\n]*'],
    "Availability/Uptime": [r'99\.\d+%[^\n]*', r'availability[^\n]*', r'uptime[^\n]*'],
    "RTO/RPO": [r'RTO[^\n]*', r'RPO[^\n]*']
}

for sla_name, patterns in sla_definitions.items():
    print(f"\n=========================================")
    print(f"SLA PARAMETER: {sla_name}")
    print(f"=========================================")
    for doc_name, text in contents.items():
        lines = text.splitlines()
        found_matches = []
        for idx, line in enumerate(lines, 1):
            for pat in patterns:
                if re.search(pat, line, re.IGNORECASE):
                    found_matches.append((idx, line.strip()))
                    break
        if found_matches:
            print(f"  [{doc_name}] ({len(found_matches)} matches):")
            for line_num, line_str in found_matches:
                print(f"    L{line_num}: {line_str}")
        else:
            print(f"  [{doc_name}]: NOT MENTIONED")

