import os
import re
import glob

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

print("==================================================")
print("PART 1: VERSION TAGS ANALYSIS")
print("==================================================")

version_regex = re.compile(r'v?\d+\.\d+\.\d+')

for name, text in contents.items():
    print(f"\n--- {name} ---")
    lines = text.splitlines()
    for idx, line in enumerate(lines[:30], 1):
        if 'version' in line.lower() or 'v1.' in line.lower():
            print(f"Line {idx}: {line}")
    
    # Also find all mentions of document versions inside the text
    print("  Internal/Cross Version Mentions:")
    doc_ver_matches = re.findall(r'(architecture|PRD|TRD|Roadmap|State|context|review_analysis|spec[s]?)[\w\.\s\(\)]*?v?\d+\.\d+\.\d+', text, re.IGNORECASE)
    for m in doc_ver_matches[:15]:
        print(f"    - {m}")

print("\n==================================================")
print("PART 2: SLA FIGURES & KEY METRICS PARSING")
print("==================================================")

sla_patterns = [
    r't_first_token[^\n,;\.]*',
    r'PoTI[^\n,;\.]*',
    r'd_grad[^\n,;\.]*',
    r'M\(t\)[^\n,;\.]*',
    r'latency[^\n,;\.]*',
    r'availability[^\n,;\.]*',
    r'uptime[^\n,;\.]*',
    r'RTO[^\n,;\.]*',
    r'RPO[^\n,;\.]*',
    r'throughput[^\n,;\.]*',
    r'accuracy[^\n,;\.]*',
    r'99\.9%[^\n,;\.]*',
    r'99\.99%[^\n,;\.]*',
    r'<=?\s*\d+[\w\.\s%]*',
    r'>=?\s*\d+[\w\.\s%]*',
]

keywords = ['t_first_token', 'PoTI', 'd_grad', 'M(t)', 'SLA', 'latency', 'throughput', 'RTO', 'RPO', 'ms', 'seconds', '99.9%']

sla_findings = {kw: {} for kw in ['t_first_token', 'PoTI', 'd_grad', 'M(t)', 'RTO', 'RPO', 'availability', 'latency', 'throughput']}

for name, text in contents.items():
    lines = text.splitlines()
    for idx, line in enumerate(lines, 1):
        for kw in ['t_first_token', 'PoTI', 'd_grad', 'M(t)', 'RTO', 'RPO', 'availability', 'SLA']:
            if kw.lower() in line.lower():
                if kw not in sla_findings:
                    sla_findings[kw] = {}
                if name not in sla_findings[kw]:
                    sla_findings[kw][name] = []
                sla_findings[kw][name].append((idx, line.strip()))

for kw, doc_map in sla_findings.items():
    print(f"\n--- SLA / METRIC: {kw} ---")
    for name, matches in doc_map.items():
        print(f"  [{name}] ({len(matches)} matches):")
        for line_num, line_str in matches[:5]:
            print(f"    L{line_num}: {line_str}")

