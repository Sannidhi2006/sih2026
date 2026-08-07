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
print("COMPREHENSIVE CROSS-REFERENCE AUDIT")
print("================================================================================")

# Gather all headers and section IDs in every document
all_headers = {}
for doc_name, text in contents.items():
    all_headers[doc_name] = []
    lines = text.splitlines()
    for idx, line in enumerate(lines, 1):
        if line.startswith("#"):
            hdr = line.lstrip("#").strip()
            # Extract section numbers if present
            m = re.match(r'^(\d+(?:\.\d+)*)', hdr)
            sec_id = m.group(1) if m else None
            all_headers[doc_name].append((idx, hdr, sec_id))

print("Header counts:")
for doc_name, hdrs in all_headers.items():
    print(f"  {doc_name}: {len(hdrs)} headers")

# Scan every reference to Section / § / Feature / Decision / Module / Item / Deliverable
print("\n--- Scanning for potential broken cross-references ---")

for doc_name, text in contents.items():
    lines = text.splitlines()
    for idx, line in enumerate(lines, 1):
        # 1. Check § references
        secs = re.findall(r'§\s*(\d+(?:\.\d+)*)', line)
        for s in secs:
            # Check if section exists in architecture.md, PRD.md, TRD.md, or doc_name
            found = False
            for target_doc in ["architecture.md", doc_name, "PRD.md", "TRD.md", "State.md", "context.md"]:
                for h_idx, h_text, h_id in all_headers[target_doc]:
                    if h_id == s or (h_id and h_id.startswith(s + ".")):
                        found = True
                        break
                if found:
                    break
            if not found:
                print(f"  [MISSING SECTION REF §{s}] in {doc_name}:L{idx} -> {line.strip()[:100]}")

        # 2. Check "Section X.Y" or "Section X"
        sec_words = re.findall(r'Section\s+(\d+(?:\.\d+)*)', line, re.IGNORECASE)
        for s in sec_words:
            found = False
            for target_doc in ["architecture.md", doc_name, "PRD.md", "TRD.md"]:
                for h_idx, h_text, h_id in all_headers[target_doc]:
                    if h_id == s or (h_id and h_id.startswith(s + ".")):
                        found = True
                        break
                if found:
                    break
            if not found:
                print(f"  [MISSING SECTION REF 'Section {s}'] in {doc_name}:L{idx} -> {line.strip()[:100]}")

