#!/usr/bin/env python3
# rattle.py : sablon .in + konum dosyasi -> rastgele sarsilmis yeni .in (T13).
# Kullanim: python3 rattle.py sablon.in konum.pos yeni_ad genlik_A tohum
# Ornek:    python3 rattle.py 04_site_ABC/siteA.in 08_paw_U/posA_relax.pos siteA_r1 0.05 1
import sys, re
import numpy as np
A0 = 10.362485
sab, pos, ad, amp, tohum = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5])
L = open(sab).read().splitlines()
h = [i for i, l in enumerate(L) if l.strip().upper().startswith('ATOMIC_POSITIONS')]
if len(h) != 1 or 'crystal' not in L[h[0]].lower():
    sys.exit('### sablonda tek ATOMIC_POSITIONS (crystal) yok -> DUR')
nat = int(re.search(r'nat\s*=\s*(\d+)', open(sab).read()).group(1))
blok = L[h[0] + 1:h[0] + 1 + nat]
P = [l.split() for l in open(pos) if len(l.split()) >= 4 and l.split()[0][0].isalpha()]
P = [w for w in P if re.match(r'^-?\d', w[1])]
if len(P) != nat or [w[0] for w in P] != [b.split()[0] for b in blok]:
    sys.exit('### atom sayisi/tur sirasi uyusmuyor (%d vs %d) -> DUR' % (len(P), nat))
rng = np.random.default_rng(tohum)
d = rng.uniform(-amp, amp, (nat, 3)) / A0
yeni = ['%-4s %14.10f %14.10f %14.10f' % (w[0], *(np.array(w[1:4], float) + d[i]))
        + ('  ' + ' '.join(blok[i].split()[4:]) if len(blok[i].split()) > 4 else '')
        for i, w in enumerate(P)]
t = '\n'.join(L[:h[0] + 1] + yeni + L[h[0] + 1 + nat:]) + '\n'
t = re.sub(r"prefix\s*=\s*'[^']*'", "prefix='%s'" % ad, t)
t = re.sub(r"outdir\s*=\s*'[^']*'", "outdir='./out_%s'" % ad, t)
open(ad + '.in', 'w').write(t)
print('yazildi %s.in  nat=%d  max|d|=%.3f A  tohum=%d' % (ad, nat, np.abs(d).max() * A0, tohum))
