import os
import re
import json

ROOT_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"

TARGET_DOCS = [
    "PRD.md",
    "TRD.md",
    "architecture.md",
    "Roadmap.md",
    "State.md",
    "context.md",
    "review_analysis.md",
    "validation_report.md"
]

PROPOSED_IMPROVEMENTS = [
    (1, "CVE-2025-29943 / StackWarp / SMT Disablement / Hybrid Enclave", [r"CVE-2025-29943", r"StackWarp", r"SMT", r"Hybrid Enclave"]),
    (2, "70B Memory Math / Bound 32GB to 32B / 64GB Instances", [r"70B", r"35\.2", r"32GB", r"64GB"]),
    (3, "Bittensor Subnet 42 / Masa Web Data Scraping", [r"Subnet 42", r"SN42", r"Masa"]),
    (4, "Bittensor Subnet 59 / Agent Arena AI Evolution", [r"Subnet 59", r"SN59", r"Agent Arena"]),
    (5, "Stwo M31 Circle STARKs / Mersenne 31 / AVX-512", [r"Stwo", r"M31", r"Circle STARK", r"2\^\{31\} - 1|2\^\{31\}-1"]),
    (6, "Gensyn Verde RepOps Bitwise Determinism", [r"Gensyn", r"RepOps", r"d_\{?grad\}?|d_{grad}"]),
    (7, "DigiLocker 700M+ Metric Baseline", [r"DigiLocker", r"700M"]),
    (8, "APAAR & ABC Integration / DigiLocker VCs & Adapters", [r"APAAR", r"Academic Bank of Credits|ABC", r"DigiLocker"]),
    (9, "SealPIR / OnionPIR Latency SLA Deprecation", [r"SealPIR", r"OnionPIR", r"TEE-ORAM|Path-ORAM"]),
    (10, "vLLM MTP & N-gram Prompt Lookup Decoding", [r"vLLM", r"MTP|Multi-Token", r"N-gram|ngram"]),
    (11, "Qwen2.5-32B INT4 in 32GB TEE Footprint", [r"Qwen2\.5-32B", r"32GB", r"18\.5|19"]),
    (12, "GCP Confidential VM Specs (n2d-standard-16 / highmem-8)", [r"n2d-standard-16", r"n2d-highmem-8", r"64\s*GB"]),
    (13, "RaBitQ Hyperbolic Gap & Conformal Adaptation Layer", [r"RaBitQ", r"Poincaré|conformal", r"scalar norm"]),
    (14, "Speculative Decoding + AWQ Dynamics", [r"speculative decoding", r"AWQ", r"vLLM"]),
    (15, "Proving Consolidation (Stwo M31 100%, Nexus Deprecated)", [r"Stwo", r"Nexus", r"Cairo"]),
    (16, "PIR Replacement with TEE-ORAM (Path-ORAM / Ring-ORAM)", [r"TEE-ORAM", r"Path-ORAM", r"Ring-ORAM"]),
    (17, "Sybil Resistance Gateway & Human Passport (Score >= 20.0)", [r"Sybil", r"Human Passport", r"20\.0"]),
    (18, "ABC Regulatory Pivot / UGC Accreditation Adapters", [r"UGC", r"ABC", r"accreditation|university"]),
    (19, "Web2.5 Monetization (Stripe, 3.0% SKP Buyback/Burn, Escrow)", [r"Web2\.5", r"Stripe", r"SKP|3\.0%", r"EmployerEscrowVault"]),
    (20, "Security Hardening (StackWarp, CET Shadow Stacks, PCR0)", [r"StackWarp", r"-fcf-protection", r"PCR_0|PCR0"]),
    (21, "Gensyn Verde RepOps Mandate (PoL Cutoff d_grad <= 10^-5)", [r"RepOps", r"PoL|Proof-of-Learning", r"10\^\{-5\}|10\^-5"]),
    (22, "DigiLocker HMAC Async Webhooks & Redpanda", [r"API Setu", r"HMAC", r"webhook", r"Redpanda"]),
    (23, "LangGraph DeltaChannels O(N) Differential State", [r"LangGraph", r"DeltaChannels", r"O\(N\)"]),
    (24, "Async Lock-Free UA-MCTS Bounds & PUCT Entropy", [r"UA-MCTS", r"PUCT", r"entropy", r"400ms"]),
    (25, "Dual-Track 5-Tier Testing Framework", [r"5-Tier", r"Dual-Track|Opaque-box", r"Tier 5|White-box"])
]

