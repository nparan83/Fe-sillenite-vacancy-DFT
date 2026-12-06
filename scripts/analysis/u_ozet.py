#!/usr/bin/env python3
# u_ozet.py : 08_paw_U ozeti (T10). Kullanim: python3 u_ozet.py 08_paw_U/*.out
# Ad kalibi: u{Saf,A,B,C}{U}.out (orn. uB4.out). Eslesmeyen dosya dE hesabina girmez.
import sys, os, re
import xml.etree.ElementTree as ET
RY, HA = 13.605693, 27.211386

def oku(f):
    t = open(f, errors='ignore').read()
    g = lambda p: re.findall(p, t, re.M)
    e = g(r'^!\s+total energy\s+=\s+(-?\d+\.\d+)')
    m = g(r'total magnetization\s+=\s+(-?\d+\.\d+)')
    u = g(r'U\(\s*Fe[^)]*\)\s*=\s*(\d+\.\d+)')
    o = g(r'output data (?:dir|file)\s+(\S+)')
    b = re.fullmatch(r'u(S|Saf|A|B|C)(\d+)\.out', os.path.basename(f))
    x = os.path.join(os.path.dirname(f), o[-1], 'data-file-schema.xml') if o else None
    return dict(f=os.path.basename(f), jd=t.count('JOB DONE'),
                E=float(e[-1]) if e else None, M=float(m[-1]) if m else None,
                U=u[0] if u else ('0' if 'Hubbard' not in t else '?'),
                site=b.group(1) if b else None, Uad=b.group(2) if b else None, xml=x)

def gap(x):
    if not x or not os.path.isfile(x):
        return None
    bs = ET.parse(x).getroot().find('output/band_structure')
    nu = int(bs.find('nbnd_up').text)
    E, F, W = [], [], []
    for k in bs.findall('ks_energies'):
        W.append(float(k.find('k_point').get('weight')))
        E.append([float(v) * HA for v in k.find('eigenvalues').text.split()])
        F.append([float(v) for v in k.find('occupations').text.split()])
    r = []
    for a, b in ((0, nu), (nu, 2 * nu)):
        N = sum(w * sum(f[a:b]) for w, f in zip(W, F)) / sum(W)
        n = int(round(N))
        if n < 1:
            sys.exit('### K7: N_s = %.3f -> isgaller bos, DUR' % N)
        r.append((N, max(e[a + n - 1] for e in E), min(e[a + n] for e in E)))
    return r

if __name__ == "__main__":
    R = [oku(f) for f in sorted(sys.argv[1:])]
    if not R:
        sys.exit('### DOSYA YOK')
    print('%-10s JD %6s Uad %15s %6s   gUP    gDW    gTEMEL' % ('dosya', 'U(out)', 'E(Ry)', 'M'))
    for d in R:
        g = gap(d['xml']) if d['jd'] == 1 else None
        if g:
            s = '%6.3f %6.3f %6.3f  N=%.2f/%.2f' % (
                g[0][2] - g[0][1], g[1][2] - g[1][1],
                min(g[0][2], g[1][2]) - max(g[0][1], g[1][1]), g[0][0], g[1][0])
        else:
            s = 'XML yok / JD yok'
        print('%-10s %2d %6s %3s %15s %6s  %s' % (d['f'], d['jd'], d['U'], d['Uad'], d['E'], d['M'], s))
        if g and g[0][0] - g[1][0] < 1:
            print('   ### N_up-N_dw < 1 -> GAP GECERSIZ')
    ok = lambda d: d['jd'] == 1 and d['E'] is not None and d['M'] is not None and abs(d['M'] - 5) < 0.05
    print('--- dE = E(site)-E(B) [eV], yalniz JD=1 ve |M-5|<0.05')
    for U in sorted(set(d['Uad'] for d in R if d['Uad'] is not None), key=int):
        S = {d['site']: d for d in R if d['Uad'] == U and ok(d)}
        if 'B' not in S:
            print('U=%s: B yok/gecersiz -> dE yok' % U)
            continue
        print('U=%s: ' % U + '   '.join('%s %+.3f' % (s, (S[s]['E'] - S['B']['E']) * RY)
                                     for s in ('A', 'C') if s in S))
    bad = [d['f'] for d in R if d['site'] is None]
    if bad:
        print('### ad kalibina uymayan (dE disi):', ' '.join(bad))
