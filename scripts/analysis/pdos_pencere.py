#!/usr/bin/env python3
# pdos_pencere.py : pdos_ozet.dat (E-EF Fe_3d Bitet_6s Bitet_6p Bikaf_6s Bikaf_6p O_2p)
# Bi_tet 6s/6p: dolu (E<0) / bos (E>0) integrali + 6s profili: [-12,-8] sonra 1 eV kutular -> +3.
# Kullanim: python3 pdos_pencere.py pdos_uS0/pdos_ozet.dat pdos_uB0/pdos_ozet.dat ...
import sys
import numpy as np

def oku(f):
    R = []
    for l in open(f):
        w = l.split()
        try:
            R.append([float(x) for x in w])
        except ValueError:
            continue
    A = np.array([r for r in R if len(r) == 7])
    if A.size == 0:
        sys.exit('### %s: 7 kolonlu sayisal satir YOK -> DUR' % f)
    return A

def integ(y, x):
    return float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(x)))

if __name__ == "__main__":
    B = np.r_[-12, np.arange(-8, 4)]
    print('%-28s %7s %7s %7s %7s | 6s kutulari %s' % ('dosya', 's_dolu', 's_bos', 'p_dolu', 'p_bos',
          ' '.join('%+d' % b for b in B[:-1])))
    for f in sys.argv[1:]:
        A = oku(f)
        E = A[:, 0]
        if E.min() > -5 or E.max() < 3:
            print('### %s: enerji araligi dar (%.1f..%.1f) -> E-EF kaymasi?' % (f, E.min(), E.max()))
        o, u = E <= 0, E >= 0
        s, p = A[:, 2], A[:, 3]
        if s.max() == 0:
            print('### %s: Bitet_6s hep 0 -> eslesme bozuk (K7)' % f); continue
        k = []
        for a, b in zip(B[:-1], B[1:]):
            m = (E >= a) & (E <= b)
            k.append(integ(s[m], E[m]) if m.sum() > 1 else 0.0)
        print('%-28s %7.3f %7.3f %7.3f %7.3f | %s' % (f[-28:], integ(s[o], E[o]), integ(s[u], E[u]),
              integ(p[o], E[o]), integ(p[u], E[u]), ' '.join('%4.2f' % v for v in k)))
