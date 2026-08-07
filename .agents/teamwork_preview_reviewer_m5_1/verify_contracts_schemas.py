import sys
import io
import re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

files = {
    'arch': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md',
    'prd': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md',
    'trd': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md'
}

for doc, path in files.items():
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()

    # Extract all code blocks ```...```
    code_blocks = re.findall(r'```(?:[a-zA-Z0-9_-]+)?\n(.*?)```', text, re.DOTALL)
    print(f"=== {doc.upper()}: Found {len(code_blocks)} code blocks ===")

    suspicious_patterns = [
        r'\bTODO\b', r'\bFIXME\b', r'\bTBD\b', r'/\*\s*TODO', r'//\s*TODO',
        r'//\s*...\s*$', r'#\s*...\s*$', r'\bplaceholder\b', r'\bmock\b', r'\bstub\b'
    ]

    suspicious_count = 0
    for idx, block in enumerate(code_blocks):
        for pat in suspicious_patterns:
            matches = re.findall(pat, block, re.IGNORECASE | re.MULTILINE)
            if matches:
                suspicious_count += 1
                print(f"  Block #{idx+1} suspicious match '{pat}':")
                for line in block.splitlines():
                    if re.search(pat, line, re.IGNORECASE):
                        print(f"    -> {line[:100]}")

    if suspicious_count == 0:
        print(f"  All {len(code_blocks)} code blocks are clean and fully specified!")
