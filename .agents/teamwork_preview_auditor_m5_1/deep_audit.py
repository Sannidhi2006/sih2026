import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"
FILES = ["architecture.md", "TRD.md", "PRD.md", "Roadmap.md", "State.md", "context.md"]

def examine_metadata_and_headers():
    print("=== METADATA & HEADER EXAMINATION ===")
    for fn in FILES:
        path = os.path.join(BASE_DIR, fn)
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        print(f"\n--- {fn} Top 15 Lines ---")
        for i, l in enumerate(lines[:15]):
            print(f"{i+1:2d}: {l.rstrip()}")

def examine_trd_h1():
    print("\n=== TRD.md H1 HEADERS ===")
    path = os.path.join(BASE_DIR, "TRD.md")
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for i, l in enumerate(lines):
        if l.startswith("# "):
            print(f"Line {i+1}: {l.rstrip()}")

def examine_double_dollars():
    print("\n=== DOUBLE DOLLARS ($$) IN FILES ===")
    for fn in FILES:
        path = os.path.join(BASE_DIR, fn)
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        for i, l in enumerate(lines):
            if "$$" in l:
                print(f"{fn}:{i+1}: {l.rstrip()}")

if __name__ == "__main__":
    examine_metadata_and_headers()
    examine_trd_h1()
    examine_double_dollars()
