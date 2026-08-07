import re

with open(r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md", "r", encoding="utf-8") as f:
    arch = f.read()

# Split into active specs (sections 1-14) vs section 15 (review synthesis)
sec15_split = arch.split("## 15. External Architectural Review Evaluation")
active_specs = sec15_split[0]
sec15 = sec15_split[1] if len(sec15_split) > 1 else ""

defi_in_active = "defi" in active_specs.lower() or "universal basic capital" in active_specs.lower()
defi_in_sec15 = "defi" in sec15.lower() and "reject" in sec15.lower()

print(f"DeFi / UBC in Active Specs (1-14): {defi_in_active} (Expected: False)")
print(f"DeFi / UBC in Section 15 as REJECTED: {defi_in_sec15} (Expected: True)")
