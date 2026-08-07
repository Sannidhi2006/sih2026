import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

files = {
    'arch': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md',
    'prd': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md',
    'trd': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md'
}

for doc, path in files.items():
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    print(f'=== {doc} ===')
    for line in text.splitlines():
        if any(w in line.lower() for w in ['royalty', 'skp', '3.0%', '2.5%']):
            print(f'  {line[:140]}')
