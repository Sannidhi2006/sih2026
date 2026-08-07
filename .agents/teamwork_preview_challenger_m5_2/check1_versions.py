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
print("CHECK 1: EXACT DOCUMENT VERSION HEADERS AND CROSS-DOC VERSION REFERENCES")
print("================================================================================")

for name, text in contents.items():
    print(f"\n--- Document Header: {name} ---")
    lines = text.splitlines()
    for i, line in enumerate(lines[:20], 1):
        if "Version" in line or "version" in line or "Baseline" in line or "Status" in line:
            print(f"  Line {i}: {line}")

print("\n--- Searching for Document Version Cross-References across text ---")
doc_names_pattern = r'(architecture\.md|PRD\.md|TRD\.md|Roadmap\.md|State\.md|context\.md|review_analysis\.md|architecture|PRD|TRD|Roadmap|State|context)'

for name, text in contents.items():
    lines = text.splitlines()
    for i, line in enumerate(lines, 1):
        # look for mentions of version numbers like v1.X.Y or 1.X.Y near doc names
        matches = re.findall(rf'{doc_names_pattern}[^\n]*?v?\d+\.\d+\.\d+', line, re.IGNORECASE)
        if matches:
            # print line
            print(f"[{name} L{i}]: {line.strip()}")
