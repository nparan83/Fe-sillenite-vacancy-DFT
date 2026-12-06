#!/usr/bin/env python3
# yon_omuz.py : maskeli ELF profilindeki omzun yeri ve Bi_tet-O yonleriyle acisi (fig4b_veri ile ayni maske).
# Kullanim: python3 99_analiz/yon_omuz.py A=x.cube:1.30:1.35 C=y.cube:1.20:1.25 B=z.cube:1.45:1.50
import sys
import numpy as np
from elf_nokta import oku

def yon(f, r0, r1):
    Z, R, D, N, h = oku(f)
    say = {z: int((Z == z).sum()) for z in set(Z)}
    tur = {c: z for z, c in say.items()}
    bi = np.where(Z == tur[25])[0]
    O = np.where(Z == tur.get(40, tur.get(39)))[0]
    a = N * h
    t = min(bi, key=lambda i: np.linalg.norm((R[i] / a) % 1.0 - 0.5))
    c, m = R[t] / h, np.ceil(2.0 / h).astype(int)
    ix = [np.arange(int(round(c[i])) - m[i], int(round(c[i])) + m[i] + 1) for i in range(3)]
    sub = D[np.ix_(*[ix[i] % N[i] for i in range(3)])]
    g = np.stack(np.meshgrid(*[ix[i] * h[i] - R[t][i] for i in range(3)], indexing='ij'), -1)
    r = np.linalg.norm(g, axis=-1)
    dO = R[O] - R[t]
    dO -= np.round(dO / a) * a
    dn = np.linalg.norm(dO, axis=1)
    ok = np.ones(r.shape, bool)
    for v in dO[dn <= 2.6]:
        ok &= (g @ (v / np.linalg.norm(v))) < np.cos(np.radians(45)) * r
    k = np.unravel_index(np.argmax(np.where(ok & (r >= r0) & (r < r1), sub, -1.0)), sub.shape)
    acik = -sum(v / np.linalg.norm(v) for v in dO[dn <= 2.6])
    return sub[k], g[k], dO, dn, acik

def aci(u, v):
    return np.degrees(np.arccos(np.clip(u @ v / np.linalg.norm(u) / np.linalg.norm(v), -1, 1)))

if __name__ == "__main__":
    for p in sys.argv[1:]:
        n, s = p.split('=', 1)
        f, r0, r1 = s.split(':')
        e, q, dO, dn, acik = yon(f, float(r0), float(r1))
        print('%-2s ELF %.3f r %.3f | acik yonle aci %.1f (|acik| %.2f)'
              % (n, e, np.linalg.norm(q), aci(q, acik), np.linalg.norm(acik)))
        for j in np.argsort(dn)[:6]:
            print('     O d=%.3f  aci=%6.1f' % (dn[j], aci(q, dO[j])))
