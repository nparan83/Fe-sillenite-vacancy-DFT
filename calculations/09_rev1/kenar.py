# Gap (elektron sayimi, XML) + bant kenari karakteri (projwfc pdos_atm). Kullanim: python3 kenar.py uB0 uB2 ...
# out_<p>/<p>.save/data-file-schema.xml ve (varsa) pdos_<p>/*.pdos_atm* okunur. Bi_tet = atom 26 (bitet.py, T14).
import sys, glob, re, numpy as np, xml.etree.ElementTree as ET
H, TET = 27.211386, 26
trap = getattr(np, "trapezoid", None) or np.trapz
for p in sys.argv[1:]:
    r = ET.parse(f'out_{p}/{p}.save/data-file-schema.xml').getroot(); b = r.find('output/band_structure')
    nb, ne = int(b.find('nbnd_up').text), float(b.find('nelec').text)
    ef, M = float(b.find('fermi_energy').text) * H, float(r.find('output/magnetization/total').text)
    E = np.array([[float(v) for v in k.find('eigenvalues').text.split()] for k in b.findall('ks_energies')]) * H
    N = {'up': int(round((ne + M) / 2)), 'dw': int(round((ne - M) / 2))}
    ed = {s: (E[:, sl][:, N[s] - 1].max(), E[:, sl][:, N[s]].min()) for s, sl in (('up', slice(0, nb)), ('dw', slice(nb, 2 * nb)))}
    print(f'{p}: nk={len(E)} M={M:.3f} N_up/N_dw={N["up"]}/{N["dw"]} E_F={ef:.4f} eV')
    for s in ed: print(f'  {s}: VBM-E_F={ed[s][0]-ef:+.3f}  CBM-E_F={ed[s][1]-ef:+.3f}  gap={ed[s][1]-ed[s][0]:.3f} eV')
    print(f'  temel gap = {min(v[1] for v in ed.values()) - max(v[0] for v in ed.values()):.3f} eV')
    G, Ea = {}, None
    for f in glob.glob(f'pdos_{p}/*.pdos_atm*'):
        m = re.search(r'atm#(\d+)\((\w+)\)_wfc#\d+\((\w)\)', f); n, sp, l = int(m[1]), m[2], m[3]
        k = {('Fe', 'd'): 'Fe3d', ('O', 'p'): 'O2p'}.get((sp, l))
        if sp == 'Bi' and l in 'sp': k = ('Bitet6' if n == TET else 'Bikaf6') + l
        if k is None: continue
        a = np.loadtxt(f); Ea = a[:, 0]; g = G.setdefault(k, [0.0, 0.0]); g[0] = g[0] + a[:, 1]; g[1] = g[1] + a[:, 2]
    if Ea is None: continue
    ks = sorted(G); print('  kenar karakteri (0.5 eV pencere, toplam durum sayisi):', ' '.join(ks))
    for s, i in (('up', 0), ('dw', 1)):
        v, c = ed[s]
        for ad, lo, hi in (('VB', v - 0.5, v), ('CB', c, c + 0.5)):
            w = (Ea >= lo) & (Ea <= hi)
            print(f'   {s} {ad} [{lo-ef:+.2f},{hi-ef:+.2f}]: ' + ' '.join(f'{k}={trap(G[k][i][w], Ea[w]):.3f}' for k in ks))
