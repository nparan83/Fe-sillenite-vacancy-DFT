# vcS0: saf (Bi25FeO40) PAW vc-relax, U = 0; ayarlar H2 vcB* ile ayni (gen_vc.py). Kaynak: 08_paw_U/uS0.in
import re
T = open('../../08_paw_U/uS0.in').read()
assert "'uS0'" in T and "'./out_uS0'" in T and 'Fe-3d' not in T, 'uS0.in beklenen bicimde degil (prefix/outdir/HUBBARD)'
T = T.replace("'uS0'", "'vcS0'").replace("'./out_uS0'", "'./out_vcS0'")
T, n1 = re.subn(r"calculation\s*=\s*'scf'", "calculation = 'vc-relax'\n  nstep = 200\n  forc_conv_thr = 1.0d-3\n"
                "  etot_conv_thr = 1.0d-5", T)
T, n2 = re.subn(r"(&ELECTRONS.*?\n\s*/\s*\n)", r"\1&IONS\n  ion_dynamics = 'bfgs'\n/\n&CELL\n  cell_dynamics = 'bfgs'\n"
                r"  cell_dofree = 'ibrav'\n  press_conv_thr = 0.5\n/\n", T, flags=re.S | re.I)
assert n1 == n2 == 1, 'sablon beklenen degil'
open('vcS0.in', 'w').write(T)
open('vcS0_proj.in', 'w').write("&PROJWFC\n  prefix = 'vcS0'\n  outdir = './out_vcS0'\n  filpdos = 'pdos_vcS0/vcS0'\n"
                                "  degauss = 0.01\n  DeltaE = 0.02\n/\n")
print('vcS0.in yazildi:', sum(1 for l in T.splitlines() if re.match(r'\s*(Bi|Fe|O)\s+-?[\d.]', l)), 'atom')
