# P23 Bi25FeO40 (CIF yapisi, Tablo 1 ile ayni): 40 O'nun yorungelere ayrimi ve katyon cevreleri. Kullanim: python3 site_tablo.py [POS]
import re, sys, numpy as np
f = sys.argv[1] if len(sys.argv) > 1 else '/arf/scratch/nparan/Bi25FeO39/05_ozellik/Bi25FeO40_CIF.pos'
a0 = 19.58225862 * 0.529177
at = [(m[1], np.array([float(m[2]), float(m[3]), float(m[4])])) for m in
      re.finditer(r'^\s*(Bi|Fe|O)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)', open(f).read(), re.M)]
d = lambda p, q: a0 * np.linalg.norm((p - q + 0.5) % 1 - 0.5)
bt = min((i for i, (s, p) in enumerate(at) if s == 'Bi'), key=lambda i: d(at[i][1], np.array([.5, .5, .5])))
fe = [i for i, (s, _) in enumerate(at) if s == 'Fe'][0]
print(f'{len(at)} atom; Fe = atom {fe + 1}, Bi_tet = atom {bt + 1}')
gr, io = {}, 0
for i, (s, p) in enumerate(at):
    if s != 'O': continue
    io += 1
    kom = sorted((d(p, q), t + ('tet' if j == bt else '')) for j, (t, q) in enumerate(at) if t != 'O' and d(p, q) < 3.6)
    gr.setdefault(tuple(f'{t} {x:.3f}' for x, t in kom), []).append((io, i + 1, p))
for iz, L in sorted(gr.items(), key=lambda g: (len(g[1]), g[0])):
    io, ia, p = L[0]
    print(f'n={len(L):2d} | O#{io:2d} atom {ia:2d} ({p[0]:.5f}, {p[1]:.5f}, {p[2]:.5f}) | d(Fe) {d(p, at[fe][1]):.3f}'
          f' d(Bi_tet) {d(p, at[bt][1]):.3f} | ' + ', '.join(iz))
    print('       O#:', ' '.join(str(x[0]) for x in L))
