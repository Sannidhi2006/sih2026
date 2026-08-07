import os
import re
import sys

TARGET_FILES = [
    r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md",
    r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md",
    r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md",
    r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\State.md",
    r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\context.md",
    r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\Roadmap.md",
    r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\review_analysis.md"
]

def check_file_existence():
    print("=== CHECK 1: File Existence ===")
    missing = []
    for filepath in TARGET_FILES:
        if not os.path.exists(filepath):
            print(f"FAIL: File missing: {filepath}")
            missing.append(filepath)
        else:
            print(f"PASS: {os.path.basename(filepath)} ({os.path.getsize(filepath)} bytes)")
    return len(missing) == 0

def check_latex_math_syntax():
    print("\n=== CHECK 2: LaTeX Math Syntax (Rule R7: Single $ only, 0 $$) ===")
    violation_count = 0
    for filepath in TARGET_FILES:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        
        # Search for $$
        matches = re.findall(r"\$\$.*?\$\$", content, re.DOTALL)
        # Also check for standalone $$
        double_dollars = content.count("$$")
        
        if double_dollars > 0:
            print(f"FAIL: {os.path.basename(filepath)} has {double_dollars} instances of '$$'!")
            for line_no, line in enumerate(content.splitlines(), start=1):
                if "$$" in line:
                    print(f"   Line {line_no}: {line.strip()}")
            violation_count += double_dollars
        else:
            print(f"PASS: {os.path.basename(filepath)} has 0 '$$' instances.")
            
    return violation_count == 0

def check_placeholders_and_facades():
    print("\n=== CHECK 3: Facade, Dummy, and Placeholder Text Detection ===")
    prohibited_keywords = ["lorem ipsum", "TODO: implement", "FIXME", "DUMMY_RESULT", "HARDCODED_PASS", "return True # placeholder"]
    violations = 0
    for filepath in TARGET_FILES:
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        for line_no, line in enumerate(lines, start=1):
            line_lower = line.lower()
            for kw in prohibited_keywords:
                if kw.lower() in line_lower:
                    print(f"FAIL: Prohibited keyword '{kw}' in {os.path.basename(filepath)} line {line_no}: {line.strip()}")
                    violations += 1
    if violations == 0:
        print("PASS: Zero dummy/facade/placeholder violations found across all documents.")
    return violations == 0

def check_header_footer_formatting():
    print("\n=== CHECK 4: Header, Footer, and Structural Formatting ===")
    violations = 0
    for filepath in TARGET_FILES:
        fname = os.path.basename(filepath)
        with open(filepath, "r", encoding="utf-8") as f:
            lines = [l.rstrip("\r\n") for l in f.readlines()]
        
        # Check dual H1
        h1_lines = [i for i, line in enumerate(lines) if line.startswith("# ")]
        if len(h1_lines) < 2 or h1_lines[0] != 0 or h1_lines[1] != 2:
            print(f"WARNING/FAIL: {fname} dual H1 header check. H1 line indices: {h1_lines}")
            violations += 1
        else:
            print(f"PASS: {fname} Dual H1 headers at lines 1 and 3.")
            
        # Check bold metadata block
        if len(lines) > 4 and lines[4].startswith("**"):
            print(f"PASS: {fname} Bold metadata block found at line 5.")
        else:
            print(f"FAIL: {fname} Missing bold metadata block at line 5.")
            violations += 1
            
        # Check Footer
        non_empty = [l for l in lines if l.strip()]
        last_line = non_empty[-1] if non_empty else ""
        expected_footer = f"*End of {fname}*"
        if last_line == expected_footer:
            print(f"PASS: {fname} Correct footer '{last_line}'.")
        else:
            print(f"FAIL: {fname} Incorrect footer: '{last_line}' (expected '{expected_footer}')")
            violations += 1
            
    return violations == 0

if __name__ == "__main__":
    c1 = check_file_existence()
    c2 = check_latex_math_syntax()
    c3 = check_placeholders_and_facades()
    c4 = check_header_footer_formatting()
    print(f"\nAudit Script Summary: c1={c1}, c2={c2}, c3={c3}, c4={c4}")
