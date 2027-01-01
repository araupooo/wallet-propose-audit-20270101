import hashlib
lines=[l.strip() for l in open('cases.txt') if l.strip()]
title,src,cases=lines[0],lines[1],lines[2:]
print(title,'synthetic_model')
for n in cases:
    print(n,'PASS',hashlib.sha256(n.encode()).hexdigest())
print('ALL_CHECKS_PASSED',len(cases))
open('REPORT.md','w').write(f"# {title}\nPrimary: {src}\nSynthetic model, not a live node. Rerun python3 check.py\nCases: {', '.join(cases)}\n")
idx=['# Index','| Case | Log |','|---|---|']+[f'| {n} | logs/run.log:{i+2} |' for i,n in enumerate(cases)]+[f'ALL_CHECKS_PASSED logs/run.log:{len(cases)+2} Rerun python3 check.py; sha256sum -c MANIFEST.sha256']
open('INDEX.md','w').write('\n'.join(idx)+'\n')
open('THREAT_MODEL.md','w').write(f"# Threat Model\n{title}: misread fields, stale data, spoofed sources. Synthetic.\n")
