#!/usr/bin/env python3
# pdos_vbm.py : Bi_tet 6s/6p profili VBM'ye gore (E-VBM). XML: prefix/outdir r.in'den.
# 08_paw_U icinden: python3 ../99_analiz/pdos_vbm.py uS0 uB0 uA0 uC0
import sys, re
import numpy as np
import xml.etree.ElementTree as ET
HA = 27.211386
B = [(-12, -8), (-8, -3), (-3, -2.5), (-2.5, -2), (-2, -1.5), (-1.5, -1), (-1, -0.5),
     (-0.5, 0), (0, 1), (1, 3)]

def kenar(r):
    t = open(r + '.in').read()
    P = re.search(r"prefix\s*=\s*'([^']+)'", t).group(1)
    O = re.search(r"outdir\s*=\s*'([^']+)'", t).group(1)
    bs = ET.parse('%s/%s.save/data-file-schema.xml' % (O, P)).getroot().find('output/band_structure')
    if bs.find('fermi_energy') is None:
        sys.exit('### %s: fermi_energy yok -> DUR' % r)
    ef = float(bs.find('fermi_energy').text) * HA
    E, F = [], []
    for k in bs.findall('ks_energies'):
        E += [float(v) * HA for v in k.find('eigenvalues').text.split()]
        F += [float(v) for v in k.find('occupations').text.split()]
    E, F = np.array(E), np.array(F)
    return ef, E[F > 0.5].max(), E[F < 0.5].min()

def integ(y, x):
    return float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(x))) if len(x) > 1 else 0.0

if __name__ == "__main__":
    print('E-VBM kutulari: ' + ' '.join('[%g,%g]' % b for b in B))
    for r in sys.argv[1:]:
        ef, v, c = kenar(r)
        A = np.loadtxt('pdos_%s/pdos_ozet.dat' % r, comments='#')
        if A.ndim != 2 or A.shape[1] != 7:
            sys.exit('### %s: pdos_ozet 7 kolon degil -> DUR' % r)
        E = A[:, 0] + ef - v
        print('== %s  VBM-EF=%+.3f  CBM-VBM=%.3f eV' % (r, v - ef, c - v))
        for j, ad in ((2, '6s'), (3, '6p')):
            print('   %s ' % ad + ' '.join('%5.2f' % integ(A[(E >= a) & (E <= b), j], E[(E >= a) & (E <= b)])
                                         for a, b in B))
