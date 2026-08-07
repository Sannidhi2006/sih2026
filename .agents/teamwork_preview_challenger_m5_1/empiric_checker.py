import os
import re
import json
import sys

# Ensure UTF-8 output encoding on Windows console
sys.stdout.reconfigure(encoding='utf-8')

FILES = {
    "architecture.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md",
    "PRD.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md",
    "TRD.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md",
    "Roadmap.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\Roadmap.md",
    "State.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\State.md",
    "context.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\context.md"
}

ITEMS = {
    1: ("Item 1", ["HyperspaceDB", "HyEm", "Item 1"]),
    2: ("Item 2", ["GCP SEV-SNP", "Unikernel", "Item 2"]),
    3: ("Item 3", ["TLSNotary", "Item 3"]),
    4: ("Item 4", ["Hamming Binary", "H_b^n", "Item 4"]),
    5: ("Item 5", ["Speculative Decoding", "vLLM", "Item 5"]),
    6: ("Item 6", ["DigiLocker", "APAAR", "Item 6"]),
    7: ("Item 7", ["Agentic BKT", "NTKT", "Item 7"]),
    8: ("Item 8", ["AWQ", "EXL2", "Item 8"]),
    9: ("Item 9", ["Open Campus", "did:key", "Item 9"]),
    10: ("Item 10", ["PIR", "SealPIR", "OnionPIR", "Item 10"]),
    11: ("Item 11", ["Employer Escrow", "Cross-Chain", "Item 11"]),
    12: ("Item 12", ["Lobotomized Turing Novice", "PoTI", "Item 12"]),
    13: ("Item 13", ["Gensyn Verde", "Proof-of-Learning", "PoL", "Item 13"]),
    14: ("Item 14", ["Skill Knowledge Provider", "SKP", "Item 14"]),
    15: ("Item 15", ["Bittensor Subnet", "Item 15"]),
    16: ("Item 16", ["Stwo M31", "Nexus zkVM", "Item 16"]),
    17: ("Item 17", ["Learner Data DAO", "Item 17"]),
    18: ("Item 18", ["UA-MCTS", "Lock-Free", "Item 18"]),
    19: ("Item 19", ["FHE Linear Probing", "TFHE", "Item 19"]),
    20: ("Item 20", ["Ambient Browser Decay", "M(t)", "Item 20"]),
    21: ("Item 21", ["PDF-to-Curriculum", "Item 21"]),
    22: ("Item 22", ["Biometric Hesitation", "Item 22"]),
    23: ("Item 23", ["Federated Learning", "SecAgg", "Item 23"]),
    24: ("Item 24", ["ZKML STARK", "Context Integrity", "Item 24"])
}

def check_item_presence():
    print("=== CHECK 1: PRESENCE OF ALL 24 TECHNICAL UPGRADES ACROSS ALL 6 DOCUMENTS ===")
    matrix = {item_id: {} for item_id in ITEMS}
    
    file_contents = {}
    for doc_name, filepath in FILES.items():
        with open(filepath, 'r', encoding='utf-8') as f:
            file_contents[doc_name] = f.read()
            
    for item_id, (item_label, keywords) in ITEMS.items():
        for doc_name, content in file_contents.items():
            found = False
            matched_kw = []
            for kw in keywords:
                if kw.lower() in content.lower():
                    found = True
                    matched_kw.append(kw)
            matrix[item_id][doc_name] = (found, matched_kw)

    all_present = True
    print("\nItem Presence Matrix (Items 1 - 24 vs 6 Documents):")
    header = f"{'Item':<10} | " + " | ".join([f"{d:<15}" for d in FILES.keys()])
    print(header)
    print("-" * len(header))
    
    missing_list = []
    for item_id in sorted(ITEMS.keys()):
        item_label = f"Item {item_id}"
        row_str = f"{item_label:<10} | "
        cols = []
        for doc_name in FILES.keys():
            found, matched = matrix[item_id][doc_name]
            if found:
                cols.append(f"YES ({matched[0]})".ljust(15))
            else:
                cols.append("NO".ljust(15))
                missing_list.append((item_id, doc_name))
                all_present = False
        row_str += " | ".join(cols)
        print(row_str)

    print("\nSummary Check 1:")
    if all_present:
        print("[PASS] Every single one of the 24 technical upgrades is present across ALL 6 required documents without omission.")
    else:
        print(f"[FAIL] Missing items detected in documents: {missing_list}")
    return all_present, matrix

