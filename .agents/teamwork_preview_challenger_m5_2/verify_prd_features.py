import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

prd_path = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md"
with open(prd_path, 'r', encoding='utf-8') as f:
    text = f.read()

print("================================================================================")
print("EXTRACTING PRD.MD FEATURES F1 TO F24")
print("================================================================================")

features = {}
for line in text.splitlines():
    if line.startswith("### Feature F") or line.startswith("## Feature F") or line.startswith("### F"):
        print(line)
    # search for Feature F_X or F_X in headers/tables
    m = re.search(r'Feature\s+F-?(\d+):\s*(.*)', line, re.IGNORECASE)
    if m:
        f_num = int(m.group(1))
        f_title = m.group(2).strip()
        features[f_num] = f_title
    else:
        m2 = re.search(r'###\s*F(\d+):\s*(.*)', line)
        if m2:
            f_num = int(m2.group(1))
            f_title = m2.group(2).strip()
            features[f_num] = f_title

print(f"\nExtracted {len(features)} features from PRD.md:")
for k in sorted(features.keys()):
    print(f"  Feature F{k:02d}: {features[k]}")

