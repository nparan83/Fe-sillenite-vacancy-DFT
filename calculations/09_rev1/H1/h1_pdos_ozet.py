# H1 kenar PDOS ozeti (SI sekli): uB{U} (U=0,2,4,6) projwfc pdos_atm -> grup toplamlari, E - VBM. H1 dizininde: python3 h1_pdos_ozet.py
import re, glob, numpy as np, xml.etree.ElementTree as ET
HA = 27.211386; G = ('Fe3d', 'O2p', 'Bikaf6s', 'Bikaf6p', 'Bitet6s', 'Bitet6p')
for u in (0, 2, 4, 6):
    pre = f'uB{u}'; T = open(f'{pre}.in').read().split('ATOMIC_POSITIONS')[1]
    at = [(m[1], np.array([float(m[2]), float(m[3]), float(m[4])])) for m in
          re.finditer(r'^\s*(Bi|Fe|O)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)', T, re.M)]
    bt = 1 + min((i for i, (s, p) in enumerate(at) if s == 'Bi'), key=lambda i: np.linalg.norm((at[i][1] - 0.5 + 0.5) % 1 - 0.5))
    r = ET.parse(f'out_{pre}/{pre}.save/data-file-schema.xml').getroot()
    ne = float(r.find('.//band_structure/nelec').text); M = float(r.find('.//magnetization/total').text)
    nu, nd = round((ne + M) / 2), round((ne - M) / 2)
    ev = np.array([[float(x) for x in k.find('eigenvalues').text.split()] for k in r.iter('ks_energies')]) * HA
    nb = ev.shape[1] // 2; up, dw = ev[:, :nb], ev[:, nb:]
    vbm = max(up[:, nu - 1].max(), dw[:, nd - 1].max()); cbm = min(up[:, nu].min(), dw[:, nd].min())
    F = sorted(glob.glob(f'**/{pre}.pdos_atm#*', recursive=True)); assert F, f'{pre}: pdos dosyasi yok'
    E = np.loadtxt(F[0])[:, 0]; S = {g: np.zeros((len(E), 2)) for g in G}
    for f in F:
        m = re.search(r'atm#(\d+)\((\w+)\)_wfc#\d+\((\w)\)', f); ia, el, l = int(m[1]), m[2], m[3]
        if el == 'Bi': g = ('Bitet' if ia == bt else 'Bikaf') + {'s': '6s', 'p': '6p'}.get(l, '5d')
        else: g = {('Fe', 'd'): 'Fe3d', ('O', 'p'): 'O2p'}.get((el, l))
        if g in S: S[g] += np.loadtxt(f)[:, 1:3]
    k = (E - vbm > -4) & (E - vbm < 5)
    np.savetxt(f'h1_pdos_U{u}.csv', np.column_stack([E[k] - vbm] + [S[g][k] for g in G]), fmt='%.4f', delimiter=',',
               header='E-VBM,' + ','.join(f'{g}_{s}' for g in G for s in ('up', 'dw'))
               + f' | VBM {vbm:.4f} CBM {cbm:.4f} eV gap {cbm - vbm:.3f} Bi_tet {bt} N {nu}/{nd}')
    print(f'U={u}: N {nu}/{nd}, gap {cbm - vbm:.3f} eV, Bi_tet atom {bt}, {len(F)} pdos dosyasi, {k.sum()} nokta')
