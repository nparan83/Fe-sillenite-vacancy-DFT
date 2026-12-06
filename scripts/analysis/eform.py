import re, os
Ry = 13.605693388
BASE = "/arf/scratch/nparan/Bi25FeO39"

def oku(path):
    if not os.path.exists(path): return None, "DOSYA YOK"
    s = open(path, errors='ignore').read()
    e = re.findall(r'!\s+total energy\s+=\s+(-?[\d.]+)', s)
    jd = 'JOB DONE' in s
    bf = 'bfgs converged' in s
    nat = re.search(r'number of atoms/cell\s+=\s+(\d+)', s)
    m  = re.findall(r'total magnetization\s+=\s+(-?[\d.]+)', s)
    p  = re.findall(r'P=\s*(-?[\d.]+)', s)
    if not e: return None, "ENERJI YOK"
    d = dict(E=float(e[-1]), nat=int(nat.group(1)) if nat else None,
             M=float(m[-1]) if m else None, P=float(p[-1]) if p else None,
             jd=jd, bfgs=bf)
    bayrak = [] if jd else ["JOB_DONE YOK"]
    if not bf: bayrak.append("bfgs yok")
    return d, ",".join(bayrak) if bayrak else "OK"

K = {
 'safrel'      : f"{BASE}/03_saf_relax/safrel.out",
 'safvc1'      : f"{BASE}/03_saf_relax/safvc1.out",
 'siteA'       : f"{BASE}/04_site_ABC/siteA.out",
 'siteB2'      : f"{BASE}/04_site_ABC/siteB2.out",
 'siteC3b'     : f"{BASE}/04_site_ABC/siteC3b.out",
 'O2'          : f"{BASE}/06_referans/O2.out",
 'Bi_bulk'     : f"{BASE}/06_referans/Bi_bulk.out",
 'Fe_bcc'      : f"{BASE}/06_referans/Fe_bcc.out",
 'Bi2O3'       : f"{BASE}/06_referans/Bi2O3.out",
 'Fe2O3_afm1'  : f"{BASE}/06_referans/Fe2O3_afm1.out",
 'Fe2O3_afm2'  : f"{BASE}/06_referans/Fe2O3_afm2.out",
 'Fe2O3_fm'    : f"{BASE}/06_referans/Fe2O3_fm.out",
}
D = {}
print(f"{'kosum':>12} {'nat':>4} {'E_tot (Ry)':>17} {'M':>7} {'P(kbar)':>9}  durum")
for k,v in K.items():
    d,st = oku(v)
    if d: D[k]=d; print(f"{k:>12} {str(d['nat']):>4} {d['E']:>17.6f} {str(d['M']):>7} {str(d['P']):>9}  {st}")
    else: print(f"{k:>12} {'-':>4} {'-':>17} {'-':>7} {'-':>9}  {st}")

def E(k): return D[k]['E'] if k in D else None

print("\n" + "="*68)
print("SITE TERCIHI (ayni hucre, ayni parametreler)")
site = {k:E(k) for k in ('siteA','siteB2','siteC3b') if E(k)}
if site:
    ref=min(site.values())
    for k,v in sorted(site.items(), key=lambda x:x[1]):
        print(f"  {k:>8}  {v:16.6f} Ry   dE = {(v-ref)*Ry:+7.3f} eV")

print("\n" + "="*68)
print("HEMATIT MANYETIK TABAN DURUMU (10 atom = 2 f.u.)")
h={k:E(k) for k in ('Fe2O3_afm1','Fe2O3_afm2','Fe2O3_fm') if E(k)}
if h:
    ref=min(h.values())
    for k,v in sorted(h.items(), key=lambda x:x[1]):
        print(f"  {k:>12} {v:16.6f} Ry  dE = {(v-ref)*Ry:+7.3f} eV  M={D[k]['M']}")
    kazanan=min(h,key=h.get)
    print(f"  -> taban durum: {kazanan}")
else: kazanan=None

print("\n" + "="*68)
print("KIMYASAL POTANSIYELLER (atom/f.u. basina, Ry)")
mu={}
if E('O2'):      mu['O_rich']=E('O2')/2
if E('Bi_bulk'): mu['Bi_bulk']=E('Bi_bulk')/2
if E('Fe_bcc'):  mu['Fe_bulk']=E('Fe_bcc')
if E('Bi2O3'):   mu['Bi2O3_fu']=E('Bi2O3')/4     # 20 atom = 4 f.u.
if kazanan:      mu['Fe2O3_fu']=E(kazanan)/2     # 10 atom = 2 f.u.
for k,v in mu.items(): print(f"  {k:>10} = {v:14.6f} Ry")

print("\n" + "="*68)
print("OLUSUM ENTALPILERI (kontrol: negatif olmali)")
if all(x in mu for x in ('Bi2O3_fu','Bi_bulk','O_rich')):
    dh=(mu['Bi2O3_fu']-2*mu['Bi_bulk']-3*mu['O_rich'])*Ry
    print(f"  dH_f(Bi2O3) = {dh:8.3f} eV/f.u.  ({dh/5:.3f} eV/atom)   [deney ~ -5.9 eV/f.u.]")
if all(x in mu for x in ('Fe2O3_fu','Fe_bulk','O_rich')):
    dh=(mu['Fe2O3_fu']-2*mu['Fe_bulk']-3*mu['O_rich'])*Ry
    print(f"  dH_f(Fe2O3) = {dh:8.3f} eV/f.u.  ({dh/5:.3f} eV/atom)   [deney ~ -8.5 eV/f.u.]")
if E('safrel') and all(x in mu for x in ('Bi_bulk','Fe_bulk','O_rich')):
    dh=(E('safrel')-25*mu['Bi_bulk']-mu['Fe_bulk']-40*mu['O_rich'])*Ry
    print(f"  dH_f(Bi25FeO40) = {dh:8.3f} eV/hucre  ({dh/66:.3f} eV/atom)")

print("\n" + "="*68)
print("mu_O ARALIGI ve E_form")
if E('safrel') and all(x in mu for x in ('Bi_bulk','Fe_bulk','O_rich')):
    Etot=E('safrel')
    muO_rich=mu['O_rich']
    # O-poor: Bi(metal) cokelme sinirinda, mu_Fe <= Fe_bulk kisitindan
    muO_poor_1=(Etot-25*mu['Bi_bulk']-mu['Fe_bulk'])/40
    aday=[('Bi+Fe metal', muO_poor_1)]
    if 'Bi2O3_fu' in mu:   # Bi2O3 cokelmesi
        aday.append(('Bi2O3 sinir', None))
    muO_poor=muO_poor_1
    print(f"  mu_O(O-rich) = 1/2 E(O2)       = {muO_rich:12.6f} Ry")
    print(f"  mu_O(O-poor) = metal cokelmesi = {muO_poor:12.6f} Ry")
    print(f"  aralik genisligi = {(muO_rich-muO_poor)*Ry:.3f} eV")
    print(f"\n  {'site':>8} {'E_form O-rich (eV)':>20} {'E_form O-poor (eV)':>20}")
    for k,v in sorted(site.items(), key=lambda x:x[1]):
        print(f"  {k:>8} {(v-Etot+muO_rich)*Ry:>20.3f} {(v-Etot+muO_poor)*Ry:>20.3f}")
    print("\n  NOT: PBE O2 asiri baglanma hatasi (~0.3 eV/O) DUZELTILMEDI.")
    print("       Deneysel dH_f ile kalibrasyon gerekiyor (yukaridaki karsilastirmaya bak).")
