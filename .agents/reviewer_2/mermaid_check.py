import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

content = open(r'architecture.md', encoding='utf-8').read()
blocks = re.findall(r'```mermaid\n(.*?)```', content, re.DOTALL)

for idx, b in enumerate(blocks):
    print(f"================ MERMAID BLOCK {idx+1} ================")
    lines = b.splitlines()
    for l_i, line in enumerate(lines):
        print(f"{l_i+1:2d}: {line}")
    print("\n")
