# H1 girdileri: 08_paw_U/uB{0,4,6}.in kopya; uB2/uS2 = uB4/uS4 + U=2 eV; projwfc girdileri (degauss 0.01 Ry, DeltaE 0.02 eV).
import re, sys
S = sys.argv[1] if len(sys.argv) > 1 else '../../08_paw_U'
def yaz(kaynak, hedef, U=None):
    T = open(f'{S}/{kaynak}.in').read()
    assert len(re.findall(rf"'(\./out_)?{kaynak}'", T)) == 2, f'{kaynak}: prefix/outdir beklenen bicimde degil'
    T = T.replace(f"'{kaynak}'", f"'{hedef}'").replace(f"'./out_{kaynak}'", f"'./out_{hedef}'")
    if U is not None:
        T, n = re.subn(r'(U\s+Fe-3d\s+)[0-9.]+', rf'\g<1>{U}', T)
        assert n == 1, f'{kaynak}: HUBBARD satiri bulunamadi'
    open(f'{hedef}.in', 'w').write(T)
    print(hedef, '<-', kaynak, '| HUBBARD:', ' '.join(l.strip() for l in T.splitlines() if 'Fe-3d' in l) or 'yok')
for k in ('uB0', 'uB4', 'uB6'): yaz(k, k)
yaz('uB4', 'uB2', '2.0'); yaz('uS4', 'uS2', '2.0')
for p in ('uB0', 'uB2', 'uB4', 'uB6'):
    open(f'{p}_proj.in', 'w').write(f"&PROJWFC\n  prefix = '{p}'\n  outdir = './out_{p}'\n  filpdos = 'pdos_{p}/{p}'\n"
                                    f"  degauss = 0.01\n  DeltaE = 0.02\n/\n")
