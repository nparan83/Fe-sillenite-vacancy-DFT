import re, os, glob, xml.etree.ElementTree as ET
Ha = 27.211386
def oku(t):
    o = f"{t}.out"
    if not os.path.exists(o): return None
    s = open(o, errors='ignore').read()
    if 'JOB DONE' not in s: return dict(tag=t, hata='TAMAMLANMADI/COKTU')
    e = re.findall(r'!\s+total energy\s+=\s+(-?[\d.]+)', s)
    if not e: return dict(tag=t, hata='ENERJI YOK')
    nat = int(re.search(r'number of atoms/cell\s+=\s+(\d+)', s).group(1))
    nk  = int(re.search(r'number of k points=\s+(\d+)', s).group(1))
    ts  = re.findall(r'smearing contrib.*?=\s+(-?[\d.E+-]+)', s)
    m   = re.findall(r'total magnetization\s+=\s+(-?[\d.]+)', s)
    gap, npart = float('nan'), None
    x = glob.glob(f"out_{t}/{t}.save/data-file-schema.xml")
    if x:
        r = ET.parse(x[0]).getroot(); eig, occ = [], []
        for ks in r.iter('ks_energies'):
            eig += [float(v)*Ha for v in ks.find('eigenvalues').text.split()]
            occ += [float(v)    for v in ks.find('occupations').text.split()]
        oc = [a for a,f in zip(eig,occ) if f > 0.5]; un = [a for a,f in zip(eig,occ) if f <= 0.5]
        npart = sum(1 for f in occ if 1e-6 < f < 1-1e-6)
        if oc and un: gap = min(un) - max(oc)
    return dict(tag=t, etot=float(e[-1]), nat=nat, nk=nk, epa=float(e[-1])/nat,
                ts=float(ts[-1]) if ts else 0.0, m=float(m[-1]) if m else float('nan'),
                gap=gap, npart=npart, hata=None)

def tablo(tags, baslik, ref_tag):
    print(f"\n===== {baslik} =====")
    R = [oku(t) for t in tags]; R = [r for r in R if r]
    ref = next((r for r in R if r['tag']==ref_tag and not r['hata']), None)
    print(f"{'run':>7} {'nk':>4} {'E_tot(Ry)':>16} {'dE/at(mRy)':>11} {'gap(eV)':>8} {'M':>6} {'-TS':>10} {'kismi':>6}")
    for r in R:
        if r['hata']: print(f"{r['tag']:>7}   ***  {r['hata']}"); continue
        d = (r['epa']-ref['epa'])*1000 if ref else float('nan')
        print(f"{r['tag']:>7} {r['nk']:>4} {r['etot']:>16.6f} {d:>11.3f} {r['gap']:>8.4f} "
              f"{r['m']:>6.2f} {r['ts']:>10.2e} {str(r['npart']):>6}")

tablo(['ec60','ec70','ec80','ec90','ec100'], 'ADIM 1: ecutwfc (k = 2x2x2)', 'ec100')
tablo(['k1','ec80','k3','k4'],               'ADIM 2: k-izgara (ecut = 80 Ry)', 'k4')
print("\nKriter: |dE/at| < 1 mRy VE |dgap| < 0.02 eV -> o deger secilir ve KILITLENIR.")
print("'kismi' = kismi dolu durum sayisi. Yalitkan icin 0 olmali.")

import os
if os.path.exists('rho640.out'):
    tablo(['rho240','ec80','rho400','rho480','rho640'],
          'ADIM 2b: ecutrho orani (ecutwfc = 80 Ry, k = 2x2x2)', 'rho640')
    print("ec80 = ecutrho 320 (4x). Oranlar: 3x / 4x / 5x / 6x / 8x")
