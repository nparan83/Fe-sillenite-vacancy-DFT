# Sekil 1a (VESTA) icin CIF: relakse Bi25FeO40 (safrel.out son koordinatlari), oksijen yorungeleri etiketli. Kullanim: python3 mkcif.py
import re, os, glob, numpy as np
B = os.environ.get('BASE', '/arf/scratch/nparan/Bi25FeO39'); a0 = 19.58225862 * 0.529177
def oku(f, son):
    t = open(f).read()
    if son: t = t.split('Begin final coordinates')[-1].split('End final coordinates')[0]
    return [(m[1], np.array([float(m[2]), float(m[3]), float(m[4])])) for m in
            re.finditer(r'^\s*(Bi|Fe|O)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)', t, re.M)]
F = sorted(glob.glob(f'{B}/**/safrel.out', recursive=True)); print('relaks ciktisi:', F[0])
rel, ref = oku(F[0], True), oku(f'{B}/05_ozellik/Bi25FeO40_CIF.pos', False)
assert len(rel) == len(ref) == 66 and [s for s, _ in rel] == [s for s, _ in ref], 'atom sirasi/sayisi farkli'
d = lambda p, q: a0 * np.linalg.norm((p - q + 0.5) % 1 - 0.5)
bt = min((i for i, (s, _) in enumerate(rel) if s == 'Bi'), key=lambda i: d(rel[i][1], np.array([.5, .5, .5])))
ORB = [('A', 1, 4), ('C', 5, 16), ('Cp', 17, 28), ('D1', 29, 32), ('D2', 33, 36), ('B', 37, 40)]
L, nO, nB, kay = [], 0, 0, {}
for i, (s, p) in enumerate(rel):
    if s == 'Fe': lab = 'Fe1'
    elif i == bt: lab = 'Bitet'
    elif s == 'Bi': nB += 1; lab = f'Bi{nB}'
    else:
        nO += 1; o = next(n for n, lo, hi in ORB if lo <= nO <= hi); lab = f'O{o}_{nO}'
        kay.setdefault(o, []).append(d(p, ref[i][1]))
    L.append(f'{lab:8s} {s:3s} {p[0] % 1:.6f} {p[1] % 1:.6f} {p[2] % 1:.6f} 1.0')
H = ['data_Bi25FeO40_relaxed_PBE', f'_cell_length_a {a0:.5f}', f'_cell_length_b {a0:.5f}', f'_cell_length_c {a0:.5f}',
     '_cell_angle_alpha 90', '_cell_angle_beta 90', '_cell_angle_gamma 90', "_symmetry_space_group_name_H-M 'P 1'",
     '_symmetry_Int_Tables_number 1', 'loop_', '_symmetry_equiv_pos_as_xyz', "'x, y, z'", 'loop_', '_atom_site_label',
     '_atom_site_type_symbol', '_atom_site_fract_x', '_atom_site_fract_y', '_atom_site_fract_z', '_atom_site_occupancy']
open(os.path.expanduser('~/Bi25FeO40_relaxed_sites.cif'), 'w').write('\n'.join(H + L) + '\n')
po = lambda i: [round(float(x), 3) for x in sorted(d(rel[i][1], q) for s, q in rel if s == 'O')[:4]]
print(f'Bi_tet = atom {bt + 1}; Bi_tet-O {po(bt)}; Fe-O {po(0)}')
print('relaks - CIF kaymasi (A), yorunge basina en buyuk:', {k: round(float(max(v)), 3) for k, v in kay.items()})
print('yazildi: ~/Bi25FeO40_relaxed_sites.cif')
