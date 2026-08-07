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
print("SECTION PARSING IN ARCHITECTURE.MD")
print("================================================================================")

arch_lines = contents["architecture.md"].splitlines()
arch_sections = []
for i, line in enumerate(arch_lines, 1):
    if line.startswith("#"):
        arch_sections.append((i, line))
        if any(sec in line for sec in ["14", "15", "16", "Master", "Matrix", "Gating"]):
            print(f"L{i}: {line}")

print("\n--- All Top-level and sub-level headers in architecture.md ---")
for i, line in arch_sections:
    # filter to numbered ones or important ones
    if re.match(r'^#+\s*(\d+(\.\d+)*)', line):
        print(f"L{i}: {line}")

print("\n================================================================================")
print("SEARCHING FOR ALL § REFERENCES ACROSS ALL DOCS AND MATCHING EXACT HEADERS")
print("================================================================================")

# Gather all section numbers defined in architecture.md, PRD.md, TRD.md, Roadmap.md, State.md, context.md
all_defined_sections = {}
for doc_name, text in contents.items():
    all_defined_sections[doc_name] = set()
    for line in text.splitlines():
        # Match header line starting with numbers like "## 1.2", "# 1.", "### 3.2.1"
        m = re.search(r'^#+\s*(\d+(?:\.\d+)*)', line)
        if m:
            all_defined_sections[doc_name].add(m.group(1))

print("Defined section numbers in architecture.md:", sorted(list(all_defined_sections["architecture.md"])))
print("Defined section numbers in PRD.md:", sorted(list(all_defined_sections["PRD.md"])))
print("Defined section numbers in TRD.md:", sorted(list(all_defined_sections["TRD.md"])))

print("\n--- Checking all § references ---")
for doc_name, text in contents.items():
    for i, line in enumerate(text.splitlines(), 1):
        refs = re.findall(r'§\s*(\d+(?:\.\d+)*)', line)
        for r in refs:
            # Check if r is in architecture.md or doc_name
            in_arch = r in all_defined_sections["architecture.md"] or any(s.startswith(r + ".") for s in all_defined_sections["architecture.md"])
            in_self = r in all_defined_sections[doc_name] or any(s.startswith(r + ".") for s in all_defined_sections[doc_name])
            in_prd = r in all_defined_sections["PRD.md"] or any(s.startswith(r + ".") for s in all_defined_sections["PRD.md"])
            in_trd = r in all_defined_sections["TRD.md"] or any(s.startswith(r + ".") for s in all_defined_sections["TRD.md"])
            
            if not (in_arch or in_self or in_prd or in_trd):
                print(f"BROKEN SECTION REF: [{doc_name} L{i}] references §{r} | Line: {line.strip()}")

