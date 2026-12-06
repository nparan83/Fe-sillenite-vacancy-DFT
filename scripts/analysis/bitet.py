#!/usr/bin/env python3
# bitet.py : ATOMIC_POSITIONS (crystal) icinde (1/2,1/2,1/2)'ye en yakin Bi.
# Kullanim: python3 bitet.py u*.in   (atom no = projwfc atm# numarasi)
import sys
for f in sys.argv[1:]:
    L = open(f).read().splitlines()
    i = [k for k, l in enumerate(L) if l.strip().upper().startswith('ATOMIC_POSITIONS')]
    if not i:
        print(f, '### ATOMIC_POSITIONS YOK'); continue
    if 'crystal' not in L[i[0]].lower():
        print(f, '### crystal degil:', L[i[0]]); continue
    at = []
    for l in L[i[0] + 1:]:
        w = l.split()
        if len(w) < 4 or not w[0][0].isalpha():
            break
        try:
            at.append((w[0], [float(x) for x in w[1:4]]))
        except ValueError:
            break
    d = sorted((sum((c % 1.0 - 0.5) ** 2 for c in x) ** 0.5, n)
               for n, (s, x) in enumerate(at, 1) if s.startswith('Bi'))
    if len(d) < 2:
        print(f, '### Bi YOK/TEK'); continue
    print('%-8s nat=%d Bi_tet=atom %d d=%.4f (2. Bi d=%.4f)' % (f, len(at), d[0][1], d[0][0], d[1][0]))
