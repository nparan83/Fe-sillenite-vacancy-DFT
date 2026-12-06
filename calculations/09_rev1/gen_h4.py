# H4 (LOBSTER pCOHP) hazirligi. Kullanim: python3 gen_h4.py AD KAYNAK.in KAYNAK.save   (ornek: B ../H1/uB0.in ../H1/out_uB0/uB0.save)
# LOBSTER 6.0.0 kilavuzu s.7-8: girdi adi *.scf.in, wf_collect, calculation scf/nscf, nosym=.true., Gamma hilesi yok, PAW (UPF),
# nbnd >= yerel baz orbital sayisi (s.9). Yuk yogunlugu kaynak scf'ten kopyalanir (wfc haric); orijinale dokunulmaz.
import re, sys, os, shutil, numpy as np
ad, kin, ksave = sys.argv[1:4]; T = open(kin).read(); pre = re.search(r"prefix\s*=\s*'([^']+)'", T)[1]
T = re.sub(r"calculation\s*=\s*'scf'", "calculation = 'nscf'\n  wf_collect = .true.", T)
T = re.sub(r"outdir\s*=\s*'[^']*'", "outdir = './out'", T)
T, n = re.subn(r"(nspin\s*=\s*2)", r"\1\n  nosym = .true.\n  nbnd = 460", T); assert n == 1 and "'nscf'" in T and 'HUBBARD' not in T
os.makedirs(ad, exist_ok=True); open(f'{ad}/{ad}.scf.in', 'w').write(T)
shutil.copytree(ksave, f'{ad}/out/{pre}.save', ignore=shutil.ignore_patterns('wfc*'), dirs_exist_ok=True)
a0 = float(re.search(r'celldm\(1\)\s*=\s*([\d.]+)', T)[1]) * 0.529177
at = [(m[1], np.array([float(m[2]), float(m[3]), float(m[4])])) for m in
      re.finditer(r'^\s*(Bi|Fe|O)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)', T.split('ATOMIC_POSITIONS')[1], re.M)]
mes = lambda i, j: a0 * np.linalg.norm((at[i][1] - at[j][1] + 0.5) % 1 - 0.5)
bi = [i for i, (s, _) in enumerate(at) if s == 'Bi']; tet = min(bi, key=lambda i: np.linalg.norm((at[i][1] % 1) - 0.5))
L = ['COHPstartEnergy -14', 'COHPendEnergy 5', 'usebasisset pbeVaspFit2015', 'cohpGenerator from 1.9 to 2.7 type Bi type O']
for c in (tet, bi[0] if bi[0] != tet else bi[1]):          # Bi_tet ve bir cerceve Bi: orbital cozumlu
    for j, (s, _) in enumerate(at):
        if s == 'O' and mes(c, j) <= 2.7: L.append(f'cohpBetween atom {c+1} atom {j+1} orbitalWise'); print(f'{ad}: atom {c+1}-{j+1} {mes(c, j):.3f} A')
open(f'{ad}/lobsterin', 'w').write('\n'.join(L) + '\n'); print(f'{ad}: Bi_tet = atom {tet+1}, {len(at)} atom, lobsterin {len(L)} satir')
