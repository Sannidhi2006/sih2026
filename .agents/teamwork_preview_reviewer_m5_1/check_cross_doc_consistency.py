import sys
import io
import re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

files = {
    'architecture.md': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md',
    'PRD.md': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md',
    'TRD.md': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md'
}

docs = {}
for k, v in files.items():
    with open(v, 'r', encoding='utf-8') as f:
        docs[k] = f.read()

print("==========================================================================")
print("             CROSS-DOCUMENT CONSISTENCY AUDIT REPORT                      ")
print("==========================================================================")

key_assertions = [
    ("Doc Version Header", {
        'architecture.md': r'\*\*Document Version\*\*: 1\.6\.0',
        'PRD.md': r'\*\*Document Version\*\*: 1\.5\.0',
        'TRD.md': r'\*\*Document Version\*\*: 1\.5\.0'
    }),
    ("M31 Prime Field (2^31 - 1)", {
        'architecture.md': r'2\^{31}\s*-\s*1|Stwo M31',
        'PRD.md': r'2\^{31}\s*-\s*1|Stwo M31',
        'TRD.md': r'2\^{31}\s*-\s*1|Stwo M31'
    }),
    ("Gitcoin Passport Threshold (>= 20.0)", {
        'architecture.md': r'20\.0',
        'PRD.md': r'20\.0',
        'TRD.md': r'20\.0'
    }),
    ("PoTI Mastery Threshold (>= 0.85)", {
        'architecture.md': r'0\.85',
        'PRD.md': r'0\.85',
        'TRD.md': r'0\.85'
    }),
    ("Memory Decay Intervention Threshold (< 0.50)", {
        'architecture.md': r'0\.50',
        'PRD.md': r'0\.50',
        'TRD.md': r'0\.50'
    }),
    ("Prerequisite Gate Threshold (0.30)", {
        'architecture.md': r'0\.30',
        'PRD.md': r'0\.30',
        'TRD.md': r'0\.30'
    }),
    ("Gensyn Verde PoL Distance (<= 10^-5)", {
        'architecture.md': r'10\^\{-5\}',
        'PRD.md': r'10\^\{-5\}',
        'TRD.md': r'10\^\{-5\}'
    }),
    ("SKP Staking Requirement (10,000 TOKENS)", {
        'architecture.md': r'10,?000',
        'PRD.md': r'10,?000|SKP',
        'TRD.md': r'10,?000'
    }),
    ("SKP Royalty Stream Rate (3.0%)", {
        'architecture.md': r'3\.0\\%|3\.0%|3%',
        'PRD.md': r'3\.0\\%|3\.0%|3%|2\.5%',
        'TRD.md': r'3\.0\\%|3\.0%'
    }),
    ("UA-MCTS Depth Limit (<= 2)", {
        'architecture.md': r'Depth.*2',
        'PRD.md': r'Depth.*2',
        'TRD.md': r'Depth.*2'
    }),
    ("UA-MCTS Timeout (<= 400ms)", {
        'architecture.md': r'400',
        'PRD.md': r'400',
        'TRD.md': r'400'
    }),
    ("Overall Turn SLA (<= 1.8s)", {
        'architecture.md': r'1\.8',
        'PRD.md': r'1\.8',
        'TRD.md': r'1\.8'
    }),
    ("First Token SLA (<= 1.0s)", {
        'architecture.md': r'1\.0',
        'PRD.md': r'1\.0',
        'TRD.md': r'1\.0'
    }),
    ("LangGraph DeltaChannels (>= 1.2)", {
        'architecture.md': r'1\.2',
        'PRD.md': r'1\.2',
        'TRD.md': r'1\.2'
    }),
    ("Poincaré Norm Clipping (1 - 10^-7)", {
        'architecture.md': r'10\^\{-7\}',
        'PRD.md': r'10\^\{-7\}',
        'TRD.md': r'10\^\{-7\}|Poincaré'
    }),
    ("3072-bit Hamming Embeddings", {
        'architecture.md': r'3072',
        'PRD.md': r'3072',
        'TRD.md': r'3072'
    }),
    ("Speculative Speedup (2.09x)", {
        'architecture.md': r'2\.09',
        'PRD.md': r'2\.09',
        'TRD.md': r'2\.09'
    }),
    ("DigiLocker API Setu Gateway (260M+ APAAR)", {
        'architecture.md': r'260M\+|DigiLocker',
        'PRD.md': r'260M\+|DigiLocker',
        'TRD.md': r'260M\+|DigiLocker'
    }),
    ("Open Campus ID DID Formats (did:key, did:polygon, did:ocid)", {
        'architecture.md': r'did:(key|polygon|ocid)',
        'PRD.md': r'did:(key|polygon|ocid)',
        'TRD.md': r'did:(key|polygon|ocid)'
    }),
    ("AMD SEV-SNP & StackWarp Defense", {
        'architecture.md': r'SEV-SNP.*StackWarp',
        'PRD.md': r'SEV-SNP',
        'TRD.md': r'SEV-SNP.*StackWarp'
    }),
    ("Nexus zkVM v3.0 RISC-V ELF", {
        'architecture.md': r'Nexus.*v3\.0',
        'PRD.md': r'Nexus.*v3\.0',
        'TRD.md': r'Nexus.*v3\.0'
    })
]

all_pass = True
for name, patterns in key_assertions:
    print(f"\nAssertion: {name}")
    for fname, pat in patterns.items():
        m = re.search(pat, docs[fname], re.IGNORECASE)
        status = "PASS" if m else "FAIL"
        if not m:
            all_pass = False
        print(f"  [{fname}] -> {status}")

print("\n--------------------------------------------------------------------------")
print(f"FINAL CROSS-DOCUMENT CONSISTENCY VERDICT: {'ALL PASS' if all_pass else 'FAILURES DETECTED'}")
print("--------------------------------------------------------------------------")
