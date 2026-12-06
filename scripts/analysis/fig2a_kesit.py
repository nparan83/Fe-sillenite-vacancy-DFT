#!/usr/bin/env python3
# fig2a_kesit.py : Sekil 2a - Bi_tet'ten gecen ELF kesiti. Duzlem: Bi_tet + [111] ekseni (u) + u'ya >30 derece
# acili en yakin bagli O (v). Pencere s in [-3,3], t in [-3,3.5] A, adim 0.05 A, trilineer interpolasyon.
# Duzleme 0.6 A'dan yakin atomlar ve B-sitesi (0.61386)^3 bossa "bosluk" isareti kaydedilir.
# Kullanim: python3 99_analiz/fig2a_kesit.py ad=x.cube ...   -> fig2a_<ad>.npz (calisilan dizine)
import sys
import numpy as np
from elf_nokta import oku
A0 = 10.362485

def tri(D, q):                     # q: (...,3) kesirli grid indeksi, periyodik
    N = np.array(D.shape); i0 = np.floor(q).astype(int); f = q - i0; v = 0.0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                w = (f[..., 0] if dx else 1 - f[..., 0]) * (f[..., 1] if dy else 1 - f[..., 1]) * \
                    (f[..., 2] if dz else 1 - f[..., 2])
                v = v + w * D[(i0[..., 0] + dx) % N[0], (i0[..., 1] + dy) % N[1], (i0[..., 2] + dz) % N[2]]
    return v

def kesit(f):
    Z, R, D, N, h = oku(f)
    tur = {int((Z == z).sum()): z for z in set(Z)}
    bi, fe = np.where(Z == tur[25])[0], np.where(Z == tur[1])[0]
    O = np.where(Z == tur.get(40, tur.get(39)))[0]
    a = N * h
    t = min(bi, key=lambda i: np.linalg.norm((R[i] / a) % 1.0 - 0.5))
    d = R - R[t]; d -= np.round(d / a) * a
    u = np.ones(3) / np.sqrt(3)
    cand = [i for i in O if np.linalg.norm(d[i]) < 2.6 and abs(d[i] @ u) / np.linalg.norm(d[i]) < np.cos(np.radians(30))]
    j = min(cand, key=lambda i: np.linalg.norm(d[i]))
    v = d[j] - (d[j] @ u) * u; v /= np.linalg.norm(v)
    s, tt = np.arange(-3, 3.001, 0.05), np.arange(-3, 3.501, 0.05)
    S, T = np.meshgrid(s, tt, indexing='xy')
    P = R[t] + S[..., None] * v + T[..., None] * u
    E = tri(D, P / h)
    at = []
    for k in range(len(Z)):
        n = (d[k] @ np.cross(u, v))
        if abs(n) < 0.6 and -3.2 < d[k] @ v < 3.2 and -3.2 < d[k] @ u < 3.7:
            at.append((d[k] @ v, d[k] @ u, 0 if k in bi else (1 if k in fe else 2), n))
    vb = (np.full(3, 0.61386) - 0.5) * A0                     # B-sitesi O, Bi_tet ideal konumuna gore
    vb = vb + (0.5 * A0 - R[t]) - np.round((0.5 * A0 - R[t]) / a) * a
    bos = min(np.linalg.norm(d[O] - vb, axis=1)) > 0.8
    return s, tt, E, np.array(at), np.array([vb @ v, vb @ u, float(bos)]), np.linalg.norm(d[j])

if __name__ == "__main__":
    for p in sys.argv[1:]:
        n, f = p.split('=', 1)
        s, tt, E, at, vb, dj = kesit(f)
        np.savez_compressed('fig2a_%s.npz' % n, s=s, t=tt, elf=E, atoms=at, vac=vb)
        print('%-4s kesit %dx%d  ELFmax=%.3f  v-O=%.3f A  atom=%d  B-sitesi bos=%d' % (n, E.shape[0], E.shape[1],
              E.max(), dj, len(at), int(vb[2])))
