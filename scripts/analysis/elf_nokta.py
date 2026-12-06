#!/usr/bin/env python3
# elf_nokta.py : Bi_tet cevresinde ELF maksimumunun YERI (K6 olcum testi).
# Kabuk 1.5-2.5 A, O yonleri etrafinda 45 derece koni maskeli. Iki maske: O<=2.5 A ve O<=3.4 A.
# Her biri icin: ELFmax, Bi'ye uzaklik, en yakin O'ya uzaklik (ve o O'nun Bi'ye uzakligi).
# Kullanim: python3 elf_nokta.py a_elf.cube b_elf.cube   (yalniz ortogonal hucre)
import sys
import numpy as np
B2A = 0.529177

def oku(f):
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
        D = np.array(h.read().split(), dtype=float)
    V = np.array(V)
    if np.abs(V - np.diag(np.diag(V))).max() > 1e-6:
        sys.exit('### %s: hucre ortogonal degil -> DUR' % f)
    N = np.array(N)
    if D.size != N.prod():
        sys.exit('### %s: veri %d != %d -> DUR' % (f, D.size, N.prod()))
    return np.array(Z), np.array(R) * B2A, D.reshape(N), N, np.diag(V) * B2A

def tara(R, D, N, h, t, O, rcut):
    a = N * h
    c = R[t] / h
    m = (np.ceil(2.6 / h)).astype(int)
    ix = [np.arange(int(round(c[i])) - m[i], int(round(c[i])) + m[i] + 1) for i in range(3)]
    sub = D[np.ix_(*[ix[i] % N[i] for i in range(3)])]
    g = np.stack(np.meshgrid(*[ix[i] * h[i] - R[t][i] for i in range(3)], indexing='ij'), -1)
    r = np.linalg.norm(g, axis=-1)
    ok = (r >= 1.5) & (r <= 2.5)
    dO = R[O] - R[t]
    dO -= np.round(dO / a) * a
    for v in dO[np.linalg.norm(dO, axis=1) <= rcut]:
        u = v / np.linalg.norm(v)
        ok &= (g @ u) < np.cos(np.radians(45)) * r
    if not ok.any():
        return None
    k = np.unravel_index(np.argmax(np.where(ok, sub, -1)), sub.shape)
    p = g[k]
    d = dO - p
    j = np.argmin(np.linalg.norm(d, axis=1))
    return sub[k], r[k], np.linalg.norm(d[j]), np.linalg.norm(dO[j])

if __name__ == "__main__":
    for f in sys.argv[1:]:
        Z, R, D, N, h = oku(f)
        say = {z: int((Z == z).sum()) for z in set(Z)}
        tur = {cnt: z for z, cnt in say.items()}
        bi = np.where(Z == tur[25])[0]
        O = np.where(Z == tur.get(40, tur.get(39)))[0]
        a = N * h
        t = min(bi, key=lambda i: np.linalg.norm((R[i] / a) % 1.0 - 0.5))
        for rc in (2.5, 3.4):
            x = tara(R, D, N, h, t, O, rc)
            if x is None:
                print('%-26s maske O<=%.1f: nokta yok' % (f[-26:], rc)); continue
            print('%-26s maske O<=%.1f: ELFmax=%.4f r_Bi=%.2f d_enyakinO=%.2f (O-Bi=%.2f)'
                  % (f[-26:], rc, x[0], x[1], x[2], x[3]))
