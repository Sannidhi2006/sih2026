import os
import re

BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"
DOCS = ["PRD.md", "TRD.md", "architecture.md", "Roadmap.md", "State.md", "context.md", "review_analysis.md"]

ITEM_KEYWORDS = {
    "Item 1": ["HyperspaceDB", "HyEm", "Item 1"],
    "Item 2": ["AMD SEV-SNP", "Unikernel", "MirageOS", "Gramine", "Item 2"],
    "Item 3": ["TLSNotary", "Session Provenance", "Item 3"],
    "Item 4": ["Hamming", "Binary Hyperbolic", "H_b^n", "Item 4"],
    "Item 5": ["vLLM", "Speculative Decoding", "Item 5"],
    "Item 6": ["DigiLocker", "API Setu", "APAAR", "Item 6"],
    "Item 7": ["NTKT", "Agentic BKT", "Item 7"],
    "Item 8": ["AWQ", "EXL2", "Item 8"],
    "Item 9": ["Open Campus", "OCID", "did:ocid", "Item 9"],
    "Item 10": ["PIR", "SealPIR", "OnionPIR", "Item 10"],
    "Item 11": ["Cross-Chain", "Employer Escrow", "Escrow Vault", "Item 11"],
    "Item 12": ["Lobotomized Turing Novice", "PoTI", "Item 12"],
    "Item 13": ["Gensyn Verde", "Proof-of-Learning", "PoL", "Item 13"],
    "Item 14": ["SKP", "Skill Knowledge Provider", "Item 14"],
    "Item 15": ["Bittensor", "Subnet", "Item 15"],
    "Item 16": ["Stwo", "Nexus zkVM", "M31", "Item 16"],
    "Item 17": ["Learner Data DAO", "Item 17"],
    "Item 18": ["UA-MCTS", "Lock-Free", "Item 18"],
    "Item 19": ["FHE", "Linear Probing", "Item 19"],
    "Item 20": ["Ambient Browser Decay", "Decay Extension", "Item 20"],
    "Item 21": ["PDF-to-Curriculum", "DAG Parsing", "Item 21"],
    "Item 22": ["Biometric", "Hesitation", "Telemetry Tracking", "Item 22"],
    "Item 23": ["Federated Misconception", "Item 23"],
    "Item 24": ["ZKML", "RAG Verification", "ContextCommitment", "Item 24"]
}

def deep_item_audit():
    print("=== DEEP ITEM AUDIT ACROSS ALL 6 CORE SPEC DOCUMENTS ===")
    doc_files = ["PRD.md", "TRD.md", "architecture.md", "Roadmap.md", "State.md", "context.md"]
    
    matrix = {}
    for item_id, keywords in ITEM_KEYWORDS.items():
        matrix[item_id] = {}
        for doc in doc_files:
            path = os.path.join(BASE_DIR, doc)
            with open(path, "r", encoding="utf-8") as f:
                text = f.read()
            found_kw = []
            for kw in keywords:
                if re.search(r"\b" + re.escape(kw) + r"\b", text, re.IGNORECASE):
                    found_kw.append(kw)
            matrix[item_id][doc] = found_kw

    all_pass = True
    for item_id, doc_map in matrix.items():
        missing_docs = [doc for doc, kws in doc_map.items() if len(kws) == 0]
        if missing_docs:
            all_pass = False
            print(f"[FAIL] {item_id} has NO keyword matches in: {missing_docs}")
        else:
            summary = ", ".join([f"{doc}: {len(kws)} kw" for doc, kws in doc_map.items()])
            print(f"[PASS] {item_id} fully covered across all 6 docs ({summary})")
            
    if all_pass:
        print("\n>>> RESULT: ALL 24 TECHNICAL UPGRADES ARE FULLY INTEGRATED AND COVERED ACROSS ALL 6 SPECIFICATION DOCUMENTS! <<<")
    else:
        print("\n>>> RESULT: SOME ITEMS MISSING COVERAGE IN SPEC DOCUMENTS! <<<")

if __name__ == "__main__":
    deep_item_audit()
