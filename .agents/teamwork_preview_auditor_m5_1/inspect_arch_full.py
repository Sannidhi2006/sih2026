import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"

def inspect_arch_sections():
    path = os.path.join(BASE_DIR, "architecture.md")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    
    print("=== ARCHITECTURE.MD SECTIONS 7-12 INSPECTION ===")
    
    sec7 = re.search(r"## 7\..*?(?=## 8\.)", text, re.DOTALL)
    sec8 = re.search(r"## 8\..*?(?=## 9\.)", text, re.DOTALL)
    sec9 = re.search(r"## 9\..*?(?=## 10\.)", text, re.DOTALL)
    sec10 = re.search(r"## 10\..*?(?=## 11\.)", text, re.DOTALL)
    sec11 = re.search(r"## 11\..*?(?=## 12\.)", text, re.DOTALL)
    sec12 = re.search(r"## 12\..*?(?=\n---\n|\Z)", text, re.DOTALL)

    print("--- SECTION 7 ---")
    if sec7: print(sec7.group(0)[:1500])
    print("--- SECTION 8 ---")
    if sec8: print(sec8.group(0)[:1500])
    print("--- SECTION 9 ---")
    if sec9: print(sec9.group(0)[:1500])
    print("--- SECTION 10 ---")
    if sec10: print(sec10.group(0)[:1500])
    print("--- SECTION 11 ---")
    if sec11: print(sec11.group(0)[:1500])
    print("--- SECTION 12 ---")
    if sec12: print(sec12.group(0)[:1500])

if __name__ == "__main__":
    inspect_arch_sections()
