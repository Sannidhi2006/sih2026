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

def audit_json_schemas(blocks):
    json_blocks = [b for b in blocks if "json" in b["lang"].lower() or '"$schema"' in b["content"]]
    print(f"Auditing {len(json_blocks)} JSON Schema blocks...")
    
    valid_count = 0
    invalid_count = 0
    
    for b in json_blocks:
        content = b["content"]
        try:
            # Strip comments
            cleaned = re.sub(r'//.*', '', content)
            parsed = json.loads(cleaned, strict=False)
            valid_count += 1
        except Exception as e:
            invalid_count += 1
            print(f"  - [{b['file']}:{b['start']}] INVALID JSON: {e}")
            
    print(f"Result: {valid_count} VALID JSON schemas, {invalid_count} INVALID JSON schemas.")

if __name__ == "__main__":
    blocks = extract_all_code_blocks()
    audit_json_schemas(blocks)