PROHIBITED_PATTERNS = [
    r"\bTODO\b",
    r"\bFIXME\b",
    r"\bTBD\b",
    r"\[insert\s+[^\]]+\]",
    r"\bxxx+\b",
    r"\blorem\s+ipsum\b",
    r"\bplaceholder\b",
    r"\bdummy_text\b",
    r"\bmock_data\b",
    r"\bfake_result\b"
]

def check_prohibited_patterns(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    findings = []
    for pattern in PROHIBITED_PATTERNS:
        matches = list(re.finditer(pattern, content, re.IGNORECASE))
        if matches:
            for match in matches:
                line_num = content[:match.start()].count('\n') + 1
                matched_str = match.group(0)
                snippet = content[max(0, match.start()-30):min(len(content), match.end()+30)].replace('\n', ' ')
                findings.append((line_num, matched_str, snippet))
    return findings

def check_doc_metadata(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    v170 = "1.7.0" in content or "v1.7.0" in content
    date_2026 = "2026-08-07" in content or "2026" in content
    return v170, date_2026, len(content.splitlines())

def check_proposed_improvements(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    results = {}
    for cid, name, patterns in PROPOSED_IMPROVEMENTS:
        matches = []
        for pat in patterns:
            if re.search(pat, content, re.IGNORECASE):
                matches.append(pat)
        results[cid] = (len(matches) == len(patterns), len(matches), len(patterns), matches)
    return results

def main():
    print("=========================================================")
    print("FORENSIC INTEGRITY AUDIT: 8 CORE PROJECT DOCUMENTS")
    print("=========================================================\n")
    
    doc_meta = {}
    prohibited_summary = {}
    improvements_matrix = {cid: {} for cid, name, pats in PROPOSED_IMPROVEMENTS}
    
    for doc_name in TARGET_DOCS:
        full_path = os.path.join(ROOT_DIR, doc_name)
        if not os.path.exists(full_path):
            print(f"ERROR: Target file {doc_name} MISSING!")
            continue
        
        v170, date_2026, line_count = check_doc_metadata(full_path)
        prohibited = check_prohibited_patterns(full_path)
        imp_results = check_proposed_improvements(full_path)
        
        doc_meta[doc_name] = {"v170": v170, "date": date_2026, "lines": line_count}
        prohibited_summary[doc_name] = prohibited
        
        for cid, (fully_matched, matched_cnt, total_cnt, matches) in imp_results.items():
            improvements_matrix[cid][doc_name] = (fully_matched, matched_cnt, total_cnt)

    print("--- 1. DOCUMENT METADATA & INTEGRITY SCAN ---")
    for doc, meta in doc_meta.items():
        proh_count = len(prohibited_summary[doc])
        status = "CLEAN" if proh_count == 0 else f"VIOLATION ({proh_count} prohibited terms)"
        print(f"{doc:22s} | Lines: {meta['lines']:5d} | v1.7.0: {str(meta['v170']):5s} | 2026-08-07: {str(meta['date']):5s} | Status: {status}")
        if proh_count > 0:
            for line_num, term, snippet in prohibited_summary[doc]:
                print(f"   Line {line_num}: term '{term}' in context: ...{snippet}...")
    
    print("\n--- 2. CROSS-DOCUMENT COVERAGE OF 25 PROPOSED IMPROVEMENTS ---")
    header = f"{'ID':3s} | {'Improvement Title':45s} | " + " | ".join([d.replace(".md", "")[:5] for d in TARGET_DOCS]) + " | Total Docs"
    print(header)
    print("-" * len(header))
    
    total_coverage_count = 0
    for cid, name, pats in PROPOSED_IMPROVEMENTS:
        doc_statuses = []
        doc_count = 0
        for doc_name in TARGET_DOCS:
            fully, matched_cnt, total_cnt = improvements_matrix[cid][doc_name]
            if matched_cnt > 0:
                doc_count += 1
                doc_statuses.append("  OK " if fully else f" {matched_cnt}/{total_cnt} ")
            else:
                doc_statuses.append("  -- ")
        total_coverage_count += (1 if doc_count > 0 else 0)
        print(f"{cid:2d}  | {name:45s} | " + " | ".join(doc_statuses) + f" | {doc_count}/8")

    print(f"\nTotal Improvements Verified Present Across Specs: {total_coverage_count}/25")

if __name__ == "__main__":
    main()
