# H3 ozeti: D1, D2, C' relaks enerjileri (B'ye gore), en buyuk kaymalar ve bos O sitesi (CIF O sitelerinden <0.8 A icinde O yok).
# Referans (durum 2d, siteB2/siteA/siteC3b, Ry): B -4880.32014219, A -4880.27342720, C -4880.25973691.
import re, os, numpy as np
B = os.environ.get('BASE', '/arf/scratch/nparan/Bi25FeO39'); RY = 13.605693; EB = -4880.32014219; a0 = 19.58225862 * 0.529177
oku = lambda t: [(m[1], np.array([float(m[2]), float(m[3]), float(m[4])])) for m in
                 re.finditer(r'^\s*(Bi|Fe|O)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)', t, re.M)]
fark = lambda v, w: a0 * np.linalg.norm((v - w + 0.5) % 1 - 0.5, axis=-1)
cif = [p for s, p in oku(open(f'{B}/05_ozellik/Bi25FeO40_CIF.pos').read()) if s == 'O']
print('A (ref) +0.636 eV, C (ref) +0.822 eV')
for ad in ('siteD1', 'siteD2', 'siteCp'):
    if not os.path.exists(f'{ad}.out'): print(ad, 'cikti yok'); continue
    o = open(f'{ad}.out').read(); E = re.findall(r'^!\s+total energy\s+=\s+(-?[\d.]+)', o, re.M)
    ok = 'End final coordinates' in o and 'JOB DONE' in o
    son = oku(o.split('Begin final coordinates')[-1].split('End final coordinates')[0] if ok else o.split('ATOMIC_POSITIONS')[-1])
    ilk = oku(open(f'{ad}.in').read().split('ATOMIC_POSITIONS')[1])
    d = np.array([fark(p, q[1]) for (s, p), q in zip(ilk, son)]); k = np.argsort(d)[::-1][:3]
    Os = np.array([p for s, p in son if s == 'O']); bos = [i + 1 for i, c in enumerate(cif) if fark(Os, c).min() > 0.8]
    M = re.findall(r'total magnetization\s+=\s+(-?[\d.]+)', o)
    print(f"{ad}: {'YAKINSADI' if ok else 'BITMEDI'} | scf adimi {len(E)} | E = {E[-1] if E else '?'} Ry | "
          f"E - E_B = {(float(E[-1]) - EB) * RY:+.3f} eV | M = {M[-1] if M else '?'}")
    print('   en buyuk kaymalar:', ', '.join(f'{ilk[i][0]}#{i+1} {d[i]:.3f} A' for i in k), '| bos CIF O siteleri:', bos)
