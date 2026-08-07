import os
import re
import sys

# Ensure UTF-8 output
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

output_file = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\.agents\teamwork_preview_challenger_m5_2\checker_output.txt"

with open(output_file, 'w', encoding='utf-8') as out:
    def log(msg=""):
        out.write(msg + "\n")
        print(msg)

    log("================================================================================")
    log("CHECK 1: VERSION TAGS & CROSS-DOCUMENT VERSION ALIGNMENT")
    log("================================================================================")

    target_versions = {
        "architecture.md": "1.6.0",
        "PRD.md": "1.5.0",
        "TRD.md": "1.5.0",
        "Roadmap.md": "1.4.0",
        "State.md": "1.6.0",
        "context.md": "1.6.0",
        "review_analysis.md": "N/A" # review analysis is synthesis report
    }

    for name, text in contents.items():
        log(f"\n--- Document Header Version Check: {name} ---")
        lines = text.splitlines()
        header_ver = None
        for i, line in enumerate(lines[:25]):
            if "Document Version" in line or "Version" in line:
                log(f"  Line {i+1}: {line.strip()}")
                m = re.search(r'\b\d+\.\d+\.\d+\b', line)
                if m:
                    header_ver = m.group(0)
        expected = target_versions.get(name)
        if expected and expected != "N/A":
            if header_ver == expected:
                log(f"  [PASS] {name} header version matches expected v{expected}")
            else:
                log(f"  [FAIL] {name} header version is v{header_ver}, expected v{expected}")

    log("\n--- References to Document Versions across Files ---")
    doc_patterns = [
        r'(architecture\.md|PRD\.md|TRD\.md|Roadmap\.md|State\.md|context\.md|review_analysis\.md)\s*(?:\(v?[\d\.]+\)|v?[\d\.]+)?',
        r'v\d+\.\d+\.\d+'
    ]

    for name, text in contents.items():
        log(f"\nScanning version mentions in {name}:")
        lines = text.splitlines()
        for idx, line in enumerate(lines, 1):
            # find mentions of other docs with versions or standalone versions
            if re.search(r'(architecture|PRD|TRD|Roadmap|State|context|review_analysis).*(v\d+\.\d+\.\d+|\d+\.\d+\.\d+)', line, re.IGNORECASE):
                log(f"  L{idx}: {line.strip()}")

    log("\n================================================================================")
    log("CHECK 2: INTERNAL & CROSS SECTION REFERENCES")
    log("================================================================================")

    # 1. Gather all headers in each document
    headers_by_doc = {}
    for name, text in contents.items():
        headers_by_doc[name] = []
        lines = text.splitlines()
        for idx, line in enumerate(lines, 1):
            if line.startswith('#'):
                # Extract header text and clean
                header_text = line.lstrip('#').strip()
                headers_by_doc[name].append((idx, header_text))

    log("\n--- Document Header Summary ---")
    for name, hdrs in headers_by_doc.items():
        log(f"{name}: {len(hdrs)} headers extracted.")

    # 2. Extract section symbol references like §X.Y, Section X.Y, Item X, Decision X, Feature F_X, Module X
    ref_patterns = [
        r'§\s*\d+(?:\.\d+)*',
        r'Section\s+\d+(?:\.\d+)*',
        r'Item\s+\d+',
        r'Decision\s+\d+',
        r'Feature\s+[A-Z0-9_\-]+',
        r'Module\s+[A-Z0-9_\-]+',
    ]

    all_refs_by_doc = {}
    for name, text in contents.items():
        all_refs_by_doc[name] = []
        lines = text.splitlines()
        for idx, line in enumerate(lines, 1):
            # check § references
            section_refs = re.findall(r'§\s*\d+(?:\.\d+)*', line)
            sec_name_refs = re.findall(r'Section\s+\d+(?:\.\d+)*', line, re.IGNORECASE)
            item_refs = re.findall(r'Item\s+\d+', line, re.IGNORECASE)
            decision_refs = re.findall(r'Decision\s+\d+', line, re.IGNORECASE)
            feature_refs = re.findall(r'Feature\s+[A-Za-z0-9_\-]+', line, re.IGNORECASE)
            
            combined = section_refs + sec_name_refs + item_refs + decision_refs + feature_refs
            if combined:
                all_refs_by_doc[name].append((idx, line.strip(), combined))

    log("\n--- Section Cross-References Found ---")
    for name, refs in all_refs_by_doc.items():
        log(f"\n{name} ({len(refs)} lines with refs):")
        for idx, line_str, ref_list in refs[:10]: # print first 10
            log(f"  L{idx}: refs={ref_list} | line: {line_str}")

    log("\n================================================================================")
    log("CHECK 3: SLA FIGURES & METRIC EQUIVALENCE")
    log("================================================================================")

    metrics_to_search = [
        "t_first_token", "PoTI", "d_grad", "M(t)", 
        "latency", "throughput", "RTO", "RPO", "availability", "uptime",
        "context window", "batch size", "precision", "failover", "p99", "p95",
        "SLA"
    ]

    for metric in metrics_to_search:
        log(f"\n--- Metric / SLA Term: {metric} ---")
        for name, text in contents.items():
            lines = text.splitlines()
            for idx, line in enumerate(lines, 1):
                if re.search(r'\b' + re.escape(metric) + r'\b', line, re.IGNORECASE):
                    log(f"  [{name} L{idx}]: {line.strip()}")

print("Initial analysis script written and executed.")
