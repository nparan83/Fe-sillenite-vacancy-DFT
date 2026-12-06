# BVS kesim yaricapi yakinsamasi (hakem R3-M3). Brese & O'Keeffe 1991: R0 Bi(III) 2.09, Bi(V) 2.06, Fe(III) 1.759 A, b 0.37.
# Son koordinatlar relax ciktisindan; hucre sabit kubik celldm 19.58225862 bohr. Olcek 0.9828 = 10.184/10.3625.
# Kesim, olceklenmemis (PBE) mesafeye uygulanir; olcekli sutun ayni komsu kumesini kullanir.
import re, sys, numpy as np
a0, b, SC = 19.58225862 * 0.529177, 0.37, 0.9828
R0 = {'Bi(III)': 2.09, 'Bi(V)': 2.06, 'Fe(III)': 1.759}; KES = (2.5, 2.8, 3.0, 3.2, 3.5, 4.0, 5.0)
for f in sys.argv[1:]:
    o = open(f).read(); blk = o.split('Begin final coordinates')[-1] if 'Begin final coordinates' in o else None
    if blk is None: blk = o.split('ATOMIC_POSITIONS')[-1]; print(f'### {f}: final blok YOK, son ATOMIC_POSITIONS kullanildi')
    at = [(m[1], np.array([float(m[2]), float(m[3]), float(m[4])])) for m in
          re.finditer(r'^\s*(Bi|Fe|O)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)', blk.split('End final coordinates')[0], re.M)]
    Op = np.array([p for s, p in at if s == 'O'])
    dist = lambda p: np.sort(a0 * np.linalg.norm((Op - p + 0.5) % 1 - 0.5, axis=1))
    bt = min((p for s, p in at if s == 'Bi'), key=lambda p: np.linalg.norm((p - 0.5 + 0.5) % 1 - 0.5))
    fe = [p for s, p in at if s == 'Fe'][0]
    print(f'== {f}: {len(at)} atom ({len(Op)} O)')
    for ad, p, kl in (('Bi_tet', bt, ('Bi(III)', 'Bi(V)')), ('Fe', fe, ('Fe(III)',))):
        d = dist(p); print(f'  {ad}-O <= 4.5 A:', ' '.join(f'{x:.3f}' for x in d[d <= 4.5]))
        for k in kl:
            for s, ad2 in ((1.0, 'PBE'), (SC, 'x0.9828')):
                print(f'  {ad} {k:8s} {ad2:8s} ' + ' '.join(f'{c}:{np.exp((R0[k] - s * d[d <= c]) / b).sum():.3f}' for c in KES))
