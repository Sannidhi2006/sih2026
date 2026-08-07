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

print("================================================================================")
print("SLA 1: t_first_token")
print("================================================================================")
for doc_name, text in contents.items():
    for idx, line in enumerate(text.splitlines(), 1):
        if re.search(r't_first_token|first-token|first token', line, re.IGNORECASE):
            print(f"[{doc_name} L{idx}]: {line.strip()}")

print("\n================================================================================")
print("SLA 2: PoTI")
print("================================================================================")
for doc_name, text in contents.items():
    for idx, line in enumerate(text.splitlines(), 1):
        if re.search(r'PoTI|Proof of Socratic|Socratic Turn Index', line, re.IGNORECASE):
            print(f"[{doc_name} L{idx}]: {line.strip()}")

print("\n================================================================================")
print("SLA 3: d_grad")
print("================================================================================")
for doc_name, text in contents.items():
    for idx, line in enumerate(text.splitlines(), 1):
        if re.search(r'd_grad|d_{\\text{grad}}|gradient drift', line, re.IGNORECASE):
            print(f"[{doc_name} L{idx}]: {line.strip()}")

print("\n================================================================================")
print("SLA 4: M(t)")
print("================================================================================")
for doc_name, text in contents.items():
    for idx, line in enumerate(text.splitlines(), 1):
        if re.search(r'M\(t\)|Misinformation', line, re.IGNORECASE):
            print(f"[{doc_name} L{idx}]: {line.strip()}")

