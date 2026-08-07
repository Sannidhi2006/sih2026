import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"

path = os.path.join(BASE_DIR, "architecture.md")
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

sec10_match = re.search(r"## 10\..*?(?=## 11\.)", text, re.DOTALL)
if sec10_match:
    print(sec10_match.group(0))
