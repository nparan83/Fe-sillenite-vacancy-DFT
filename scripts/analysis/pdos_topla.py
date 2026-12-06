import glob, re, sys, os
import numpy as np
d = sys.argv[1]; ef = float(sys.argv[2]); tet = int(sys.argv[3])   # tet = Bi_tet atom no
P_ = {os.path.basename(f).split('.pdos_atm')[0] for f in glob.glob(f"{d}/*.pdos_atm*")}
if len(P_) != 1: sys.exit('### %s: %d farkli prefix %s -> DUR' % (d, len(P_), sorted(P_)))
grp = {'Fe_3d':[], 'Bitet_6s':[], 'Bitet_6p':[], 'Bikaf_6s':[], 'Bikaf_6p':[], 'O_2p':[]}
for f in glob.glob(f"{d}/*.pdos_atm*"):
    m = re.search(r'atm#(\d+)\((\w+)\)_wfc#\d+\((\w)\)', os.path.basename(f))
    if not m: continue
    n, sp, w = int(m.group(1)), m.group(2), m.group(3)
    k = None
    if sp=='Fe' and w=='d': k='Fe_3d'
    elif sp=='Bi' and w in 'sp': k=('Bitet_6' if n==tet else 'Bikaf_6')+w
    elif sp=='O'  and w=='p': k='O_2p'
    if k: grp[k].append(f)
E=None; out={}
for k,fs in grp.items():
    if not fs: continue
    S=None
    for f in fs:
        a=np.loadtxt(f)
        if E is None: E=a[:,0]-ef
        s=a[:,1]+a[:,2] if a.shape[1]>=3 else a[:,1]
        S=s if S is None else S+s
    out[k]=S/ (len(fs) if k.startswith('Bikaf') else 1)   # kafes = ORTALAMA
np.savetxt(f"{d}/pdos_ozet.dat", np.column_stack([E]+[out[k] for k in out]),
           header="E-EF "+" ".join(out.keys()))
print("dosya:", f"{d}/pdos_ozet.dat", "| E_F =", ef, "| Bi_tet atom no =", tet)
print("kolonlar:", "E-EF", *out.keys())
for lo,hi,ad in ((-1.0,0.0,'VB tepesi'),(0.0,2.0,'CB tabani'),(-12,-8,'Bi-6s derin')):
    m=(E>=lo)&(E<=hi)
    print(f"  {ad:12s} [{lo:+5.1f},{hi:+5.1f}] : " +
          " ".join(f"{k}={np.trapz(out[k][m],E[m]):7.3f}" for k in out))
