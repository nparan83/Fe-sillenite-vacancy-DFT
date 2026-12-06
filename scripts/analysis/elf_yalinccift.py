import numpy as np, sys
B = 0.529177210903
def cube(fn):
    L = open(fn).read().splitlines()
    nat = int(L[2].split()[0]); org = np.array([float(x) for x in L[2].split()[1:4]])
    N=[];V=[]
    for i in (3,4,5):
        p=L[i].split(); N.append(int(p[0])); V.append([float(x) for x in p[1:4]])
    N=np.array(N); V=np.array(V); Z=[];R=[]
    for i in range(nat):
        p=L[6+i].split(); Z.append(int(p[0])); R.append([float(x) for x in p[2:5]])
    d=np.fromstring(' '.join(L[6+nat:]),sep=' ').reshape(N)
    return np.array(Z),np.array(R),d,V,N,org

for T in sys.argv[1:]:
    Z,R,elf,V,N,org = cube(f"{T}_elf.cube")
    h = np.array([V[0,0],V[1,1],V[2,2]]); cell = h*N
    fr = ((R-org)/cell) % 1.0
    bi = np.where(Z==83)[0]
    tet = bi[np.argmin(((fr[bi]-0.5)**2).sum(1))]
    O = np.where(Z==8)[0]
    print(f"\n===== {T} =====  ELF min={elf.min():.3f} max={elf.max():.3f}")
    print(f"{'atom':>6} {'tur':>7} {'ELF_max (kabuk 1.4-2.2 A, O yonleri HARIC)':>46}")
    nr = int(np.ceil((2.2/B)/h.min()))+1
    off = np.arange(-nr,nr+1)
    G = np.stack(np.meshgrid(off,off,off,indexing='ij'),-1).reshape(-1,3)
    for k in list(bi):
        c = np.round(fr[k]*N).astype(int)
        dd = G*h + (fr[k]*cell - c*h)
        r = np.linalg.norm(dd,axis=1)*B
        m = (r>1.4)&(r<2.2)
        # O yonlerini disla: her O'ya dogru 45 derece koni
        u = dd[m]/np.linalg.norm(dd[m],axis=1)[:,None]
        keep = np.ones(len(u),bool)
        for o in O:
            v = (fr[o]-fr[k]); v -= np.round(v); v = v*cell
            if np.linalg.norm(v)*B < 3.0:
                keep &= (u @ (v/np.linalg.norm(v))) < 0.707
        idx = (c+G[m][keep]) % N
        val = elf[idx[:,0],idx[:,1],idx[:,2]]
        tag = "Bi_TET" if k==tet else "Bi_kafes"
        print(f"{k:>6} {tag:>9}   {val.max():.4f}")
