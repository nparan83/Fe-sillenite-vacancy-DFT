# Sekil 3 (rev1): kenar PDOS, Bi25FeO40 (sol) ve B (sag), U = 0/2/4/6 eV (PAW, PBE geometrisi, 2x2x2, spin cozumlu).
# Veri (Drive SillenitA/JSSC/Rev1): h1_pdos_csv.tar.gz (B, uB*), pdos_uS{0,2,4,6}.csv (saf). Sutunlar: E-VBM, Fe3d, O2p, Bikaf6s, Bikaf6p, Bitet6s, Bitet6p (up, dw)
import glob, os, tarfile, numpy as np, matplotlib.pyplot as plt
try:
    from google.colab import drive; drive.mount('/content/drive'); R = '/content/drive/MyDrive'
except ImportError: R = os.environ.get('YEREL', '.')
T = (glob.glob(f'{R}/Research/DFT/Bi25FeO39/Sillenit_A/JSSC/Rev1/h1_pdos_csv.tar.gz') or glob.glob(f'{R}/**/h1_pdos_csv.tar.gz', recursive=True))[0]
RV = os.path.dirname(T); D = '/tmp/h1pdos'; os.makedirs(D, exist_ok=True); OUT = f'{RV}/Sekiller'; os.makedirs(OUT, exist_ok=True)
tarfile.open(T).extractall(D, filter='data') if hasattr(tarfile, 'data_filter') else tarfile.open(T).extractall(D)
DOSYA = lambda yap, u: f'{RV}/pdos_uS{u}.csv' if yap == 'saf' else f'{D}/h1_pdos_U{u}.csv'
CIZ = [('O2p', 3, '#c8c8c3', 1.0, 'O 2p'), ('Bikaf6p', 7, '#0072b2', 1.0, r'Bi$_{\rm fw}$ 6p'), ('Bikaf6s', 5, '#e69f00', 1.0, r'Bi$_{\rm fw}$ 6s'),
       ('Fe3d', 1, '#e34a4a', 1.0, 'Fe 3d'), ('Bitet6s', 9, 'k', 5.0, r'Bi$_{\rm tet}$ 6s (×5)')]
plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'axes.titlesize': 9, 'legend.fontsize': 9, 'xtick.labelsize': 9, 'ytick.labelsize': 9,
                     'axes.spines.top': False, 'axes.spines.right': False, 'savefig.dpi': 600, 'legend.frameon': False})
fig, ax = plt.subplots(4, 2, figsize=(7.2, 8.0), sharex=True, sharey=True, gridspec_kw={'hspace': 0.32, 'wspace': 0.06})
trap = getattr(np, 'trapezoid', None) or np.trapz
for j, (yap, bas) in enumerate((('saf', r'Bi$_{25}$FeO$_{40}$'), ('B', r'Bi$_{25}$FeO$_{39}$, vacancy at B'))):
    for i, u in enumerate((0, 2, 4, 6)):
        a = ax[i, j]; f = DOSYA(yap, u); h = open(f).readline(); A = np.loadtxt(f, delimiter=','); E = A[:, 0]
        gap = float(h.split('gap ')[1].split()[0]); a.axvspan(0, gap, color='#efefec', lw=0, zorder=0); a.axhline(0, color='k', lw=0.4)
        for g, c, col, s, lab in CIZ:
            if g == 'O2p':
                a.fill_between(E, 0, A[:, c], color=col, lw=0, label=lab); a.fill_between(E, 0, -A[:, c + 1], color=col, lw=0)
            else:
                w = 1.3 if g in ('Fe3d', 'Bitet6s') else 0.9
                a.plot(E, s * A[:, c], color=col, lw=w, label=lab); a.plot(E, -s * A[:, c + 1], color=col, lw=w)
        a.set_title(r'$\mathbf{%s}$' % 'abcdefgh'[2 * i + j] + f'   U = {u} eV,  gap {gap:.2f} eV', loc='left', pad=3)
        if i == 0: a.text(0.5, 1.17, bas, transform=a.transAxes, ha='center', va='bottom', fontsize=9.5, fontweight='bold')
        m = lambda c, lo, hi: trap(A[(E >= lo) & (E <= hi), c], E[(E >= lo) & (E <= hi)])
        print(f'{yap} U={u}: gap {gap:.3f} | VB 0.5 (up/dw): Fe3d {m(1, -0.5, 0):.3f}/{m(2, -0.5, 0):.3f} | CB 0.5 (up/dw): Fe3d {m(1, gap, gap + .5):.3f}/'
              f'{m(2, gap, gap + .5):.3f} Bi_tet6s {m(9, gap, gap + .5):.3f}/{m(10, gap, gap + .5):.3f} Bi_fw6p {m(7, gap, gap + .5):.2f}/{m(8, gap, gap + .5):.2f}')
ax[0, 0].set_ylim(-7, 7); ax[0, 0].set_yticks([-5, 0, 5]); ax[0, 0].set_yticklabels(['5', '0', '5']); ax[-1, 0].set_xlim(-3, 3.5)
for a in ax[:, 0]: a.text(-0.13, 0.75, '↑', transform=a.transAxes, ha='center', va='center'); a.text(-0.13, 0.25, '↓', transform=a.transAxes, ha='center', va='center')
fig.supxlabel(r'$E - E_{\rm VBM}$ (eV)', fontsize=10, y=0.035); fig.supylabel('PDOS (states/eV/cell)', fontsize=10, x=0.035)
fig.legend(*ax[0, 0].get_legend_handles_labels(), loc='upper center', ncol=5, bbox_to_anchor=(0.5, 0.995), handlelength=1.5, columnspacing=1.2)
fig.subplots_adjust(top=0.88)
fig.savefig(f'{OUT}/Fig3_PDOS_U_rev1.png', bbox_inches='tight')
fig.savefig(f'{OUT}/Fig3_PDOS_U_rev1.tif', dpi=600, bbox_inches='tight', pil_kwargs={'compression': 'tiff_lzw'}); plt.show()