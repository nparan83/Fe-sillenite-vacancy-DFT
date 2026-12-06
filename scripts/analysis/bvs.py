#!/usr/bin/env python3
# bvs.py : bag degerlik toplami (Brese & O'Keeffe, Acta Cryst. B47 (1991) 192, Tablo 2; b = 0.37 A).
# R0: Bi(III)-O 2.09, Bi(V)-O 2.06, Fe(III)-O 1.759. Tum O <= 3.5 A. PBE ve x0.9828 olcekli.
# kafes_bi.py ile ayni dizinde. Kullanim: python3 bvs.py 08_paw_U/pos{Saf,A,B,C}_relax.pos
import sys
import numpy as np
from kafes_bi import oku, mes
B, S, RC = 0.37, 0.9828, 3.5
R0 = {'Bi3': 2.09, 'Bi5': 2.06, 'Fe3': 1.759}

def v(d, r0, s=1.0):
    d = d[d <= RC] * s
    return float(np.exp((r0 - d) / B).sum())

if __name__ == "__main__":
    print('%-28s %s' % ('dosya', 'Bi_tet[R0 III] Bi_tet[R0 V] | Fe[III] | kafes Bi ort(std)  -- PBE / x0.9828'))
    for f in sys.argv[1:]:
        sp, X = oku(f)
        O = [i for i, s in enumerate(sp) if s.startswith('O')]
        bi = [i for i, s in enumerate(sp) if s.startswith('Bi')]
        fe = [i for i, s in enumerate(sp) if s.startswith('Fe')]
        t = min(bi, key=lambda i: np.linalg.norm(X[i] % 1.0 - 0.5))
        dt, df = mes(X, t, O), mes(X, fe[0], O)
        kf = [mes(X, i, O) for i in bi if i != t]
        out = []
        for s in (1.0, S):
            k = np.array([v(d, R0['Bi3'], s) for d in kf])
            out.append('%5.2f %5.2f | %4.2f | %4.2f(%4.2f)' % (v(dt, R0['Bi3'], s), v(dt, R0['Bi5'], s),
                                                            v(df, R0['Fe3'], s), k.mean(), k.std()))
        print('%-28s %s  //  %s' % (f[-28:], out[0], out[1]))
