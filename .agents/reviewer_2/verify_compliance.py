import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

root_dir = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"

files = {
    "architecture.md": open(os.path.join(root_dir, "architecture.md"), encoding="utf-8").read(),
    "PRD.md": open(os.path.join(root_dir, "PRD.md"), encoding="utf-8").read(),
    "TRD.md": open(os.path.join(root_dir, "TRD.md"), encoding="utf-8").read(),
    "State.md": open(os.path.join(root_dir, "State.md"), encoding="utf-8").read(),
    "context.md": open(os.path.join(root_dir, "context.md"), encoding="utf-8").read(),
    "Roadmap.md": open(os.path.join(root_dir, "Roadmap.md"), encoding="utf-8").read(),
}

proposals_to_check = [
    ("Cat 1: Neo4j retained (RuVector rejected)", ["Neo4j", "Poincaré"], ["RuVector"]),
    ("Cat 2: Agentic BKT 3-Agent Verifier", ["Agentic BKT", "Detect-Verify-Escalate"], []),
    ("Cat 3: UA-MCTS Sycophancy Defense", ["UA-MCTS", "trajectory"], []),
    ("Cat 4: Transcript NTKT / Live Probe Deferred", ["NTKT", "Deferred"], []),
    ("Cat 5: Stwo M31 Prover", ["Stwo", "M31", "2^31 - 1"], []),
    ("Cat 6: W3C VC / Open Badges 3.0", ["W3C VC", "Open Badges 3.0"], []),
    ("Cat 7: Gitcoin / Human Passport (Score >= 20)", ["Human Passport", "20.0"], []),
    ("Cat 8: DigiLocker API Setu + APAAR", ["DigiLocker", "APAAR"], []),
    ("Cat 9: Redpanda + Redis Event Bus", ["Redpanda", "Redis"], []),
    ("Cat 10: Hybrid Enclave Model", ["Hybrid", "Confidential Space"], []),
    ("Cat 11: DeFi / Universal Basic Capital REJECTED", [], ["Universal Basic Capital", "DeFi Oracle"]),
    ("Cat 12: Business Model & Employer GraphQL", ["Employer GraphQL", "volumetric"], []),
    ("Cat 13: FHE Deferred / AMD SEV-SNP Retained", ["SEV-SNP", "FHE"], [])
]

for title, req_terms, forbidden_terms in proposals_to_check:
    print(f"=== Compliance Check: {title} ===")
    for fname, content in files.items():
        req_found = [term for term in req_terms if term in content]
        forb_found = [term for term in forbidden_terms if term in content]
        print(f"  {fname:15s}: Found {len(req_found)}/{len(req_terms)} required {req_found} | Forbidden found: {forb_found}")
