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

print("--- Exact Quotes & Lines for Handoff Report ---")

# 1. Broken §14.1 quotes
print("\n[Finding 1: Broken §14.1 Cross-References]")
for doc in ["architecture.md", "review_analysis.md"]:
    for idx, line in enumerate(contents[doc].splitlines(), 1):
        if "§14.1" in line:
            print(f"{doc}:L{idx} -> {line.strip()}")

# 2. SKP Royalty Discrepancy quotes
print("\n[Finding 2: SKP Royalty Discrepancy]")
print(f"PRD.md:L194 -> {contents['PRD.md'].splitlines()[193].strip()}")
print(f"architecture.md:L1119 -> {contents['architecture.md'].splitlines()[1118].strip()}")
print(f"architecture.md:L1564 -> {contents['architecture.md'].splitlines()[1563].strip()}")
print(f"TRD.md:L30 -> {contents['TRD.md'].splitlines()[29].strip()[:100]}...")
print(f"TRD.md:L666 -> {contents['TRD.md'].splitlines()[665].strip()}")

# 3. Ambient UX Duration Discrepancy quotes
print("\n[Finding 3: Ambient UX Intervention Duration Discrepancy]")
print(f"PRD.md:L145 -> {contents['PRD.md'].splitlines()[144].strip()}")
print(f"architecture.md:L1010 -> {contents['architecture.md'].splitlines()[1009].strip()}")
print(f"TRD.md:L33 -> {contents['TRD.md'].splitlines()[32].strip()[:100]}...")
print(f"Roadmap.md:L148 -> {contents['Roadmap.md'].splitlines()[147].strip()}")
print(f"context.md:L132 -> {contents['context.md'].splitlines()[131].strip()}")

# 4. Stwo STARK Verification Latency Discrepancy quotes
print("\n[Finding 4: Stwo STARK Verification Latency Discrepancy]")
print(f"PRD.md:L111 -> {contents['PRD.md'].splitlines()[110].strip()[-80:]}")
print(f"Roadmap.md:L46 -> {contents['Roadmap.md'].splitlines()[45].strip()[-80:]}")

# 5. TRD.md Item 8 and Item 22 heading quotes
print("\n[Finding 5: TRD.md Section Title Item Mappings]")
print(f"TRD.md:L40 -> {contents['TRD.md'].splitlines()[39].strip()}")
print(f"TRD.md:L31 -> {contents['TRD.md'].splitlines()[30].strip()[:100]}...")
print(f"TRD.md:L250 -> {contents['TRD.md'].splitlines()[249].strip()}")