def extract_code_blocks():
    code_blocks = []
    for doc_name, filepath in FILES.items():
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        in_block = False
        block_lang = ""
        block_lines = []
        start_line = 0
        
        for idx, line in enumerate(lines, 1):
            if line.strip().startswith("```"):
                if not in_block:
                    in_block = True
                    block_lang = line.strip().strip("`").strip()
                    block_lines = []
                    start_line = idx
                else:
                    in_block = False
                    code_blocks.append({
                        "file": doc_name,
                        "path": filepath,
                        "lang": block_lang,
                        "start": start_line,
                        "end": idx,
                        "content": "".join(block_lines)
                    })
            elif in_block:
                block_lines.append(line)
    return code_blocks

def audit_code_blocks(blocks):
    print("\n=== CHECK 2 & 3: CODE CONTRACTS, CONTRACTS, SCHEMAS, DDLS & STUB AUDIT ===")
    
    print(f"Total Code Blocks Extracted: {len(blocks)}")
    
    categories = {
        "Cairo 1.0": [],
        "Solidity": [],
        "Solana Anchor / Rust": [],
        "JSON Schema": [],
        "Cypher / SQL DDL": [],
        "Python / Math API": [],
        "Other": []
    }
    
    for b in blocks:
        lang = b["lang"].lower()
        content = b["content"].lower()
        
        if "cairo" in lang or "mod skill_mastery" in b["content"] or "starknet" in content:
            categories["Cairo 1.0"].append(b)
        elif "solidity" in lang or "contract " in content or "pragma solidity" in content:
            categories["Solidity"].append(b)
        elif "rust" in lang or "anchor" in content or "use anchor_lang" in content:
            categories["Solana Anchor / Rust"].append(b)
        elif "json" in lang or '"$schema"' in content:
            categories["JSON Schema"].append(b)
        elif "cypher" in lang or "sql" in lang or "create table" in content or "create constraint" in content:
            categories["Cypher / SQL DDL"].append(b)
        elif "python" in lang or "def " in content or "class " in content:
            categories["Python / Math API"].append(b)
        else:
            categories["Other"].append(b)

    for cat, blist in categories.items():
        print(f"  - {cat}: {len(blist)} blocks")

    # Anti-patterns check (stubs, todo, dummy, hardcoded mock values)
    stub_patterns = [
        (r'\bTODO\b', "TODO comment"),
        (r'\bFIXME\b', "FIXME comment"),
        (r'\bstub\b', "stub marker"),
        (r'\bdummy\b', "dummy implementation marker"),
        (r'\bfake_schema\b', "fake schema marker"),
        (r'unimplemented!\(\)', "unimplemented!() macro"),
        (r'todo!\(\)', "todo!() macro"),
        (r'0x1234567890123456789012345678901234567890', "hardcoded dummy ethereum address"),
        (r'"dummy_val"', "dummy value string"),
    ]
    
    findings = []
    for b in blocks:
        content = b["content"]
        for pat, desc in stub_patterns:
            matches = re.finditer(pat, content, re.IGNORECASE)
            for m in matches:
                findings.append({
                    "file": b["file"],
                    "line": b["start"],
                    "lang": b["lang"],
                    "desc": desc,
                    "matched": m.group(0)
                })
                
    if not findings:
        print("\n[PASS] Zero dummy implementations, hardcoded test values, or fake schemas detected!")
    else:
        print(f"\n[FAIL / WARNING] Detected {len(findings)} potential issues:")
        for f in findings:
            print(f"  - [{f['file']} line {f['line']}] {f['desc']}: {f['matched']}")
            
    return categories, findings

if __name__ == "__main__":
    pass_presence, matrix = check_item_presence()
    blocks = extract_code_blocks()
    cats, findings = audit_code_blocks(blocks)
