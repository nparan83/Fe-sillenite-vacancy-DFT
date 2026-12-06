#!/usr/bin/env python3
# elf_profil.py : Bi_tet cevresinde radyal ELF profili (bagli O<=2.6 A yonleri 45 derece maskeli)
# + pencere [1.2,1.8] A: ELFmax, acik yonle aci, en yakin O. elf_nokta.py ile ayni dizinde olmali.
# Kullanim: python3 99_analiz/elf_profil.py a_elf.cube b_elf.cube ...
import sys
import numpy as np
from elf_nokta import oku
K = np.round(np.arange(1.0, 2.61, 0.2), 1)

def analiz(f):
    Z, R, D, N, h = oku(f)
    say = {z: int((Z == z).sum()) for z in set(Z)}
    tur = {c: z for z, c in say.items()}
    bi = np.where(Z == tur[25])[0]
    O = np.where(Z == tur.get(40, tur.get(39)))[0]
    a = N * h
    t = min(bi, key=lambda i: np.linalg.norm((R[i] / a) % 1.0 - 0.5))
    c, m = R[t] / h, np.ceil(2.7 / h).astype(int)
    ix = [np.arange(int(round(c[i])) - m[i], int(round(c[i])) + m[i] + 1) for i in range(3)]
    sub = D[np.ix_(*[ix[i] % N[i] for i in range(3)])]
    g = np.stack(np.meshgrid(*[ix[i] * h[i] - R[t][i] for i in range(3)], indexing='ij'), -1)
    r = np.linalg.norm(g, axis=-1)
    dO = R[O] - R[t]
    dO -= np.round(dO / a) * a
    nb = dO[np.linalg.norm(dO, axis=1) <= 2.6]
    ok = np.ones(r.shape, bool)
    for v in nb:
        ok &= (g @ (v / np.linalg.norm(v))) < np.cos(np.radians(45)) * r
    prof = [np.where(ok & (r >= lo) & (r < lo + 0.2), sub, 0).max() for lo in K[:-1]]
    w = ok & (r >= 1.2) & (r <= 1.8)
    k = np.unravel_index(np.argmax(np.where(w, sub, -1)), sub.shape)
    ac = -np.sum(nb / np.linalg.norm(nb, axis=1)[:, None], axis=0)
    na = np.linalg.norm(ac)
    ang = np.degrees(np.arccos(np.clip(g[k] @ ac / (r[k] * na), -1, 1))) if na > 0.1 else float('nan')
    return len(nb), prof, sub[k], r[k], ang, na, np.linalg.norm(dO - g[k], axis=1).min()

if __name__ == "__main__":
    print('%-24s CN | maxELF r-kutulari %s | [1.2,1.8]: ELF  r  aci |acik| dO' %
          ('dosya', ' '.join('%.1f' % x for x in K[:-1])))
    for f in sys.argv[1:]:
        cn, p, e, r, ang, na, d = analiz(f)
        print('%-24s %2d | %s | %.3f %.2f %5.1f %.2f %.2f' %
              (f[-24:], cn, ' '.join('%.2f' % x for x in p), e, r, ang, na, d))
