# H3: P23'un kalan uc O sitesi (D1, D2, C') icin ONCV relax girdileri. Ayarlar 04_site_ABC/siteB2.in'den BIREBIR (yalniz
# prefix/outdir/nat/konumlar degisir). Baslangic: 05_ozellik/Bi25FeO40_CIF.pos (A/B/C ile ayni CIF yapisi, sabit hucre).
import re, os, numpy as np
B = os.environ.get('BASE', '/arf/scratch/nparan/Bi25FeO39'); A_X, B_X, C_REF = 0.10771, 0.61386, sorted((0.01055, 0.24769, 0.36709))
at = [(m[1], np.array([float(m[2]), float(m[3]), float(m[4])])) for m in
      re.finditer(r'^\s*(Bi|Fe|O)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)', open(f'{B}/05_ozellik/Bi25FeO40_CIF.pos').read(), re.M)]
say = {e: sum(s == e for s, _ in at) for e in ('Bi', 'Fe', 'O')}; assert say == {'Bi': 25, 'Fe': 1, 'O': 40}, say
d3 = lambda v: np.minimum(v % 1, 1 - v % 1); a0 = 19.58225862 * 0.529177
mes = lambda v, w: a0 * np.linalg.norm((v - w + 0.5) % 1 - 0.5)
O = [i for i, (s, _) in enumerate(at) if s == 'O']
e4 = [i for i in O if np.ptp(d3(at[i][1])) < 0.03]
cC = [i for i in O if i not in e4 and np.allclose(sorted(d3(at[i][1])), C_REF, atol=0.03)]
cP = [i for i in O if i not in e4 and i not in cC]
dia = [i for i in e4 if np.ptp(at[i][1] % 1) < 0.01]
xs = {i: at[i][1][0] % 1 for i in dia}; print('4e/C/Cp sayisi:', len(e4), len(cC), len(cP), '| diyagonal x:', sorted(round(float(x), 4) for x in xs.values()))
assert (len(e4), len(cC), len(cP)) == (16, 12, 12) and any(abs(x - A_X) < 1e-3 for x in xs.values()) and any(abs(x - B_X) < 1e-3 for x in xs.values())
fe = at[[s for s, _ in at].index('Fe')][1]; bt = min((p for s, p in at if s == 'Bi'), key=lambda p: mes(p, np.full(3, .5)))
kal = [i for i in dia if min(abs(xs[i] - A_X), abs(xs[i] - B_X)) > 1e-3]; assert len(kal) == 2, kal
D1 = min(kal, key=lambda i: mes(at[i][1], fe)); D2 = [i for i in kal if i != D1][0]
T = open(f'{B}/04_site_ABC/siteB2.in').read()
print('siteB2.in restart/starting satirlari:', [l.strip() for l in T.splitlines() if re.search(r'restart|starting(wfc|pot)|nstep|forc_conv', l)])
m = re.search(r"pseudo_dir\s*=\s*'([^']*)'", T)
if m and not m[1].startswith('/'): T = T.replace(m[0], f"pseudo_dir = '{os.path.normpath(os.path.join(B, '04_site_ABC', m[1]))}'")
T = re.sub(r"restart_mode\s*=\s*'[^']*'", "restart_mode = 'from_scratch'", T)
T = re.sub(r"startingpot\s*=\s*'[^']*'\s*,?\s*\n?|startingwfc\s*=\s*'[^']*'\s*,?\s*\n?", '', T)
if not re.search(r'nstep', T): T = re.sub(r"(calculation\s*=\s*'relax')", r"\1\n  nstep = 300", T)
for ad, i in (('siteD1', D1), ('siteD2', D2), ('siteCp', cP[0])):
    print(f'{ad}: cikarilan O #{i+1} frac {np.round(at[i][1], 5)} | Fe {mes(at[i][1], fe):.3f} A, Bi_tet {mes(at[i][1], bt):.3f} A')
    S = re.sub(r"prefix\s*=\s*'[^']*'", f"prefix = '{ad}'", T); S = re.sub(r"outdir\s*=\s*'[^']*'", f"outdir = './out_{ad}'", S)
    S = re.sub(r'nat\s*=\s*\d+', 'nat = 65', S).split('ATOMIC_POSITIONS')[0]
    S += 'ATOMIC_POSITIONS (crystal)\n' + ''.join(f'  {s} {p[0]:.8f} {p[1]:.8f} {p[2]:.8f}\n' for j, (s, p) in enumerate(at) if j != i)
    open(f'{ad}.in', 'w').write(S + 'K_POINTS (automatic)\n  2 2 2 0 0 0\n')
    open(f'{ad}_elf.in', 'w').write(f"&INPUTPP\n  prefix = '{ad}'\n  outdir = './out_{ad}'\n  filplot = '{ad}_elf.pp'\n  plot_num = 8\n/\n"
                                    f"&PLOT\n  iflag = 3\n  output_format = 6\n  fileout = '{ad}_elf.cube'\n/\n")
