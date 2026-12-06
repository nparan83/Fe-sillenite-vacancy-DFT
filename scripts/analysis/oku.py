import re, os, glob, sys, xml.etree.ElementTree as ET
Ha = 27.211386
def oku(t):
    o = f"{t}.out"
    if not os.path.exists(o): return None
    s = open(o, errors='ignore').read()
    if 'JOB DONE' not in s:
        err = re.search(r'Error in routine\s+(\S+).*?\n\s*(.+)', s)
        return dict(tag=t, hata='COKTU: '+(err.group(2).strip() if err else 'JOB DONE yok'))
    e = re.findall(r'!\s+total energy\s+=\s+(-?[\d.]+)', s)
    if not e: return dict(tag=t, hata='ENERJI YOK')
    nat = int(re.search(r'number of atoms/cell\s+=\s+(\d+)', s).group(1))
    nk  = int(re.search(r'number of k points=\s+(\d+)', s).group(1))
    ts  = re.findall(r'smearing contrib.*?=\s+(-?[\d.E+-]+)', s)
    m   = re.findall(r'total magnetization\s+=\s+(-?[\d.]+)', s)
    ef  = re.findall(r'the Fermi energy is\s+(-?[\d.]+)', s)
    P   = re.findall(r'P=\s*(-?[\d.]+)', s)
    gap, npart = float('nan'), None
    x = glob.glob(f"out_{t}/{t}.save/data-file-schema.xml")
    if x:
        r = ET.parse(x[0]).getroot(); eig, occ = [], []
        for ks in r.iter('ks_energies'):
            eig += [float(v)*Ha for v in ks.find('eigenvalues').text.split()]
            occ += [float(v)    for v in ks.find('occupations').text.split()]
        oc=[a for a,f in zip(eig,occ) if f>0.5]; un=[a for a,f in zip(eig,occ) if f<=0.5]
        npart = sum(1 for f in occ if 1e-6 < f < 1-1e-6)
        if oc and un: gap = min(un)-max(oc)
    return dict(tag=t, etot=float(e[-1]), nat=nat, nk=nk, epa=float(e[-1])/nat,
                ts=float(ts[-1]) if ts else 0.0, m=float(m[-1]) if m else float('nan'),
                ef=float(ef[-1]) if ef else float('nan'),
                P=float(P[-1]) if P else float('nan'), gap=gap, npart=npart, hata=None)

def tablo(tags, baslik, ref_tag):
    print(f"\n===== {baslik} =====")
    R=[r for r in (oku(t) for t in tags) if r]
    ref=next((r for r in R if r['tag']==ref_tag and not r['hata']), None)
    print(f"{'run':>8} {'nk':>4} {'E_tot(Ry)':>16} {'dE/at(mRy)':>11} {'gap(eV)':>8} "
          f"{'M':>6} {'E_F(eV)':>9} {'-TS(Ry)':>10} {'kismi':>6} {'P(kbar)':>9}")
    for r in R:
        if r['hata']: print(f"{r['tag']:>8}   ***  {r['hata']}"); continue
        d=(r['epa']-ref['epa'])*1000 if ref else float('nan')
        print(f"{r['tag']:>8} {r['nk']:>4} {r['etot']:>16.6f} {d:>11.3f} {r['gap']:>8.4f} "
              f"{r['m']:>6.2f} {r['ef']:>9.4f} {r['ts']:>10.2e} {str(r['npart']):>6} {r['P']:>9.2f}")

if __name__ == '__main__':
    tablo(sys.argv[2:], sys.argv[1], sys.argv[-1])
