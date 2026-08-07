import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

content = open(r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\review_analysis.md', encoding='utf-8').read()

print("Length of review_analysis.md:", len(content))

# Extract headings and decision statuses
decisions = re.findall(r'(Proposal \d+.*?\n.*?Status:.*?\n)', content, re.IGNORECASE)
for d in decisions:
    print("---")
    print(d.strip())

# Also search for table entries or structured sections
sections = re.findall(r'### (Proposal \d+[:\s\S]*?)(?=### Proposal|\Z)', content)
print(f"\nFound {len(sections)} proposal sections.")
