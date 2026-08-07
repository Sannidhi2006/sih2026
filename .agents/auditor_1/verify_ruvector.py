import re

with open(r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md", "r", encoding="utf-8") as f:
    arch = f.read()

sec15_split = arch.split("## 15. External Architectural Review Evaluation")
active_specs = sec15_split[0]
sec15 = sec15_split[1] if len(sec15_split) > 1 else ""

ruvector_regex = re.compile(r"\bRuVector\b", re.IGNORECASE)

print(f"RuVector in Active Specs (1-14): {ruvector_regex.findall(active_specs)}")
print(f"RuVector in Section 15: {len(ruvector_regex.findall(sec15))} matches")
