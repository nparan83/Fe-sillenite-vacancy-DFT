#!/usr/bin/env python3
# yon_kafes.py : TR2 - kafes Bi profil maksimumunun YERI: acik yonle aci, en yakin O (RM 2.6 ve 3.4, 45 derece).
# elf_tarama.py fonksiyonlarini kullanir. Kullanim: python3 99_analiz/yon_kafes.py x.cube r0 r1
import sys
import numpy as np
from elf_nokta import oku
from elf_tarama import site, maske, aile
f, r0, r1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
Z, R, D, N, h = oku(f)
tur = {int((Z == z).sum()): z for z in set(Z)}
bi, O = np.where(Z == tur[25])[0], np.where(Z == tur.get(40, tur.get(39)))[0]
t0 = min(bi, key=lambda i: np.linalg.norm((R[i] / (N * h)) % 1.0 - 0.5))
S, dl = [], []
for t in bi:
    if t == t0:
        continue
    sub, g, r, dO, dn = site(R, D, N, h, t, O)
    ac = -sum(v / np.linalg.norm(v) for v in dO[dn <= 2.6])
    v = []
    for rm in (2.6, 3.4):
        w = maske(g, r, dO, dn, rm, 45) & (r >= r0) & (r < r1)
        if not w.any():
            v += [np.nan] * 3; continue
        k = np.unravel_index(np.argmax(np.where(w, sub, -1.0)), sub.shape)
        q = g[k]
        v += [sub[k], np.degrees(np.arccos(q @ ac / np.linalg.norm(q) / np.linalg.norm(ac))),
              np.min(np.linalg.norm(dO - q, axis=1))]
    S.append(v + [np.linalg.norm(ac)]); dl.append(dn[:5])
S, fam = np.array(S), np.array(aile(dl))
print('aile  n | RM2.6: ELF, aci(acik), d(O) | RM3.4: ELF, aci, d(O) | |acik|')
for a in sorted(set(fam)):
    M = S[fam == a]
    print('k%d %3d | ' % (a, len(M)) + ' '.join('%.3f±%.3f' % (np.nanmean(M[:, j]), np.nanstd(M[:, j])) for j in range(7)))
