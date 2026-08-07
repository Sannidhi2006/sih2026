import re
import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

root_dir = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"
spec_files = [
    "architecture.md",
    "PRD.md",
    "TRD.md",
    "State.md",
    "context.md",
    "Roadmap.md",
    "review_analysis.md"
]

print("=== 1. LATEX MATH NOTATION AUDIT ===")
for f in spec_files:
    path = os.path.join(root_dir, f)
    content = open(path, encoding='utf-8').read()
    dd_matches = re.findall(r'\$\$', content)
    print(f"{f}: {len(dd_matches)} instances of '$$'")

print("\n=== 2. UNICODE INTEGRITY AUDIT ===")
for f in spec_files:
    path = os.path.join(root_dir, f)
    content = open(path, encoding='utf-8').read()
    repl_chars = content.count('\uFFFD')
    print(f"{f}: {repl_chars} replacement characters (\uFFFD)")

print("\n=== 3. ASCII DIAGRAM & TABLE BOX ALIGNMENT AUDIT ===")
for f in spec_files:
    path = os.path.join(root_dir, f)
    content = open(path, encoding='utf-8').read()
    blocks = re.findall(r'```([a-z]*)\n(.*?)```', content, re.DOTALL)
    for b_idx, (lang, body) in enumerate(blocks):
        if lang == 'mermaid':
            continue
        lines = body.splitlines()
        grid_lines = [l for l in lines if any(l.startswith(c) for c in ['│', '┌', '├', '└', '║', '╔', '╚', '+', '|'])]
        if grid_lines:
            lengths = set(len(l) for l in grid_lines)
            if len(lengths) > 1:
                print(f"[MISALIGNMENT] {f} (Block {b_idx}, lang='{lang}'): Grid line lengths differ: {lengths}")
                for l_idx, line in enumerate(lines):
                    if line in grid_lines:
                        print(f"  Line {l_idx+1:2d} (len {len(line):3d}): {repr(line)}")

print("\n=== 4. MERMAID DIAGRAM EXTRACTION ===")
for f in spec_files:
    path = os.path.join(root_dir, f)
    content = open(path, encoding='utf-8').read()
    mermaid_blocks = re.findall(r'```mermaid\n(.*?)```', content, re.DOTALL)
    print(f"{f}: {len(mermaid_blocks)} Mermaid blocks")
