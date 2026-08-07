import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

docs = {
    "architecture.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md",
    "PRD.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md",
    "TRD.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md",
    "Roadmap.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\Roadmap.md",
    "State.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\State.md",
    "context.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\context.md",
    "review_analysis.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\review_analysis.md"
}

contents = {}
for name, path in docs.items():
    with open(path, 'r', encoding='utf-8') as f:
        contents[name] = f.read()

print("================================================================================")
print("AUDITING EXPLICIT CROSS-REFERENCES TO ITEMS, FEATURES, DECISIONS, MODULES")
print("================================================================================")

for doc_name, text in contents.items():
    print(f"\n--- Checking Cross-References in {doc_name} ---")
    lines = text.splitlines()
    for idx, line in enumerate(lines, 1):
        # Find explicit Item X references
        item_matches = re.findall(r'\(Item\s+(\d+)\)|Item\s+(\d+)', line, re.IGNORECASE)
        for m in item_matches:
            num = m[0] if m[0] else m[1]
            num_int = int(num)
            if num_int < 1 or num_int > 24:
                print(f"  [INVALID ITEM REF] L{idx}: Item {num_int} -> {line.strip()}")
        
        # Find explicit Feature F_X or F_X references
        feat_matches = re.findall(r'Feature\s+F?-?(\d+)|\[F(\d+)\]', line, re.IGNORECASE)
        for m in feat_matches:
            num = m[0] if m[0] else m[1]
            num_int = int(num)
            if num_int < 1 or num_int > 24:
                print(f"  [INVALID FEATURE REF] L{idx}: Feature F{num_int} -> {line.strip()}")

        # Find explicit Decision X references
        dec_matches = re.findall(r'Decision\s+(\d+)', line, re.IGNORECASE)
        for m in dec_matches:
            num = int(m)
            if num < 1 or num > 24:
                print(f"  [INVALID DECISION REF] L{idx}: Decision {num} -> {line.strip()}")

        # Find explicit Module X references
        mod_matches = re.findall(r'Module\s+(\d+)', line, re.IGNORECASE)
        for m in mod_matches:
            num = int(m)
            if num < 1 or num > 24:
                print(f"  [INVALID MODULE REF] L{idx}: Module {num} -> {line.strip()}")

