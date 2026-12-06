# H2 girdileri: ../H1/uB{U}.in (PAW, PBE geometrisi) -> vc-relax, kubik hucre korunur (cell_dofree='ibrav').
import re
for u in (0, 2, 4, 6):
    T = open(f'../H1/uB{u}.in').read().replace(f"'uB{u}'", f"'vcB{u}'").replace(f"'./out_uB{u}'", f"'./out_vcB{u}'")
    T, n1 = re.subn(r"calculation\s*=\s*'scf'", "calculation = 'vc-relax'\n  nstep = 200\n  forc_conv_thr = 1.0d-3\n"
                    "  etot_conv_thr = 1.0d-5", T)
    T, n2 = re.subn(r"(&ELECTRONS.*?\n\s*/\s*\n)", r"\1&IONS\n  ion_dynamics = 'bfgs'\n/\n&CELL\n  cell_dynamics = 'bfgs'\n"
                    r"  cell_dofree = 'ibrav'\n  press_conv_thr = 0.5\n/\n", T, flags=re.S | re.I)
    assert n1 == n2 == 1 and f"'vcB{u}'" in T and 'uB' not in T, f'U={u}: sablon beklenen degil'
    open(f'vcB{u}.in', 'w').write(T)
    open(f'vcB{u}_proj.in', 'w').write(f"&PROJWFC\n  prefix = 'vcB{u}'\n  outdir = './out_vcB{u}'\n  filpdos = 'pdos_vcB{u}/vcB{u}'\n"
                                       f"  degauss = 0.01\n  DeltaE = 0.02\n/\n")
    print(f'vcB{u}.in yazildi | HUBBARD:', ' '.join(l.strip() for l in T.splitlines() if 'Fe-3d' in l) or 'yok')
