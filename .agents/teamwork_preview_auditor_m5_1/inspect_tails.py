import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"
FILES = ["architecture.md", "TRD.md", "PRD.md", "Roadmap.md", "State.md", "context.md"]

def inspect_tails():
    print("=== TAILS INSPECTION OF ALL 6 FILES ===")
    for fn in FILES:
        path = os.path.join(BASE_DIR, fn)
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        print(f"\n==========================================")
        print(f"  FILE: {fn} (Total lines: {len(lines)})")
        print(f"==========================================")
        for i, l in enumerate(lines[-25:]):
            line_no = len(lines) - 25 + i + 1
            if line_no > 0:
                print(f"{line_no:4d}: {l.rstrip()}")

if __name__ == "__main__":
    inspect_tails()
