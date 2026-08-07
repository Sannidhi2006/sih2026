import os
import re

doc_paths = {
    "architecture.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md",
    "PRD.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md",
    "TRD.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md",
    "Roadmap.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\Roadmap.md",
    "State.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\State.md",
    "context.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\context.md",
    "review_analysis.md": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\review_analysis.md"
}

print("--- VERSION TAG CHECK ---")
for name, path in doc_paths.items():
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            lines = [f.readline() for _ in range(20)]
        header = "".join(lines)
        print(f"\n=== {name} ===")
        print(header[:300])
    else:
        print(f"File NOT found: {path}")
