import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"

path = os.path.join(BASE_DIR, "State.md")
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

print("=== STATE.MD SUBSYSTEM READINESS INDEX (SRI) TABLE ===")
print(text)
