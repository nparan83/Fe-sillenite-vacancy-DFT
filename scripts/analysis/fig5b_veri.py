#!/usr/bin/env python3
# fig5b_veri.py : Sekil 5b - pdos_<r>/pdos_ozet.dat -> fig5b_<r>.dat (E-VBM, Bitet_6s, Bitet_6p, Fe_3d, O_2p).
# VBM/CBM pdos_vbm.kenar ile (XML isgallerinden). 08_paw_U icinden:
#   python3 ../99_analiz/fig5b_veri.py uS0 uB0 uA0 uC0
import sys
import numpy as np
from pdos_vbm import kenar

if __name__ == "__main__":
    for r in sys.argv[1:]:
        ef, v, c = kenar(r)
        A = np.loadtxt('pdos_%s/pdos_ozet.dat' % r, comments='#')
        if A.ndim != 2 or A.shape[1] != 7:
            sys.exit('### %s: pdos_ozet 7 kolon degil -> DUR' % r)
        E = A[:, 0] + ef - v
        np.savetxt('fig5b_%s.dat' % r, np.c_[E, A[:, 2], A[:, 3], A[:, 1], A[:, 6]], fmt='%.4f',
                   header='E-VBM_eV Bitet_6s Bitet_6p Fe_3d O_2p | VBM-EF=%.4f CBM-VBM=%.4f' % (v - ef, c - v))
        print('%s: VBM-EF=%+.3f CBM-VBM=%.3f satir=%d' % (r, v - ef, c - v, len(E)))
