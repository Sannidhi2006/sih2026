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
print("ITEM NUMBER CONSISTENCY ACROSS ALL DOCUMENTS")
print("================================================================================")

subjects = [
    ("HyperspaceDB / HyEm", ["hyperspace", "hyem"]),
    ("AMD SEV-SNP Unikernels", ["sev-snp", "unikernel"]),
    ("TLSNotary Provenance", ["tlsnotary"]),
    ("Hamming Binary Embeddings", ["hamming"]),
    ("vLLM Speculative Decoding", ["speculative"]),
    ("DigiLocker / APAAR", ["digilocker", "apaar"]),
    ("NTKT + Agentic BKT", ["bkt", "ntkt"]),
    ("AWQ / EXL2 Quantization", ["awq", "exl2"]),
    ("Open Campus ID / DID", ["open campus", "did"]),
    ("PIR RAG", ["pir"]),
    ("Cross-Chain Employer Escrows", ["escrow"]),
    ("Lobotomized Turing Novice", ["turing novice"]),
    ("Gensyn Verde PoL", ["gensyn", "verde"]),
    ("SKP Tokenization", ["skp"]),
    ("Bittensor Subnet RL", ["bittensor"]),
    ("Nexus zkVM", ["nexus"]),
    ("Learner Data DAO", ["data dao"]),
    ("Lock-Free UA-MCTS", ["mcts", "ua-mcts"]),
    ("FHE Latent Probing", ["fhe"]),
    ("Ambient Browser Decay", ["browser decay", "decay"]),
    ("PDF Curriculum DAG", ["pdf"]),
    ("Hesitation Telemetry", ["hesitation"]),
    ("Sybil Resistance / Gitcoin", ["sybil", "gitcoin"]),
    ("Federated Misconception FL", ["federated misconception"]),
    ("ZKML STARK RAG", ["zkml"])
]

for subject_name, keywords in subjects:
    print(f"\n=========================================")
    print(f"SUBJECT: {subject_name}")
    print(f"=========================================")
    for doc_name, text in contents.items():
        lines = text.splitlines()
        for idx, line in enumerate(lines, 1):
            if any(kw in line.lower() for kw in keywords):
                # find any Item X, Feature F_X, Decision X, Module X in this line or near lines
                window = " ".join(lines[max(0, idx-2):min(len(lines), idx+3)])
                items = re.findall(r'Item\s+\d+', window, re.IGNORECASE)
                features = re.findall(r'F\d+|Feature\s+F?\d+', window, re.IGNORECASE)
                decisions = re.findall(r'Decision\s+\d+', window, re.IGNORECASE)
                modules = re.findall(r'Module\s+\d+', window, re.IGNORECASE)
                if items or features or decisions or modules:
                    print(f"  [{doc_name} L{idx}]: items={items}, features={features}, decisions={decisions}, modules={modules}")
                    print(f"    Line: {line.strip()[:110]}")

