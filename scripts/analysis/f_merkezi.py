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

A = np.array([0.107711]*3)          # cikarilan O'nun (A sitesi) fraksiyonel konumu
for T in ('lw_O40','lw_O39'):
    Ze,Re,elf,V,N,org = cube(f"{T}_elf.cube")
    Zr,Rr,rho,_,_,_   = cube(f"{T}_rho.cube")
    h=np.array([V[0,0],V[1,1],V[2,2]]); cell=h*N; dV=h.prod()
    c=np.round(A*N).astype(int)
    nr=int(np.ceil((1.3/B)/h.min()))+1
    off=np.arange(-nr,nr+1)
    G=np.stack(np.meshgrid(off,off,off,indexing='ij'),-1).reshape(-1,3)
    dd=G*h+(A*cell-c*h); r=np.linalg.norm(dd,axis=1)*B
    idx=(c+G)%N
    e=elf[idx[:,0],idx[:,1],idx[:,2]]; q=rho[idx[:,0],idx[:,1],idx[:,2]]
    m=r<1.0
    print(f"\n===== {T} — A SITESI KONUMU (0.1077,0.1077,0.1077) =====")
    print(f"  ELF (r<0.5 A) max = {e[r<0.5].max():.4f}   ortalama = {e[r<0.5].mean():.4f}")
    print(f"  ELF (r<1.0 A) max = {e[m].max():.4f}")
    print(f"  kure-ici yuk r<1.0 A = {q[m].sum()*dV:.4f} e")
    print(f"  merkez noktasi: ELF = {elf[c[0],c[1],c[2]]:.4f}, rho = {rho[c[0],c[1],c[2]]:.5f}")
