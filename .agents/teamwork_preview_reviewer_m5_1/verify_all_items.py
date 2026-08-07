import sys
import io
import re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

files = {
    'arch': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md',
    'prd': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md',
    'trd': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md'
}

docs = {}
for k, v in files.items():
    with open(v, 'r', encoding='utf-8') as f:
        docs[k] = f.read()

# Define keywords/patterns for all 24 technical items
items_spec = {
    1: ("Native Poincaré/Lorentz Hyperbolic Graph Vector Engine", ["HyperspaceDB", "HyEm", "Poincaré", "Lorentz"]),
    2: ("GCP Confidential Space & Memory-Safe Unikernels", ["Confidential Space", "Gramine", "MirageOS", "SEV-SNP"]),
    3: ("SealPIR / OnionPIR Homomorphic Query Processing", ["SealPIR", "OnionPIR"]),
    4: ("Quantized 3072-bit Hamming Binary Embeddings", ["Hamming", "3072"]),
    5: ("vLLM Speculative Decoding", ["vLLM", "speculative", "Llama-3.2-1B-Instruct-AWQ"]),
    6: ("APAAR / ABC via DigiLocker API Setu Gateway", ["APAAR", "DigiLocker", "API Setu"]),
    7: ("Next Token Knowledge Tracing (NTKT) Head", ["NTKT", "Next Token Knowledge Tracing", "perplexity"]),
    8: ("Hardware TEE Attestation Binding (PCR0-PCR3)", ["PCR_0", "AttestationHash", "WIF"]),
    9: ("W3C VC / OB3.0 Wrapping & Open Campus ID Federation", ["Verifiable Credentials", "Open Badges", "Open Campus ID"]),
    10: ("TLSNotary 3-Party MPC Web Provenance", ["TLSNotary", "3-party MPC", "Garbled Circuits"]),
    11: ("Gensyn Verde Proof-of-Learning (PoL)", ["Gensyn", "Proof-of-Learning", "PoL", "10^{-5}"]),
    12: ("Proof of Teaching (PoTI & Lobotomized Turing Novice)", ["PoTI", "Lobotomized", "Feynman"]),
    13: ("Bittensor Subnet 42 RL Rollouts", ["Bittensor", "Subnet 42", "Yuma"]),
    14: ("Skill Knowledge Provider (SKP) Tokenomics", ["SKP", "ISKPTokenomics", "Royalty"]),
    15: ("Learner Data DAO Telemetry Pooling", ["Learner Data DAO", "Data DAO"]),
    16: ("Dual-Engine Proving (Stwo M31 + Nexus zkVM v3.0)", ["Stwo", "M31", "Nexus", "zkVM"]),
    17: ("Cross-Chain EVM & Solana Employer Escrows", ["Escrow", "Solana", "EVM"]),
    18: ("LangGraph DeltaChannels & Lock-Free Async UA-MCTS", ["LangGraph", "DeltaChannels", "UA-MCTS"]),
    19: ("FHE Linear Activation Probing Engine", ["FHE", "TFHE", "Concrete", "Activation Probing"]),
    20: ("Modified Ebbinghaus Decay & Ambient UX Extension", ["Ebbinghaus", "M(t)", "Ambient"]),
    21: ("Automated PDF-to-DAG Parser", ["PDF", "LayoutLMv3", "PyMuPDF"]),
    22: ("Gitcoin Passport Sybil Resistance & Hesitation Telemetry", ["Gitcoin", "Passport", "Hesitation", "20.0"]),
    23: ("Agentic BKT CAT Defense & Federated Misconception FL", ["Agentic BKT", "CAT Defense", "3-Agent Verifier"]),
    24: ("ZKML Poincaré Distance Bound & RAG Integrity", ["ZKML", "Poincaré Distance", "Merkle"])
}

print("=== VERIFICATION OF ALL 24 TECHNICAL UPGRADES ===")
missing_matrix = []

for item_num, (name, keywords) in items_spec.items():
    print(f"\nItem {item_num:02d}: {name}")
    for doc_name, content in docs.items():
        matched_kw = [kw for kw in keywords if re.search(re.escape(kw), content, re.IGNORECASE)]
        status = "OK" if len(matched_kw) > 0 else "MISSING"
        if status == "MISSING":
            missing_matrix.append((item_num, name, doc_name))
        print(f"  [{doc_name.upper()}] Status: {status} (Matched: {matched_kw})")

print("\n=== SUMMARY OF MISSING ITEMS ===")
if not missing_matrix:
    print("ALL 24 Items matched in ALL 3 documents!")
else:
    for item_num, name, doc_name in missing_matrix:
        print(f"Item {item_num:02d} ({name}) missing in {doc_name}")
