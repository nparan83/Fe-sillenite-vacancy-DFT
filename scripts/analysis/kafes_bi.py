#!/usr/bin/env python3
# kafes_bi.py : Bi_tet-O ve kafes Bi-O mesafeleri (a=10.362485 A, crystal koordinat).
# Kafes Bi: k. en yakin O mesafesinin 24 Bi uzerinden ortalamasi/std -> Radaev 1991 (I23 ortalama).
# Kullanim: python3 kafes_bi.py 08_paw_U/posSaf_relax.pos 08_paw_U/posB_relax.pos [x.in ...]
import sys
import numpy as np
A0, S = 10.362485, 0.9828
RAD = [2.0675, 2.2201, 2.2434, 2.5735, 2.6230]

def oku(f):
    at = []
    for l in open(f):
        w = l.split()
        if len(w) >= 4 and w[0][0].isalpha():
            try:
                at.append((w[0], [float(x) for x in w[1:4]]))
            except ValueError:
                pass
    return [s for s, _ in at], np.array([x for _, x in at])

def mes(X, i, J):
    d = X[J] - X[i]
    d -= np.round(d)
    return np.sort(np.linalg.norm(d, axis=1) * A0)

if __name__ == "__main__":
    for f in sys.argv[1:]:
        sp, X = oku(f)
        if len(sp) < 60 or np.abs(X).max() > 1.5:
            print('### %s: nat=%d max|x|=%.2f -> crystal degil/eksik, DUR' % (f, len(sp), np.abs(X).max()))
            continue
        O = [i for i, s in enumerate(sp) if s.startswith('O')]
        bi = [i for i, s in enumerate(sp) if s.startswith('Bi')]
        t = min(bi, key=lambda i: np.linalg.norm(X[i] % 1.0 - 0.5))
        fe = [i for i, s in enumerate(sp) if s.startswith('Fe')]
        R = np.array([mes(X, i, O)[:6] for i in bi if i != t])
        print('== %s nat=%d nBi_kafes=%d Bi_tet=atom %d' % (f, len(sp), len(R), t + 1))
        print('   Bi_tet-O : %s' % ' '.join('%.3f' % x for x in mes(X, t, O)[:4]))
        if fe:
            print('   Fe-O     : %s' % ' '.join('%.3f' % x for x in mes(X, fe[0], O)[:4]))
        print('   kafes ort: %s' % ' '.join('%.3f' % x for x in R.mean(0)))
        print('   kafes std: %s' % ' '.join('%.3f' % x for x in R.std(0)))
        print('   ort x%.4f: %s' % (S, ' '.join('%.3f' % x for x in R.mean(0)[:5] * S)))
    print('   Radaev T3  : %s' % ' '.join('%.3f' % x for x in RAD))
