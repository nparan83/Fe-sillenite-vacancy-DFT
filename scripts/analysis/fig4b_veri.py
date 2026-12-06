#!/usr/bin/env python3
# fig4b_veri.py : Sekil 4b - ince kutulu (0.05 A) radyal ELF profili, Bi_tet cevresi,
# bagli O (<=2.6 A) yonleri 45 derece maskeli. elf_nokta.py ile ayni dizinde olmali.
# Kullanim: python3 99_analiz/fig4b_veri.py cikti.dat saf=a.cube A=b.cube B=c.cube C=d.cube
import sys
import numpy as np
from elf_nokta import oku
R0, R1, DR = 0.8, 2.6, 0.05

def profil(f):
    Z, R, D, N, h = oku(f)
    say = {z: int((Z == z).sum()) for z in set(Z)}
    tur = {c: z for z, c in say.items()}
    bi = np.where(Z == tur[25])[0]
    O = np.where(Z == tur.get(40, tur.get(39)))[0]
    a = N * h
    t = min(bi, key=lambda i: np.linalg.norm((R[i] / a) % 1.0 - 0.5))
    c, m = R[t] / h, np.ceil((R1 + 0.1) / h).astype(int)
    ix = [np.arange(int(round(c[i])) - m[i], int(round(c[i])) + m[i] + 1) for i in range(3)]
    sub = D[np.ix_(*[ix[i] % N[i] for i in range(3)])]
    g = np.stack(np.meshgrid(*[ix[i] * h[i] - R[t][i] for i in range(3)], indexing='ij'), -1)
    r = np.linalg.norm(g, axis=-1)
    dO = R[O] - R[t]
    dO -= np.round(dO / a) * a
    ok = np.ones(r.shape, bool)
    for v in dO[np.linalg.norm(dO, axis=1) <= 2.6]:
        ok &= (g @ (v / np.linalg.norm(v))) < np.cos(np.radians(45)) * r
    lo = np.arange(R0, R1 - 1e-9, DR)
    y = []
    for x in lo:
        s = sub[ok & (r >= x) & (r < x + DR)]
        y.append(s.max() if s.size else np.nan)
    return lo + DR / 2, np.array(y)

if __name__ == "__main__":
    out, ad, Y = sys.argv[1], [], []
    for p in sys.argv[2:]:
        n, f = p.split('=', 1)
        x, y = profil(f)
        ad.append(n); Y.append(y)
        w = (x >= 1.0) & (x <= 1.6)
        print('%-4s maks[1.0,1.6]=%.3f @ %.3f A | r=1.2: %.3f' % (n, np.nanmax(y[w]), x[w][np.nanargmax(y[w])],
              y[np.argmin(abs(x - 1.225))]))
    np.savetxt(out, np.c_[x, np.array(Y).T], fmt='%.4f', header='r_A ' + ' '.join(ad))
    print('yazildi', out, len(x), 'satir')
