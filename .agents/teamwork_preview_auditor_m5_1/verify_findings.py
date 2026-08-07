import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"

def inspect_arch_sec10():
    path = os.path.join(BASE_DIR, "architecture.md")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    print("=== ARCHITECTURE.MD SECTION 10 ===")
    sec10_match = re.search(r"## 10\..*?(?=## 11|\Z)", text, re.DOTALL)
    if sec10_match:
        print(sec10_match.group(0))
    else:
        print("Section 10 not found!")

def inspect_arch_sec9():
    path = os.path.join(BASE_DIR, "architecture.md")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    print("\n=== ARCHITECTURE.MD SECTION 9 ===")
    sec9_match = re.search(r"## 9\..*?(?=## 10|\Z)", text, re.DOTALL)
    if sec9_match:
        print(sec9_match.group(0))
    else:
        print("Section 9 not found!")

def inspect_state_md():
    path = os.path.join(BASE_DIR, "State.md")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    print("\n=== STATE.MD FULL TEXT ===")
    print(text)

def inspect_context_md():
    path = os.path.join(BASE_DIR, "context.md")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    print("\n=== CONTEXT.MD FULL TEXT ===")
    print(text)

def inspect_roadmap_md():
    path = os.path.join(BASE_DIR, "Roadmap.md")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    print("\n=== ROADMAP.MD PHASES 5-7 ===")
    p5_match = re.search(r"## Phase 5.*", text, re.DOTALL)
    if p5_match:
        print(p5_match.group(0))
    else:
        print("Phase 5 not found in Roadmap.md!")

if __name__ == "__main__":
    inspect_arch_sec10()
    inspect_arch_sec9()
    inspect_state_md()
    inspect_context_md()
    inspect_roadmap_md()
