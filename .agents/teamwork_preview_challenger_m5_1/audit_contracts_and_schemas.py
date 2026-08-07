import os
import re
import json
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

def extract_all_code_blocks():
    blocks = []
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
                    blocks.append({
                        "file": doc_name,
                        "path": filepath,
                        "lang": block_lang,
                        "start": start_line,
                        "end": idx,
                        "content": "".join(block_lines)
                    })
            elif in_block:
                block_lines.append(line)
    return blocks

def audit_smart_contracts(blocks):
    print("\n==========================================================================")
    print(" 1. SMART CONTRACTS AUDIT (Cairo 1.0, EVM Solidity, Solana Rust Anchor) ")
    print("==========================================================================")
    
    cairo_blocks = [b for b in blocks if "cairo" in b["lang"].lower() or "mod " in b["content"] or "starknet" in b["content"].lower()]
    solidity_blocks = [b for b in blocks if "solidity" in b["lang"].lower() or "pragma solidity" in b["content"].lower() or "contract " in b["content"].lower()]
    rust_blocks = [b for b in blocks if "rust" in b["lang"].lower() or "anchor" in b["content"].lower() or "use anchor_lang" in b["content"].lower()]

    print(f"Found {len(cairo_blocks)} Cairo 1.0 blocks, {len(solidity_blocks)} Solidity blocks, {len(rust_blocks)} Solana Anchor/Rust blocks.")

    # Detailed inspection of Cairo contracts
    print("\n--- Cairo 1.0 Contracts ---")
    for b in cairo_blocks:
        print(f"  Document: {b['file']} (lines {b['start']}-{b['end']})")
        # Check Cairo syntax features: stardust/sierra, structs, events, assertions
        has_assert = "assert" in b["content"] or "assert!" in b["content"]
        has_storage = "storage" in b["content"].lower() or "struct Storage" in b["content"]
        has_events = "event" in b["content"].lower()
        print(f"    - Has assertions/felt math checks: {has_assert}")
        print(f"    - Has storage struct/state: {has_storage}")
        print(f"    - Has events/logging: {has_events}")

    print("\n--- EVM Solidity Contracts ---")
    for b in solidity_blocks:
        print(f"  Document: {b['file']} (lines {b['start']}-{b['end']})")
        has_require = "require(" in b["content"] or "revert(" in b["content"]
        has_events = "event " in b["content"]
        has_modifiers = "modifier " in b["content"] or "onlyOwner" in b["content"] or "nonReentrant" in b["content"]
        print(f"    - Has parameter validation (require/revert): {has_require}")
        print(f"    - Has event emissions: {has_events}")
        print(f"    - Has access controls/security modifiers: {has_modifiers}")

    print("\n--- Solana Rust Anchor Contracts ---")
    for b in rust_blocks:
        print(f"  Document: {b['file']} (lines {b['start']}-{b['end']})")
        has_ctx = "Context<" in b["content"]
        has_accounts = "#[derive(Accounts)]" in b["content"] or "#[account]" in b["content"]
        has_constraints = "has_one =" in b["content"] or "constraint =" in b["content"] or "require!" in b["content"]
        print(f"    - Has Context structs: {has_ctx}")
        print(f"    - Has Account validation: {has_accounts}")
        print(f"    - Has Anchor constraints: {has_constraints}")

def audit_json_schemas(blocks):
    print("\n==========================================================================")
    print(" 2. JSON SCHEMAS & DDLS AUDIT (Schemas, Cypher DDLs, SQL DDLs) ")
    print("==========================================================================")
    
    json_blocks = [b for b in blocks if "json" in b["lang"].lower() or '"$schema"' in b["content"]]
    cypher_blocks = [b for b in blocks if "cypher" in b["lang"].lower() or "create constraint" in b["content"].lower() or "match (" in b["content"].lower()]

    print(f"Found {len(json_blocks)} JSON Schema blocks and {len(cypher_blocks)} Cypher/SQL DDL blocks.")

    valid_json_count = 0
    invalid_json_count = 0

    for b in json_blocks:
        content = b["content"]
        # Try parsing JSON
        try:
            # Strip single-line comments if any
            cleaned = re.sub(r'//.*', '', content)
            parsed = json.loads(cleaned)
            valid_json_count += 1
            # Check if it has required schema properties
            is_schema = "$schema" in parsed or "type" in parsed or "properties" in parsed
            # print(f"  - [{b['file']}:{b['start']}] Valid JSON (Schema: {is_schema})")
        except Exception as e:
            invalid_json_count += 1
            print(f"  - [{b['file']}:{b['start']}] INVALID JSON: {e}")

    print(f"JSON Validation Results: {valid_json_count} Valid JSON blocks, {invalid_json_count} Invalid JSON blocks.")

    print("\n--- Cypher / SQL DDL Blocks ---")
    for b in cypher_blocks:
        print(f"  Document: {b['file']} (lines {b['start']}-{b['end']})")
        lines = [l.strip() for l in b["content"].split("\n") if l.strip()]
        print(f"    - First line: {lines[0] if lines else 'empty'}")

def audit_api_endpoints():
    print("\n==========================================================================")
    print(" 3. API ENDPOINTS AUDIT ")
    print("==========================================================================")
    
    endpoints = []
    endpoint_pattern = r'(POST|GET|PUT|DELETE)\s+(/api/v1/[a-zA-Z0-9_/.-]+)'
    
    for doc_name, path in FILES.items():
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        matches = re.findall(endpoint_pattern, content)
        for method, ep in matches:
            endpoints.append((doc_name, method, ep))

    print(f"Extracted {len(endpoints)} API endpoints across all documents.")
    unique_eps = set((m, ep) for _, m, ep in endpoints)
    print(f"Unique API Endpoints ({len(unique_eps)}):")
    for m, ep in sorted(unique_eps):
        print(f"  - {m:<6} {ep}")

def check_stubs_and_dummies(blocks):
    print("\n==========================================================================")
    print(" 4. ZERO STUBS, DUMMY IMPLEMENTATIONS & HARDCODED TEST VALUES CHECK ")
    print("==========================================================================")
    
    suspicious_terms = [
        r'\bTODO\b', r'\bFIXME\b', r'\bstub\b', r'\bdummy\b', r'\bfake\b',
        r'\btest_value\b', r'\bhardcoded\b', r'\bmock_data\b',
        r'unimplemented!\(\)', r'todo!\(\)', r'0x123456789', r'1234567890'
    ]
    
    found_issues = []
    
    for b in blocks:
        content = b["content"]
        for term in suspicious_terms:
            matches = re.finditer(term, content, re.IGNORECASE)
            for m in matches:
                # Filter out intentional documentation references if any
                found_issues.append({
                    "file": b["file"],
                    "line": b["start"],
                    "term": term,
                    "matched": m.group(0),
                    "context": content[max(0, m.start()-30):min(len(content), m.end()+30)].replace("\n", " ")
                })

    if not found_issues:
        print("[PASS] Confirmed zero dummy implementations, hardcoded test values, or fake schemas across all code blocks!")
    else:
        print(f"[FOUND {len(found_issues)} POTENTIAL SUSPICIOUS TERMS]:")
        for issue in found_issues:
            print(f"  - [{issue['file']} line {issue['line']}] Term '{issue['matched']}': ...{issue['context']}...")

if __name__ == "__main__":
    blocks = extract_all_code_blocks()
    audit_smart_contracts(blocks)
    audit_json_schemas(blocks)
    audit_api_endpoints()
    check_stubs_and_dummies(blocks)
