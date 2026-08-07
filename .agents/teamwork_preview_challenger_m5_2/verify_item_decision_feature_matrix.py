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
print("VERIFYING ITEM MENTIONS ACROSS TRD, ROADMAP, STATE, CONTEXT")
print("================================================================================")

# In architecture.md §16:
# Item 1: HyperspaceDB / HyEm Native Indexing
# Item 2: AMD SEV-SNP Memory-Safe Unikernels
# Item 3: TLSNotary Session Provenance
# Item 4: Hamming Binary Embeddings
# Item 5: vLLM Speculative Decoding
# Item 6: DigiLocker API Setu Payload Expansion
# Item 7: NTKT + Agentic BKT Fusion
# Item 8: AWQ / EXL2 Enclave Quantization
# Item 9: Open Campus ID / DID Federation
# Item 10: PIR for Offloaded RAG
# Item 11: Cross-Chain Employer Escrows
# Item 12: Lobotomized Turing Novice Constraints
# Item 13: Gensyn Verde Proof-of-Learning
# Item 14: SKP Tokenization Protocol
# Item 15: Bittensor Subnet Decentralized RL
# Item 16: Nexus zkVM v3.0 Compilation
# Item 17: Learner Data DAO Protocol
# Item 18: Lock-Free Asynchronous UA-MCTS
# Item 19: FHE Latent Linear Probing
# Item 20: Ambient Browser Decay Extension
# Item 21: PDF-to-Curriculum DAG Parsing
# Item 22: Biometric Telemetry Tracking
# Item 23: Federated Misconception Clustering
# Item 24: ZKML STARK RAG Verification

expected_items = {
    1: ["hyperspace", "hyem"],
    2: ["sev-snp", "unikernel", "amd"],
    3: ["tlsnotary", "provenance"],
    4: ["hamming", "binary"],
    5: ["vllm", "speculative"],
    6: ["digilocker", "apaar", "setu"],
    7: ["ntkt", "agentic bkt", "bkt"],
    8: ["awq", "exl2", "quantization"],
    9: ["open campus", "did"],
    10: ["pir", "private information retrieval"],
    11: ["cross-chain", "employer escrow", "escrow"],
    12: ["turing novice", "lobotomized"],
    13: ["gensyn", "verde", "proof-of-learning", "pol"],
    14: ["skp", "skill knowledge provider"],
    15: ["bittensor", "subnet"],
    16: ["nexus", "zkvm"],
    17: ["learner data dao", "dao"],
    18: ["ua-mcts", "mcts", "lock-free"],
    19: ["fhe", "homomorphic", "probe"],
    20: ["ambient", "browser decay", "decay"],
    21: ["pdf", "curriculum dag", "dag"],
    22: ["biometric", "hesitation"],
    23: ["federated misconception", "clustering", "federated learning"],
    24: ["zkml", "stark rag", "rag integrity"]
}

for doc_name, text in contents.items():
    print(f"\n--- {doc_name} Item References Check ---")
    lines = text.splitlines()
    for idx, line in enumerate(lines, 1):
        # find (Item N) or Item N
        matches = re.finditer(r'\bItem\s+(\d+)\b', line, re.IGNORECASE)
        for m in matches:
            item_num = int(m.group(1))
            if item_num in expected_items:
                keywords = expected_items[item_num]
                line_lower = line.lower()
                # Check if any keyword or related context exists in line or adjacent lines (+/- 2 lines)
                window = " ".join(lines[max(0, idx-3):min(len(lines), idx+2)]).lower()
                has_kw = any(kw in window for kw in keywords)
                if not has_kw:
                    print(f"  [POTENTIAL MISMATCH] L{idx}: References Item {item_num} but keywords {keywords} not found nearby.")
                    print(f"    Line context: {line.strip()}")

