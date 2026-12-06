#!/usr/bin/env python3
# pos2xsf.py : QE crystal konumlari (.pos veya .in) -> VESTA icin XSF (kubik hucre a = 10.362485 A).
# Kullanim: python3 99_analiz/pos2xsf.py 08_paw_U/posB_relax.pos B.xsf
import sys
A0 = 10.362485
Z = {'Bi': 83, 'Fe': 26, 'O': 8}
at = []
for l in open(sys.argv[1]):
    w = l.split()
    if len(w) >= 4 and w[0] in Z:
        try:
            at.append((w[0], [float(x) * A0 for x in w[1:4]]))
        except ValueError:
            pass
if len(at) < 60:
    sys.exit('### %d atom okundu (beklenen 65/66) -> DUR' % len(at))
with open(sys.argv[2], 'w') as f:
    f.write('CRYSTAL\nPRIMVEC\n%.6f 0 0\n0 %.6f 0\n0 0 %.6f\nPRIMCOORD\n%d 1\n' % (A0, A0, A0, len(at)))
    for s, x in at:
        f.write('%d %12.6f %12.6f %12.6f\n' % (Z[s], *x))
print('yazildi %s: %d atom (Bi %d, Fe %d, O %d)' % (sys.argv[2], len(at), *[sum(a[0] == k for a in at) for k in ('Bi', 'Fe', 'O')]))
