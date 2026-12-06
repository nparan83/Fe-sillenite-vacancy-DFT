import numpy as np, sys
B = 0.529177210903

def cube(fn):
    L = open(fn).read().splitlines()
    nat = int(L[2].split()[0]); org = np.array([float(x) for x in L[2].split()[1:4]])
    N = []; V = []
    for i in (3,4,5):
        p = L[i].split(); N.append(int(p[0])); V.append([float(x) for x in p[1:4]])
    N = np.array(N); V = np.array(V)
    Z = []; R = []
    for i in range(nat):
        p = L[6+i].split(); Z.append(int(p[0])); R.append([float(x) for x in p[2:5]])
    d = np.fromstring(' '.join(L[6+nat:]), sep=' ').reshape(N)
    return np.array(Z), np.array(R), d, V, N, org

for T in sys.argv[1:]:
    Z, R, d, V, N, org = cube(f"{T}_rho.cube")
    h = np.array([V[0,0], V[1,1], V[2,2]])          # kubik grid adimi (bohr)
    dV = h.prod()
    cell = h * N
    fr = ((R - org) / cell) % 1.0                    # fraksiyonel atom konumlari
    print(f"\n===== {T} =====  {len(Z)} atom | grid {tuple(N)} | dV={dV:.6f} bohr^3"
          f" | toplam yuk={d.sum()*dV:.2f} e")
    bi = np.where(Z==83)[0]; fe = np.where(Z==26)[0]
    tet = bi[np.argmin(((fr[bi]-0.5)**2).sum(1))]
    kaf = np.array([i for i in bi if i != tet])
    print(f"  Bi_tet indeksi = {tet}  frac = ({fr[tet][0]:.4f},{fr[tet][1]:.4f},{fr[tet][2]:.4f})")
    for rc in (1.2, 1.4, 1.6, 1.8):
        rb = rc / B
        nr = int(np.ceil(rb / h.min())) + 1
        off = np.arange(-nr, nr+1)
        gx, gy, gz = np.meshgrid(off, off, off, indexing='ij')
        G = np.stack([gx, gy, gz], -1).reshape(-1,3)
        dd = (G * h)                                  # kutu icindeki kartezyen ofsetler
        q = np.empty(len(Z))
        for k in range(len(Z)):
            c = np.round(fr[k] * N).astype(int)
            idx = (c + G) % N
            r2 = ((dd + (fr[k]*cell - c*h))**2).sum(1)
            q[k] = d[idx[:,0], idx[:,1], idx[:,2]][r2 < rb*rb].sum() * dV
        km, ks = q[kaf].mean(), q[kaf].std()
        print(f"  r={rc:.1f} A | Fe={q[fe][0]:7.3f} | Bi_kafes={km:7.3f} +-{ks:.3f}"
              f" | Bi_tet={q[tet]:7.3f} | FARK(kafes-tet)={km-q[tet]:+7.3f} e")
