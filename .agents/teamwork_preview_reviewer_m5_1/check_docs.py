import re

files = {
    'arch': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md',
    'prd': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md',
    'trd': r'c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md'
}

contents = {}
for k, v in files.items():
    with open(v, 'r', encoding='utf-8') as f:
        contents[k] = f.read()

checks = [
    ('M31 Prime Field', [r'2\^{31}\s*-\s*1', r'2147483647', r'M31']),
    ('Gitcoin Passport Score >= 20.0', [r'20\.0']),
    ('PoTI Threshold >= 0.85', [r'0\.85']),
    ('Memory Decay Trigger < 0.50', [r'0\.50']),
    ('Prerequisite Gate 0.30', [r'0\.30']),
    ('Gradient Distance 10^-5', [r'10\^\{-5\}', r'10\^-5']),
    ('SKP Stake 10,000', [r'10,?000']),
    ('SKP Royalty 3.0%', [r'3\.0%']),
    ('MCTS Depth <= 2', [r'Depth.*2', r'depth.*2']),
    ('MCTS Timeout 400ms', [r'400\s*ms']),
    ('Turn SLA 1.8s', [r'1\.8\s*s']),
    ('First Token SLA 1.0s', [r'1\.0\s*s']),
    ('DeltaChannels >= 1.2', [r'1\.2']),
    ('Poincaré Norm Clipping 1 - 10^-7', [r'10\^\{-7\}', r'10\^-7']),
    ('Hamming 3072-bit', [r'3072']),
    ('Speculative Speedup 2.09', [r'2\.09']),
]

for label, patterns in checks:
    print(f'=== Check: {label} ===')
    for doc, text in contents.items():
        found = False
        for p in patterns:
            m = re.findall(p, text, re.IGNORECASE)
            if m:
                found = True
                print(f'  {doc}: MATCHED ({len(m)} times via "{p}")')
                break
        if not found:
            print(f'  {doc}: NOT FOUND')
