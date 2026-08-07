import re

files = {
    'arch': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md',
    'prd': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md',
    'trd': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md'
}

for doc, path in files.items():
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    print(f'=== {doc} ===')
    for q in ['400', '1.8', 'royalty', '10^{-7}', '10^-7', '1.0']:
        matches = [line.strip() for line in text.splitlines() if q.lower() in line.lower()]
        print(f'  Query "{q}": {len(matches)} lines')
        for m in matches[:3]:
            print(f'    - {m[:120]}')
