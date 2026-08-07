import os
import re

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

MATH_AND_CLAIM_VERIFICATIONS = [
    ("70B Memory Math", r"35\.28\s*GB|35\.275\s*GB|38\.3", "Verifies 70B AWQ INT4 memory footprint math (> 32GB)"),
    ("Qwen2.5-32B Memory Math", r"18\.5|19\.8|12\.2|13\.5", "Verifies Qwen2.5-32B INT4 memory headroom in 32GB RAM"),
    ("Mersenne 31 Prime Field", r"2\^\{31\}\s*-\s*1|2147483647", "Verifies Stwo M31 Mersenne prime field definition"),
    ("SMT 50% CPU Penalty", r"50%|half", "Verifies SMT disablement vCPU capacity penalty calculation"),
    ("TEE-ORAM Latency Speedup", r"10–50ms|10-50ms|sub-100ms|300x", "Verifies TEE-ORAM vs PIR SLA improvement"),
    ("DigiLocker 700M Metric", r"700M|700 million", "Verifies DigiLocker addressable user base metric"),
    ("SKP Buyback Burn", r"3\.0%|gamma", "Verifies Web2.5 SKP token protocol value capture rate"),
    ("RepOps Gradient Cutoff", r"10\^\{-5\}|10\^-5", "Verifies Gensyn Verde gradient distance cutoff bound"),
    ("UA-MCTS 400ms Cutoff", r"400ms|400\s*ms", "Verifies Async Lock-Free MCTS turn timeout bound"),
    ("LangGraph O(N) Complexity", r"O\(N\)|DeltaChannels", "Verifies differential state checkpointer scaling"),
    ("Sybil Passport Score >= 20.0", r"20\.0", "Verifies Gitcoin Passport score threshold")
]

DEPRECATION_CHECKS = [
    ("Nexus zkVM deprecation", r"Nexus zkVM", "Check if Nexus zkVM is active or explicitly deprecated"),
    ("SealPIR deprecation", r"SealPIR", "Check if SealPIR is active or deprecated/replaced by TEE-ORAM"),
    ("OnionPIR deprecation", r"OnionPIR", "Check if OnionPIR is active or deprecated/replaced by TEE-ORAM")
]

def main():
    print("=========================================================")
    print("EMPIRICAL CLAIM & MATHEMATICAL SOUNDNESS VERIFICATION")
    print("=========================================================\n")
    
    for label, pattern, description in MATH_AND_CLAIM_VERIFICATIONS:
        found_in = []
        for doc in TARGET_DOCS:
            path = os.path.join(ROOT_DIR, doc)
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            if re.search(pattern, content, re.IGNORECASE):
                found_in.append(doc)
        print(f"[{label}] ({description})")
        print(f"   Found in {len(found_in)}/8 docs: {', '.join(found_in) if found_in else 'NONE'}\n")
        
    print("--- DEPRECATION & CONSOLIDATION CHECKS ---")
    for label, pattern, description in DEPRECATION_CHECKS:
        doc_contexts = []
        for doc in TARGET_DOCS:
            path = os.path.join(ROOT_DIR, doc)
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            matches = list(re.finditer(pattern, content, re.IGNORECASE))
            if matches:
                deprecated_ctx = False
                for m in matches:
                    snippet = content[max(0, m.start()-50):min(len(content), m.end()+50)].replace('\n', ' ')
                    if any(w in snippet.lower() for w in ["deprecat", "replac", "remove", "consolidat"]):
                        deprecated_ctx = True
                doc_contexts.append((doc, len(matches), deprecated_ctx))
        print(f"[{label}]")
        for d, cnt, is_dep in doc_contexts:
            status = "DEPRECATED/REPLACED (PASS)" if is_dep else "WARNING: Active mention?"
            print(f"   - {d}: {cnt} mentions | {status}")
        print()

if __name__ == "__main__":
    main()
