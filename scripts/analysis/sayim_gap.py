# Elektron sayimi ile spin-cozumlu gap (smearing'den bagimsiz). ASCII-only.
# v2 (19 Eki): M XML'den OKUNMAZ - nscf/bands XML'inde 0 yaziliyor (K7).
# N_up/N_dw: isgal varsa agirlikli toplamdan, yoksa --M ile.
# Kullanim: python3 sayim_gap.py [--M 5] xml [xml ...]
import sys
import xml.etree.ElementTree as ET
HA = 27.211386

def oku(p):
    r = ET.parse(p).getroot()
    bs = r.find('output/band_structure')
    nu = int(bs.find('nbnd_up').text); nd = int(bs.find('nbnd_dw').text)
    ne = float(bs.find('nelec').text)
    W, U, D, FU, FD = [], [], [], [], []
    for k in bs.findall('ks_energies'):
        W.append(float(k.find('k_point').get('weight')))
        e = [float(x) * HA for x in k.find('eigenvalues').text.split()]
        U.append(e[:nu]); D.append(e[nu:nu + nd])
        o = k.find('occupations')
        if o is not None:
            f = [float(x) for x in o.text.split()]
            FU.append(sum(f[:nu])); FD.append(sum(f[nu:nu + nd]))
    return W, U, D, FU, FD, ne

def gap(E, n):
    v = max(range(len(E)), key=lambda i: E[i][n - 1])
    c = min(range(len(E)), key=lambda i: E[i][n])
    return E[v][n - 1], E[c][n], v, c

if __name__ == "__main__":
    a = sys.argv[1:]; Marg = None
    if a and a[0] == '--M':
        Marg = float(a[1]); a = a[2:]
    for p in a:
        ad = p.split('/')[0]
        W, U, D, FU, FD, ne = oku(p)
        if FU:
            sw = sum(W)
            xu = sum(w * f for w, f in zip(W, FU)) / sw
            xd = sum(w * f for w, f in zip(W, FD)) / sw
            nup, ndw = int(round(xu)), int(round(xd))
            src = "isgalden N_up=%.4f N_dw=%.4f M=%.4f" % (xu, xd, xu - xd)
        elif Marg is not None:
            nup = int(round((ne + Marg) / 2)); ndw = int(round((ne - Marg) / 2))
            src = "--M %.2f" % Marg
        else:
            print(ad, " HATA: isgal yok, --M verilmedi -> DURULDU (K7)"); continue
        if nup + ndw != int(round(ne)) or nup - ndw < 1:
            print(ad, " HATA: N_up=%d N_dw=%d nelec=%.0f tutarsiz -> DURULDU" % (nup, ndw, ne)); continue
        print(ad, "| nelec=%.0f N_up=%d N_dw=%d nk=%d |" % (ne, nup, ndw, len(U)), src)
        res = {}
        for s, E, n in (('up', U, nup), ('dw', D, ndw)):
            vb, cb, iv, ic = gap(E, n)
            dmin = min(E[i][n] - E[i][n - 1] for i in range(len(E)))
            res[s] = (vb, cb)
            print("  %s: VBM=%.4f (k#%d) CBM=%.4f (k#%d) gap=%+.4f %s | en kucuk dogrudan=%.4f"
                  % (s, vb, iv, cb, ic, cb - vb, 'DOGRUDAN' if iv == ic else 'DOLAYLI', dmin))
        vb = max(res['up'][0], res['dw'][0]); cb = min(res['up'][1], res['dw'][1])
        print("  TEMEL gap (spinler arasi) = %+.4f eV  (<0 ise bant ortusmesi)" % (cb - vb))
