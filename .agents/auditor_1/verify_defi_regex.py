import re

with open(r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md", "r", encoding="utf-8") as f:
    arch = f.read()

sec15_split = arch.split("## 15. External Architectural Review Evaluation")
active_specs = sec15_split[0]
sec15 = sec15_split[1] if len(sec15_split) > 1 else ""

defi_regex = re.compile(r"\b(DeFi|Universal Basic Capital)\b", re.IGNORECASE)

defi_in_active_matches = defi_regex.findall(active_specs)
defi_in_sec15_matches = defi_regex.findall(sec15)

print(f"DeFi / UBC regex matches in Active Specs (1-14): {defi_in_active_matches}")
print(f"DeFi / UBC regex matches in Section 15: {defi_in_sec15_matches}")
