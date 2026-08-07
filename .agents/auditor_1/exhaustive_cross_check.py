import re

FILES = {
    "arch": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md",
    "prd": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md",
    "trd": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md",
    "state": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\State.md",
    "context": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\context.md",
    "roadmap": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\Roadmap.md",
    "review": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\review_analysis.md"
}

def exhaustive_check():
    print("=== EXHAUSTIVE CROSS-FILE CONSISTENCY & INTEGRITY CHECK ===")
    
    contents = {}
    for name, path in FILES.items():
        with open(path, "r", encoding="utf-8") as f:
            contents[name] = f.read()

    # 1. Version Numbers
    versions = {
        "arch": ("v1.5.0", "1.5.0"),
        "prd": ("v1.4.0", "1.4.0"),
        "trd": ("v1.4.0", "1.4.0"),
        "state": ("v1.5.0", "1.5.0"),
        "context": ("v1.5.0", "1.5.0"),
        "roadmap": ("v1.3.0", "1.3.0"),
        "review": ("v1.0.0", "1.0.0")
    }

    print("\n1. Document Version Alignment:")
    for name, (v_str, v_num) in versions.items():
        present = v_str in contents[name] or v_num in contents[name]
        print(f"[{'PASS' if present else 'FAIL'}] {name}: expected {v_str} or {v_num}")

    # 2. Key Terminology Consistency
    terms = [
        "Stwo M31 Prover",
        "W3C Verifiable Credentials",
        "Open Badges 3.0",
        "Gitcoin / Human Passport",
        "Unique Humanity Score",
        "DigiLocker API Setu",
        "APAAR",
        "Agentic BKT",
        "UA-MCTS",
        "Hybrid Enclave",
        "Redpanda",
        "Neo4j"
    ]

    print("\n2. Core Terminology Presence Across Spec Baseline:")
    for term in terms:
        in_arch = term in contents["arch"] or term.replace(" / ", " ") in contents["arch"]
        in_trd = term in contents["trd"] or term.split()[0] in contents["trd"]
        in_review = term in contents["review"] or term.split()[0] in contents["review"]
        print(f"[{'PASS' if (in_arch and in_trd and in_review) else 'FAIL'}] '{term}' — Arch:{in_arch}, TRD:{in_trd}, Review:{in_review}")

    # 3. Decision Numbers (1 to 12)
    print("\n3. Architectural Decision Index (Decisions 1-12 in context.md & architecture.md):")
    decisions = [
        "Decision 1", "Decision 2", "Decision 3", "Decision 4",
        "Decision 5", "Decision 6", "Decision 7", "Decision 8",
        "Decision 9", "Decision 10", "Decision 11", "Decision 12"
    ]
    for dec in decisions:
        in_context = dec in contents["context"]
        in_arch = dec in contents["arch"]
        print(f"[{'PASS' if (in_context and in_arch) else 'FAIL'}] {dec} present in context.md:{in_context}, architecture.md:{in_arch}")

    # 4. Tail Footers
    print("\n4. Document Footers:")
    for name, path in FILES.items():
        fname = path.split("\\")[-1]
        lines = [l.strip() for l in contents[name].splitlines() if l.strip()]
        last_line = lines[-1] if lines else ""
        expected = f"*End of {fname}*"
        print(f"[{'PASS' if last_line == expected else 'FAIL'}] {fname} -> Footer: '{last_line}'")

if __name__ == "__main__":
    exhaustive_check()
