import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"

def check_trd_code_blocks():
    path = os.path.join(BASE_DIR, "TRD.md")
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    in_code_block = False
    h1_outside_code = []
    h1_inside_code = []
    
    for i, l in enumerate(lines):
        if l.strip().startswith("```"):
            in_code_block = not in_code_block
        if l.startswith("# ") and not l.startswith("## "):
            if in_code_block:
                h1_inside_code.append((i+1, l.rstrip()))
            else:
                h1_outside_code.append((i+1, l.rstrip()))
                
    print("=== TRD.md H1 ANALYSIS ===")
    print(f"H1 outside code block count: {len(h1_outside_code)}")
    for line_num, content in h1_outside_code:
        print(f"  Line {line_num}: {content}")
    print(f"H1 inside code block count: {len(h1_inside_code)}")
    for line_num, content in h1_inside_code:
        print(f"  Line {line_num}: {content}")

if __name__ == "__main__":
    check_trd_code_blocks()
