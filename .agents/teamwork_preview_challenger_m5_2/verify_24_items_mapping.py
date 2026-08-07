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
print("AUDIT: 24-ITEM MATRIX ALIGNMENT ACROSS DOCUMENTS")
print("================================================================================")

# Extract Item 1 to 24 titles from architecture.md Section 16
arch_matrix_items = {}
lines = contents["architecture.md"].splitlines()
in_matrix = False
for line in lines:
    if "Post-24-Item Technical Upgrade Master Specification Matrix" in line or "§16" in line:
        in_matrix = True
    if in_matrix and line.startswith("|") and not line.startswith("| Item") and not line.startswith("|---"):
        parts = [p.strip() for p in line.split("|")]
        if len(parts) >= 3:
            item_num_str = parts[1]
            m = re.search(r'\d+', item_num_str)
            if m:
                item_num = int(m.group(0))
                title = parts[2]
                arch_matrix_items[item_num] = title

print(f"Extracted {len(arch_matrix_items)} items from architecture.md §16:")
for k in sorted(arch_matrix_items.keys()):
    print(f"  Item {k}: {arch_matrix_items[k]}")

# Now let's check context.md Decisions 1 to 24
context_decisions = {}
in_decisions = False
for line in contents["context.md"].splitlines():
    if "Core Architectural Decisions Log" in line:
        in_decisions = True
    if in_decisions and line.startswith("### Decision"):
        m = re.search(r'Decision\s+(\d+):\s*(.*)', line)
        if m:
            d_num = int(m.group(1))
            d_title = m.group(2).strip()
            context_decisions[d_num] = d_title

print(f"\nExtracted {len(context_decisions)} decisions from context.md Section 2:")
for k in sorted(context_decisions.keys()):
    print(f"  Decision {k}: {context_decisions[k]}")

# Now let's check State.md SRI Modules 1 to 24
state_modules = {}
in_sri = False
for line in contents["State.md"].splitlines():
    if "System Readiness Index" in line:
        in_sri = True
    if in_sri and line.startswith("| **Module"):
        parts = [p.strip() for p in line.split("|")]
        if len(parts) >= 2:
            m = re.search(r'Module\s+(\d+):\s*(.*?)\s*\[(.*?)\]', parts[1])
            if m:
                m_num = int(m.group(1))
                m_title = m.group(2)
                m_code = m.group(3)
                state_modules[m_num] = (m_title, m_code)

print(f"\nExtracted {len(state_modules)} modules from State.md Section 1:")
for k in sorted(state_modules.keys()):
    print(f"  Module {k}: {state_modules[k][0]} [{state_modules[k][1]}]")

# Compare Titles & Codes across Item N vs Decision N vs Module N
print("\n--- Cross-Check Items vs Decisions vs SRI Modules ---")
for i in range(1, 25):
    arch_t = arch_matrix_items.get(i, "MISSING")
    dec_t = context_decisions.get(i, "MISSING")
    mod_t = state_modules.get(i, ("MISSING", ""))[0]
    print(f"Item {i:02d}:")
    print(f"  arch.md : {arch_t}")
    print(f"  context : {dec_t}")
    print(f"  State.md: {mod_t}")
