import numpy as np, sys
B = 0.529177210903
def cube(fn):
    L=open(fn).read().splitlines()
    nat=int(L[2].split()[0]); org=np.array([float(x) for x in L[2].split()[1:4]])
    N=[];V=[]
    for i in (3,4,5):
        p=L[i].split(); N.append(int(p[0])); V.append([float(x) for x in p[1:4]])
    N=np.array(N);V=np.array(V);Z=[];R=[]
    for i in range(nat):
        p=L[6+i].split(); Z.append(int(p[0])); R.append([float(x) for x in p[2:5]])
    d=np.fromstring(' '.join(L[6+nat:]),sep=' ').reshape(N)
    return np.array(Z),np.array(R),d,V,N,org

for T in sys.argv[1:]:
    try: Z,R,elf,V,N,org = cube(f"{T}_elf.cube")
    except FileNotFoundError: print(f"\n{T}: cube yok"); continue
    h=np.array([V[0,0],V[1,1],V[2,2]]); cell=h*N
    fr=((R-org)/cell)%1.0
    bi=np.where(Z==83)[0]; O=np.where(Z==8)[0]
    tet=bi[np.argmin(((fr[bi]-0.5)**2).sum(1))]
    kom=[]
    for o in O:
        v=(fr[o]-fr[tet]); v-=np.round(v); v=v*cell
        r=np.linalg.norm(v)*B
        if r<3.5: kom.append((r, v/np.linalg.norm(v)))
    kom.sort(key=lambda x:x[0])
    yakin=[k for k in kom if k[0]<2.5]
    acik=-np.mean([u for _,u in yakin],axis=0); acik/=np.linalg.norm(acik)
    nr=int(np.ceil((2.5/B)/h.min()))+1
    off=np.arange(-nr,nr+1)
    G=np.stack(np.meshgrid(off,off,off,indexing='ij'),-1).reshape(-1,3)
    c=np.round(fr[tet]*N).astype(int)
    dd=G*h+(fr[tet]*cell-c*h); rr=np.linalg.norm(dd,axis=1)*B
    m=(rr>1.5)&(rr<2.5)                      # yalin cift bolgesi
    u=dd[m]/np.linalg.norm(dd[m],axis=1)[:,None]
    keep=np.ones(len(u),bool)
    for r0,uo in kom:                         # TUM O yonlerini disla (45 derece koni)
        keep &= (u@uo) < 0.707
    idx=(c+G[m][keep])%N
    val=elf[idx[:,0],idx[:,1],idx[:,2]]
    uu=u[keep]
    j=val.argmax()
    ac=np.degrees(np.arccos(np.clip(uu[j]@acik,-1,1)))
    print(f"\n===== {T} =====")
    print(f"  Bi_tet O komsulari (A) : {[round(k[0],3) for k in kom[:5]]}")
    print(f"  koordinasyon (<2.5 A)  : {len(yakin)}")
    print(f"  ELF_max (O yonleri HARIC, 1.5-2.5 A) = {val.max():.4f}")
    print(f"  bu maksimumun ACIK YON ile acisi     = {ac:6.1f} derece")
    print(f"  YORUM: {'YALIN CIFT BOSLUGA BAKIYOR' if ac<45 and val.max()>0.60 else 'yonelim zayif/yok'}")
