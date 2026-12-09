# TOC graphic (2.00 x 2.00 in, 600 dpi): ELF slices of Fig. 2a for Bi25FeO40 and configuration B, cropped around Bi_tet.
# Data: data/figure_data/sekil_v2/fig2a_{saf,B}.npz. Gaps quoted from the paper (0.24 eV, spin-conserving 1.69 eV; PBE).
import os, numpy as np, matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
D = os.environ.get('SEKIL_V2', '../../data/figure_data/sekil_v2')
INK, C_O, C_V = '#1a1a1a', '#dc3228', '#eb6834'
SEQ = LinearSegmentedColormap.from_list('mavi', ['#fcfcfb', '#cde2fb', '#9ec5f4', '#6da7ec', '#3987e5', '#256abf', '#184f95', '#0d366b'])
plt.rcParams.update({'font.size': 7, 'savefig.dpi': 600})
XL, YL = (-2.3, 2.3), (-1.3, 3.0)
POS = {'saf': [0.03, 0.25, 0.455, 0.56], 'B': [0.515, 0.25, 0.455, 0.56]}
TT = {'saf': r'Bi$_{25}$FeO$_{40}$', 'B': r'Bi$_{25}$FeO$_{39}$'}
SUB = {'saf': 'Bi$^{5+}$, no lone pair\ngap 0.24 eV', 'B': 'Bi$^{3+}$, lone pair\ngap 1.69 eV'}
bb = dict(boxstyle='round,pad=0.1', fc='white', ec='none', alpha=0.85)
fig = plt.figure(figsize=(2.0, 2.0))
for n in ['saf', 'B']:
    ax = fig.add_axes(POS[n]); z = np.load(f'{D}/fig2a_{n}.npz'); s, t, E = z['s'], z['t'], z['elf']
    ax.imshow(E, origin='lower', extent=(s[0], s[-1], t[0], t[-1]), cmap=SEQ, vmin=0, vmax=1)
    ax.contour(s, t, E, levels=[0.6], colors=INK, linewidths=0.4)
    for x, y, kk, _ in z['atoms']:
        if kk == 0: ax.plot(x, y, 'o', ms=6, mfc='#4646e6', mec=INK, mew=0.5, zorder=4)
        elif kk == 2: ax.plot(x, y, 'o', ms=4, mfc=C_O, mec='white', mew=0.5, zorder=4)
    vx, vy, bos = z['vac']
    if bos:
        ax.plot(vx, vy, 'o', ms=7, mfc='none', mec=C_V, mew=1.0, zorder=5)
        ax.annotate('vacancy', xy=(vx - 0.3, vy + 0.15), xytext=(-2.15, 2.55), color=C_V, ha='left', va='center', bbox=bb, zorder=6,
                    arrowprops=dict(arrowstyle='-', color=C_V, lw=0.5))
        ax.annotate('lone pair', xy=(-0.2, 1.35), xytext=(-2.15, 0.6), color=INK, ha='left', va='center', bbox=bb, zorder=6,
                    arrowprops=dict(arrowstyle='-', color=INK, lw=0.5))
    ax.set(xlim=XL, ylim=YL, xticks=[], yticks=[]); ax.set_aspect('equal')
    for sp in ax.spines.values(): sp.set_visible(True); sp.set_linewidth(0.8)
    ax.set_title(TT[n], fontsize=8, pad=2)
    ax.text(0.5, -0.06, SUB[n], transform=ax.transAxes, ha='center', va='top', linespacing=1.15)
fig.savefig('PaperA_TOC_graphic.tif', dpi=600, pil_kwargs={'compression': 'tiff_lzw'})
