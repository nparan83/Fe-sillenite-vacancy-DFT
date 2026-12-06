# Bant yolu teshisi: ayni-k tutarliligi, yol-ag farki (G/X/M/R), puruzluluk. ASCII-only.
# Kullanim: python3 bant_teshis.py yol_xml ag_xml N_up N_dw
import sys
import xml.etree.ElementTree as ET
HA = 27.211386

def fold(x):
    y = abs(x) % 1.0
    return round(min(y, 1 - y), 4)

def key(q):
    f = tuple(fold(x) for x in q)
    if not all(v in (0.0, 0.5) for v in f): return None
    return min(f[i:] + f[:i] for i in range(3))

def L(p):
    bs = ET.parse(p).getroot().find('output/band_structure')
    nu = int(bs.find('nbnd_up').text); K, E = [], []
    for k in bs.findall('ks_energies'):
        K.append(key([float(x) for x in k.find('k_point').text.split()]))
        e = [float(x) * HA for x in k.find('eigenvalues').text.split()]
        E.append((e[:nu], e[nu:]))
    return K, E

if __name__ == "__main__":
    Kp, Ep = L(sys.argv[1]); Km, Em = L(sys.argv[2])
    Nu, Nd = int(sys.argv[3]), int(sys.argv[4])
    print("ayni k, yol icinde (VB ust 3 + CB alt 2, max |fark| meV):")
    sk = 0.0
    for a, b, ad in ((0, 90, 'G'), (30, 150, 'X')):
        du = max(abs(Ep[a][0][n] - Ep[b][0][n]) for n in range(Nu - 3, Nu + 2))
        dd = max(abs(Ep[a][1][n] - Ep[b][1][n]) for n in range(Nd - 3, Nd + 2))
        sk = max(sk, du, dd)
        print("  %s k#%d-k#%d : up %.1f  dw %.1f" % (ad, a, b, du * 1e3, dd * 1e3))
    print("yol - ag, G/X/M/R (meV):")
    w = 0.0
    for i, k in enumerate(Kp):
        if k is not None and k in Km:
            j = Km.index(k)
            r = [Ep[i][0][Nu-1] - Em[j][0][Nu-1], Ep[i][0][Nu] - Em[j][0][Nu], Ep[i][1][Nd-1] - Em[j][1][Nd-1]]
            w = max(w, max(abs(x) for x in r))
            print("  k#%3d %s : up VB %+7.1f  up CB %+7.1f  dw VB %+7.1f" % (i, k, r[0]*1e3, r[1]*1e3, r[2]*1e3))
    v = [Ep[i][0][Nu-1] for i in range(len(Ep))]
    d2 = sorted(abs(v[i+1] - 2*v[i] + v[i-1]) for i in range(1, len(v) - 1))
    print("up VB ust bant 2. fark: medyan %.1f max %.1f meV" % (d2[len(d2)//2] * 1e3, d2[-1] * 1e3))
    ok = w < 0.005 and sk < 0.002 and d2[len(d2)//2] < 0.010
    print("KARAR:", ("GECTI" if ok else "KALDI"), "| ayni-k %.1f meV, yol-ag %.1f meV" % (sk * 1e3, w * 1e3))
