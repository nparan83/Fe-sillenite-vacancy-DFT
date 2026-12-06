#!/usr/bin/env python3
# cube_geo.py : cube basligindaki atomlardan geometri (Bi_tet-O, Fe-O). Yalniz baslik okunur (hizli).
# Tur eslemesi atom sayisindan: 1 -> Fe, 25 -> Bi, 39/40 -> O.  Kullanim: python3 cube_geo.py *.cube
import sys
import numpy as np
B2A = 0.529177
for f in sys.argv[1:]:
    with open(f) as h:
        h.readline(); h.readline()
        n = abs(int(h.readline().split()[0]))
        N, V = [], []
        for _ in range(3):
            w = h.readline().split()
            N.append(int(w[0])); V.append([float(x) for x in w[1:4]])
        Z, R = [], []
        for _ in range(n):
            w = h.readline().split()
            Z.append(int(float(w[0]))); R.append([float(x) for x in w[2:5]])
    L = np.array(N)[:, None] * np.array(V)
    F = np.array(R) @ np.linalg.inv(L)
    Z = np.array(Z)
    say = {z: int((Z == z).sum()) for z in set(Z)}
    tur = {c: z for z, c in say.items()}
    if 1 not in tur or 25 not in tur or not ({39, 40} & set(tur)):
        print('### %s: tur sayilari beklenmedik %s -> DUR' % (f, say)); continue
    fe, bi = np.where(Z == tur[1])[0], np.where(Z == tur[25])[0]
    O = np.where(Z == tur.get(40, tur.get(39)))[0]

    def d(i, J):
        x = F[J] - F[i]
        x -= np.round(x)
        return np.sort(np.linalg.norm(x @ L, axis=1)) * B2A
    t = min(bi, key=lambda i: np.linalg.norm(F[i] % 1.0 - 0.5))
    print('%-30s nat=%d a=%.3f Bi_tet-O %s | Fe-O %s' % (f[-30:], n, np.linalg.norm(L[0]) * B2A,
          ' '.join('%.3f' % x for x in d(t, O)[:4]), ' '.join('%.3f' % x for x in d(fe[0], O)[:4])))
