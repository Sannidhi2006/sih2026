import os
import re

FILES = [
    "architecture.md",
    "TRD.md",
    "PRD.md",
    "Roadmap.md",
    "State.md",
    "context.md"
]

EXPECTED_VERSIONS = {
    "architecture.md": "1.3.0",
    "TRD.md": "1.3.0",
    "PRD.md": "1.3.0",
    "Roadmap.md": "1.2.0",
    "State.md": "1.3.0",
    "context.md": "1.3.0"
}

BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"

def check_file(filename):
    filepath = os.path.join(BASE_DIR, filename)
    if not os.path.exists(filepath):
        return False, f"File {filename} does not exist."
    
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
        lines = content.splitlines()

    report = []
    
    # 1. Check version
    exp_ver = EXPECTED_VERSIONS[filename]
    ver_match = re.search(r"\*\*Version\*\*:\s*([0-9\.]+)", content)
    if not ver_match:
        report.append(f"FAIL: Version string missing or malformed in {filename}")
    elif ver_match.group(1) != exp_ver:
        report.append(f"FAIL: Expected version {exp_ver}, got {ver_match.group(1)} in {filename}")
    else:
        report.append(f"PASS: Version {exp_ver} matches in {filename}")

    # 2. Check Dual # H1 lines at document top
    h1_lines = [l for l in lines if l.startswith("# ") and not l.startswith("## ")]
    if len(h1_lines) != 2:
        report.append(f"FAIL: Expected exactly 2 H1 '#' lines, found {len(h1_lines)} in {filename}: {h1_lines}")
    else:
        report.append(f"PASS: Exactly 2 H1 '#' lines in {filename}")

    # 3. Check Metadata block
    meta_found = any("**Version**:" in l for l in lines[:15]) and any("**Status**:" in l for l in lines[:15])
    if not meta_found:
        report.append(f"FAIL: Metadata block missing or incomplete near top of {filename}")
    else:
        report.append(f"PASS: Metadata block present near top of {filename}")

    # 4. Check Separators '---'
    sep_count = sum(1 for l in lines if l.strip() == "---")
    report.append(f"INFO: Separator '---' count in {filename}: {sep_count}")

    # 5. Check Footer
    expected_footer = f"*End of {filename}*"
    footer_found = False
    for l in lines[-10:]:
        if l.strip() == expected_footer:
            footer_found = True
            break
    if not footer_found:
        report.append(f"FAIL: Expected footer '{expected_footer}' not found in last 10 lines of {filename}")
    else:
        report.append(f"PASS: Footer '{expected_footer}' verified in {filename}")

    # 6. Check tail duplication or corruption
    # Check if last 5 lines repeat or have weird trailing noise after footer
    tail_nonempty = [l.strip() for l in lines if l.strip()]
    if tail_nonempty and tail_nonempty[-1] != expected_footer:
        report.append(f"FAIL: Footer '{expected_footer}' is NOT the very last non-empty line of {filename}. Last line is: '{tail_nonempty[-1]}'")
    else:
        report.append(f"PASS: Footer is final non-empty line in {filename}")

    # 7. Check for double dollar LaTeX math $$...$$
    double_dollar = re.findall(r"\$\$.*?\$\$", content, re.DOTALL)
    if double_dollar:
        report.append(f"FAIL: Found double-dollar LaTeX math in {filename}: {len(double_dollar)} instances")
    else:
        report.append(f"PASS: No double-dollar LaTeX math found in {filename}")

    # 8. Check for markdown hyperlinks to docs like [architecture.md](...) or [TRD.md](...)
    doc_links = re.findall(r"\[[^\]]+\.md\]\([^\)]+\)", content)
    if doc_links:
        report.append(f"FAIL: Found markdown hyperlinks for documents in {filename}: {doc_links[:5]}")
    else:
        report.append(f"PASS: No markdown doc hyperlinks found in {filename}")

    return True, "\n".join(report)

def main():
    print("=== AUDIT SCRIPT RUN ===")
    for filename in FILES:
        print(f"\n--- Checking {filename} ---")
        ok, res = check_file(filename)
        print(res)

if __name__ == "__main__":
    main()
