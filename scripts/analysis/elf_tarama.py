#!/usr/bin/env python3
# elf_tarama.py : TR2 - ELF yalin cift olcutlerinin maske yaricapi / koni / kutu secimine duyarliligi, TUM Bi siteleri.
# Kullanim: python3 99_analiz/elf_tarama.py cikti_onek ad=x.cube [ad2=y.cube]
import sys
import warnings
import numpy as np
warnings.simplefilter('ignore')
from elf_nokta import oku
RM, KON, DR = (2.3, 2.5, 2.6, 2.8, 3.0, 3.4), (30, 60), (0.2, 0.1, 0.05)

def site(R, D, N, h, t, O):
    a = N * h
    c, m = R[t] / h, np.ceil(2.8 / h).astype(int)
    ix = [np.arange(int(round(c[i])) - m[i], int(round(c[i])) + m[i] + 1) for i in range(3)]
    sub = D[np.ix_(*[ix[i] % N[i] for i in range(3)])]
    g = np.stack(np.meshgrid(*[ix[i] * h[i] - R[t][i] for i in range(3)], indexing='ij'), -1)
    dO = R[O] - R[t]
    dO -= np.round(dO / a) * a
    dn = np.linalg.norm(dO, axis=1)
    s = np.argsort(dn)
    return sub, g, np.linalg.norm(g, axis=-1), dO[s], dn[s]

def maske(g, r, dO, dn, rm, kon):
    ok = np.ones(r.shape, bool)
    for v in dO[dn <= rm]:
        ok &= (g @ (v / np.linalg.norm(v))) < np.cos(np.radians(kon)) * r
    return ok

def kabuk(sub, g, r, dO, ok):
    w, b = ok & (r >= 1.5) & (r <= 2.5), (r >= 1.5) & (r <= 2.5)
    if not w.any():
        return np.nan, np.nan, np.nan, 0.0
    k = np.unravel_index(np.argmax(np.where(w, sub, -1.0)), sub.shape)
    return sub[k], r[k], np.min(np.linalg.norm(dO - g[k], axis=1)), w.sum() / b.sum()

def profil(sub, r, ok, dr):
    lo = np.arange(0.8, 2.6 - 1e-9, dr)
    y = [q.max() if q.size else np.nan for q in (sub[ok & (r >= x) & (r < x + dr)] for x in lo)]
    return lo + dr / 2, np.array(y)

def belirgin(x, y):
    ic = [i for i in range(1, len(x) - 1) if 1.05 <= x[i] <= 1.65 and y[i] > y[i - 1] and y[i] >= y[i + 1]]
    if not ic:
        return np.nan, np.nan, (0.0 if np.isfinite(y[(x >= 1.05) & (x <= 1.65)]).any() else np.nan)
    k = max(ic, key=lambda i: y[i])
    m = (x >= 0.9) & (x <= x[k])
    return y[k], x[k], y[k] - np.nanmin(y[m])

def aile(L, tol=0.03):
    ref, lab = [], []
    for d in L:
        j = next((j for j, q in enumerate(ref) if np.abs(d - q).max() < tol), None)
        if j is None:
            ref.append(d); j = len(ref) - 1
        lab.append(j)
    return lab

if __name__ == "__main__":
    on, P, S = sys.argv[1], {}, []
    C = ['d%d' % i for i in range(1, 7)] + ['K%.1f_%s' % (m, q) for m in RM for q in 'ErOf'] + \
        ['Kc%d_%s' % (k, q) for k in KON for q in 'ErOf'] + \
        ['P%.1f_%.2f_%s' % (m, d, q) for m, d in [(2.6, 0.2), (2.6, 0.1), (2.6, 0.05), (2.8, 0.05), (3.4, 0.05)] for q in 'Erp']
    for p in sys.argv[2:]:
        ad, f = p.split('=', 1)
        Z, R, D, N, h = oku(f)
        tur = {int((Z == z).sum()): z for z in set(Z)}
        bi, O = np.where(Z == tur[25])[0], np.where(Z == tur.get(40, tur.get(39)))[0]
        t0 = min(bi, key=lambda i: np.linalg.norm((R[i] / (N * h)) % 1.0 - 0.5))
        V, dl = [], []
        for t in bi:
            sub, g, r, dO, dn = site(R, D, N, h, t, O)
            v = list(dn[:6])
            for rm in RM:
                v += kabuk(sub, g, r, dO, maske(g, r, dO, dn, rm, 45))
            for k in KON:
                v += kabuk(sub, g, r, dO, maske(g, r, dO, dn, 2.6, k))
            for rm in (2.6, 2.8, 3.4):
                ok = maske(g, r, dO, dn, rm, 45)
                for dr in (DR if rm == 2.6 else (0.05,)):
                    x, y = profil(sub, r, ok, dr)
                    v += belirgin(x, y)
                    if dr == 0.05:
                        P['%s_%d_%.1f' % (ad, t, rm)], P['r'] = y, x
            V.append(v); dl.append(dn[:5])
        for t, fa, v in zip(bi, aile(dl), V):
            S.append((ad, t, 'tet' if t == t0 else 'k%d' % fa, np.array(v, float)))
    with open(on + '_tablo.dat', 'w') as T:
        T.write('# yapi atom grup ' + ' '.join(C) + '\n')
        for ad, t, gr, v in S:
            T.write('%s %d %s ' % (ad, t, gr) + ' '.join('%.4f' % x for x in v) + '\n')
    np.savez_compressed(on + '_profil.npz', **P)
    sec = ['d1', 'd5', 'K2.3_E', 'K2.5_E', 'K2.6_E', 'K2.8_E', 'K3.4_E', 'K2.5_O', 'K2.6_f', 'K3.4_f', 'Kc30_E', 'Kc60_E',
           'P2.6_0.20_p', 'P2.6_0.05_E', 'P2.6_0.05_r', 'P2.6_0.05_p', 'P2.8_0.05_p', 'P3.4_0.05_p']
    print('yapi grup  n ' + ' '.join('%-11s' % c for c in sec))
    for key in sorted({(s[0], s[2]) for s in S}):
        M = np.array([s[3] for s in S if (s[0], s[2]) == key])
        print('%-4s %-4s %2d ' % (key + (len(M),)) + ' '.join(
            '%-11s' % ('%.3f±%.3f' % (np.nanmean(M[:, C.index(c)]), np.nanstd(M[:, C.index(c)]))) for c in sec))
