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
print("CHECK 2: INTERNAL & CROSS SECTION / ITEM / FEATURE / DECISION REFERENCES")
print("================================================================================")

# 1. Parse all section headers per document
doc_headers = {}
for doc_name, text in contents.items():
    doc_headers[doc_name] = []
    for line in text.splitlines():
        if line.startswith("#"):
            hdr = line.lstrip("#").strip()
            doc_headers[doc_name].append(hdr)

# Print high level section structures
print("\n--- Document Main Sections ---")
for doc_name, hdrs in doc_headers.items():
    print(f"\n{doc_name} main top-level headers:")
    for h in hdrs:
        if h.startswith("1") or h.startswith("2") or h.startswith("3") or h.startswith("4") or h.startswith("5") or h.startswith("6") or h.startswith("7") or h.startswith("8") or h.startswith("9") or h.startswith("10") or h.startswith("11") or h.startswith("12") or h.startswith("13") or h.startswith("14") or h.startswith("15") or h.startswith("16"):
            print(f"  - {h}")

# 2. Extract and test section symbol references (§) across all files
print("\n--- Extracting Section (§) references ---")
section_refs = []
for doc_name, text in contents.items():
    lines = text.splitlines()
    for idx, line in enumerate(lines, 1):
        # find all § references
        matches = re.findall(r'§\s*(\d+(?:\.\d+)*)', line)
        for m in matches:
            section_refs.append((doc_name, idx, m, line.strip()))

print(f"Total § section references found: {len(section_refs)}")
# Let's verify each § reference against document structures
for doc_name, line_num, sec_num, line_str in section_refs:
    # Check if section number exists in architecture.md or the doc itself
    # Most § references in TRD/PRD/State/context refer to architecture.md sections (e.g. §1, §2, §3... §16) or internal
    found_in_arch = any(h.startswith(sec_num) for h in doc_headers["architecture.md"])
    found_in_self = any(h.startswith(sec_num) for h in doc_headers[doc_name])
    found_in_prd = any(h.startswith(sec_num) for h in doc_headers["PRD.md"])
    found_in_trd = any(h.startswith(sec_num) for h in doc_headers["TRD.md"])
    
    status = "OK" if (found_in_arch or found_in_self or found_in_prd or found_in_trd) else "UNMATCHED"
    if status == "UNMATCHED":
        print(f"[{status}] {doc_name}:L{line_num} refers to §{sec_num} -> Line: {line_str}")

# 3. Verify Items (Item 1 to Item 24)
print("\n--- Verifying Items 1 to 24 across documents ---")
item_counts = {doc_name: {} for doc_name in docs}
for doc_name, text in contents.items():
    for item_num in range(1, 30):
        # search for Item item_num
        matches = re.findall(rf'\bItem\s+{item_num}\b', text, re.IGNORECASE)
        if matches:
            item_counts[doc_name][item_num] = len(matches)

print("\nItem counts breakdown (Item 1 to 24):")
for item_num in range(1, 26):
    present_in = [doc for doc in docs if item_num in item_counts[doc]]
    if item_num > 24 and present_in:
        print(f"  WARNING: Item {item_num} found in {present_in}! (Expected max item is 24)")
    elif item_num <= 24 and not present_in:
        print(f"  WARNING: Item {item_num} NOT found in any document!")

# 4. Verify Features (F1 - F24)
print("\n--- Verifying Features F1 to F24 in PRD.md & other docs ---")
feature_counts = {doc_name: {} for doc_name in docs}
for doc_name, text in contents.items():
    for f_num in range(1, 30):
        matches = re.findall(rf'\bF{f_num}\b|\bFeature\s+F?{f_num}\b', text, re.IGNORECASE)
        if matches:
            feature_counts[doc_name][f_num] = len(matches)

for f_num in range(1, 26):
    present_in = [doc for doc in docs if f_num in feature_counts[doc]]
    if f_num > 24 and present_in:
        print(f"  WARNING: Feature F{f_num} found in {present_in}!")

# 5. Verify Decisions (Decision 1 to Decision 24)
print("\n--- Verifying Decisions 1 to 24 in context.md & other docs ---")
decision_counts = {doc_name: {} for doc_name in docs}
for doc_name, text in contents.items():
    for d_num in range(1, 30):
        matches = re.findall(rf'\bDecision\s+{d_num}\b', text, re.IGNORECASE)
        if matches:
            decision_counts[doc_name][d_num] = len(matches)

for d_num in range(1, 26):
    present_in = [doc for doc in docs if d_num in decision_counts[doc]]
    if d_num > 24 and present_in:
        print(f"  WARNING: Decision {d_num} found in {present_in}!")

# 6. Verify Modules (Module 1 to Module 24)
print("\n--- Verifying Subsystem Modules 1 to 24 in State.md & TRD.md ---")
module_counts = {doc_name: {} for doc_name in docs}
for doc_name, text in contents.items():
    for m_num in range(1, 30):
        matches = re.findall(rf'\bModule\s+{m_num}\b', text, re.IGNORECASE)
        if matches:
            module_counts[doc_name][m_num] = len(matches)

for m_num in range(1, 26):
    present_in = [doc for doc in docs if m_num in module_counts[doc]]
    if m_num > 24 and present_in:
        print(f"  WARNING: Module {m_num} found in {present_in}!")

# 7. Check specific cross-reference mentions in review_analysis.md
print("\n--- Checking review_analysis.md cross-references ---")
for line_num, line in enumerate(contents["review_analysis.md"].splitlines(), 1):
    if "see" in line.lower() or "refer" in line.lower() or "§" in line or "proposal" in line.lower():
        # sample line
        pass

