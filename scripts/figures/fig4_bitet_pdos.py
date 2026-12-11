# ==== Makale A - Sekil 4 (rev1): Bi_tet 6s ve 6p PDOS, saf + B, A, C (PAW, U = 0, 2x2x2). Veri: Veri/sekil_v2.tar.gz (fig5b_u*0.dat) ====
# Gonderilen surumle (ciz_pa.py, 31.10) ayni veri ve duzen; etiketler ve stil rev1 Sekil 2/5 ile esitlendi; 600 dpi TIF.
import glob, os, re, tarfile, numpy as np, matplotlib.pyplot as plt
try:
    from google.colab import drive; drive.mount('/content/drive'); R0 = '/content/drive/MyDrive'
except ImportError: R0 = os.environ.get('YEREL', '.')
g = lambda pat: (glob.glob(f'{R0}/Research/DFT/Bi25FeO39/{pat}') or glob.glob(f'{R0}/**/{os.path.basename(pat)}', recursive=True))[0]
TAR = g('Veri/sekil_v2.tar.gz'); OUT = os.path.dirname(g('Sillenit_A/JSSC/Rev1/Sekiller/Bi25FeO40_relaxed_VESTA_v2.png'))
tarfile.open(TAR).extractall('/tmp', filter='data') if hasattr(tarfile, 'data_filter') else tarfile.open(TAR).extractall('/tmp')
D = '/tmp/sekil_v2'; INK, MUTED, GRID = '#1a1a1a', '#6b6a66', '#e6e5e0'; C6P = '#6250d6'
LAB = {'saf': r'Bi$_{25}$FeO$_{40}$', 'B': 'vacancy at B', 'A': 'vacancy at A', 'C': 'vacancy at C'}
plt.rcParams.update({'font.size': 9, 'axes.titlesize': 9, 'legend.fontsize': 9, 'savefig.dpi': 600, 'legend.frameon': False,
                     'axes.spines.top': False, 'axes.spines.right': False})
fig, axs = plt.subplots(4, 1, figsize=(3.4, 6.0), sharex=True, gridspec_kw={'hspace': 0.32})
for ax, (r, n) in zip(axs, [('uS0', 'saf'), ('uB0', 'B'), ('uA0', 'A'), ('uC0', 'C')]):
    f = f'{D}/fig5b_{r}.dat'; gap = float(re.search(r'CBM-VBM=([-\d.]+)', open(f).readline()).group(1)); P = np.loadtxt(f)
    ax.axvspan(0, gap, color=GRID, lw=0)
    ax.fill_between(P[:, 0], P[:, 1], color=INK, alpha=0.15, lw=0)
    ax.plot(P[:, 0], P[:, 1], color=INK, lw=1.3, label=r'Bi$_{\rm tet}$ 6s')
    ax.plot(P[:, 0], P[:, 2], color=C6P, lw=1.3, ls='--', label=r'Bi$_{\rm tet}$ 6p')
    ax.set_title(LAB[n], loc='left', pad=2); ax.set_xlim(-12, 4); ax.set_ylim(0, None); ax.set_ylabel('PDOS')
    print(f'{n}: gap {gap:.3f} eV')
axs[-1].set_xlabel(r'$E - E_{\rm VBM}$ (eV)'); fig.subplots_adjust(top=0.91)
fig.legend(*axs[0].get_legend_handles_labels(), loc='lower center', bbox_to_anchor=(0.55, 0.93), ncol=2)
fig.savefig(f'{OUT}/Fig4_rev1.png', bbox_inches='tight')
fig.savefig(f'{OUT}/Fig4_rev1.tif', dpi=600, bbox_inches='tight', pil_kwargs={'compression': 'tiff_lzw'}); plt.show()