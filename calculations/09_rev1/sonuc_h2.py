# H2 ozeti: vc-relax sonu orgu sabiti, basinc, moment, Fe yerel momenti. Kullanim: python3 sonuc_h2.py (H2 dizininde)
import re, os
print('U  a(A)     V(A^3)    P(kbar)  E_son(Ry)          M_top  m_Fe(kure)  bfgs  Lowdin m_Fe')
for u in (0, 2, 4, 6):
    f = f'vcB{u}.out'
    if not os.path.exists(f): print(u, 'cikti yok'); continue
    o = open(f).read(); ok = 'End final coordinates' in o and 'JOB DONE' in o
    V = re.findall(r'new unit-cell volume =\s*[\d.]+ a\.u\.\^3 \(\s*([\d.]+) Ang\^3', o)
    P = re.findall(r'P=\s*(-?[\d.]+)', o); E = re.findall(r'^!\s+total energy\s+=\s+(-?[\d.]+)', o, re.M)
    M = re.findall(r'total magnetization\s+=\s+(-?[\d.]+)', o)
    mfe = re.findall(r'atom\s+1 \(R=[\d.]+\)\s+charge=\s*[-\d.]+\s+magn=\s*(-?[\d.]+)', o)
    lw = ''
    if os.path.exists(f'vcB{u}_proj.out'):
        q = re.findall(r'Atom #\s*1: total charge =\s*[\d.]+.*?polarization =\s*(-?[\d.]+)', open(f'vcB{u}_proj.out').read(), re.S)
        lw = q[-1] if q else '?'
    a = float(V[-1]) ** (1 / 3) if V else float('nan')
    print(f"{u}  {a:.4f}  {float(V[-1]) if V else 0:9.2f}  {P[-1] if P else '?':>7}  {E[-1] if E else '?':>17}  "
          f"{M[-1] if M else '?':>5}  {mfe[-1] if mfe else '?':>9}  {'OK' if ok else 'BITMEDI'}  {lw}")
print('Deney: a = 10.184(9) A (Radaev 1991, notron); ONCV U=0 safvc1: a = 10.3722 A')
