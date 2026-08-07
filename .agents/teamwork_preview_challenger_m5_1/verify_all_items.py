import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

FILES = {
    "architecture.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md",
    "PRD.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md",
    "TRD.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md",
    "Roadmap.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\Roadmap.md",
    "State.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\State.md",
    "context.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\context.md"
}

# Define canonical item definitions
ITEMS = [
    (1, "HyperspaceDB / HyEm Native Hyperbolic Engine", ["HyperspaceDB", "HyEm"]),
    (2, "GCP SEV-SNP Memory-Safe Unikernel TEE", ["SEV-SNP", "Unikernel"]),
    (3, "TLSNotary Session Provenance", ["TLSNotary"]),
    (4, "Hamming Binary Hyperbolic Embeddings", ["Hamming", "H_b^n"]),
    (5, "vLLM Speculative Decoding", ["Speculative Decoding"]),
    (6, "DigiLocker API Setu Gateway & APAAR", ["DigiLocker", "APAAR"]),
    (7, "Agentic BKT & NTKT Fusion", ["Agentic BKT", "NTKT"]),
    (8, "AWQ / EXL2 Quantization", ["AWQ", "EXL2"]),
    (9, "Open Campus ID DID Federation", ["Open Campus", "did:key", "did:ocid"]),
    (10, "Private Information Retrieval (PIR) RAG", ["PIR", "SealPIR", "OnionPIR"]),
    (11, "Cross-Chain Employer Escrows", ["Employer Escrow", "Escrow"]),
    (12, "Lobotomized Turing Novice Fallacy Engine", ["Lobotomized Turing Novice", "PoTI"]),
    (13, "Gensyn Verde Proof-of-Learning", ["Gensyn", "Proof-of-Learning", "PoL"]),
    (14, "Skill Knowledge Provider (SKP) Tokenization", ["SKP", "Skill Knowledge Provider"]),
    (15, "Bittensor Subnet Decentralized RL", ["Bittensor"]),
    (16, "Dual zk-Proving Engine (Stwo M31 & Nexus zkVM v3.0)", ["Stwo", "Nexus zkVM"]),
    (17, "Learner Data DAO Protocol", ["Learner Data DAO", "Data DAO"]),
    (18, "Lock-Free Asynchronous UA-MCTS", ["UA-MCTS", "Lock-Free"]),
    (19, "FHE Linear Activation Probing", ["FHE", "TFHE"]),
    (20, "Ambient Browser Decay UX Extension", ["Ambient Browser", "Decay UX"]),
    (21, "Automated PDF-to-Curriculum DAG Generator", ["PDF-to-Curriculum", "PDF Curriculum"]),
    (22, "Standardized Biometric Hesitation Telemetry", ["Hesitation"]),
    (23, "Federated Misconception FL & SecAgg", ["Federated", "SecAgg"]),
    (24, "ZKML STARK Context Integrity Verification", ["ZKML"])
]

def audit():
    file_contents = {}
    for doc, path in FILES.items():
        with open(path, 'r', encoding='utf-8') as f:
            file_contents[doc] = f.read()

    print("==========================================================================")
    print("      EXHAUSTIVE ITEM MATRIX CHECK: ALL 24 ITEMS ACROSS ALL 6 DOCUMENTS   ")
    print("==========================================================================")
    
    missing_items = []
    
    for num, title, kw_list in ITEMS:
        print(f"\n--- Item {num}: {title} ---")
        item_missing_in = []
        for doc, content in file_contents.items():
            found_kws = [kw for kw in kw_list if kw.lower() in content.lower()]
            found_explicit = f"Item {num}" in content or f"item {num}" in content
            if found_kws or found_explicit:
                kw_str = ", ".join(found_kws) if found_kws else "Explicit Tag"
                print(f"  [OK] {doc:<16}: FOUND ({kw_str})")
            else:
                print(f"  [MISSING] {doc:<16}: NOT FOUND!")
                item_missing_in.append(doc)
                missing_items.append((num, title, doc))

    print("\n==========================================================================")
    print("                             FINAL SUMMARY                                ")
    print("==========================================================================")
    if not missing_items:
        print("ALL 24 ITEMS ARE PRESENT IN ALL 6 DOCUMENTS!")
    else:
        print(f"TOTAL MISSING ITEM-DOCUMENT PAIRS: {len(missing_items)}")
        for num, title, doc in missing_items:
            print(f"  - Item {num} ('{title}') is MISSING from {doc}")

if __name__ == "__main__":
    audit()
