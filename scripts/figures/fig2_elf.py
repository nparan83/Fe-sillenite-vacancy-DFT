# ==== Makale A - Sekil 2 (rev1): (a) ELF kesitleri, etiketli; (b) ELF radyal profili. Veri: Veri/sekil_v2.tar.gz (fig2a_*.npz, fig4b_elf.dat) ====
import glob, os, tarfile, numpy as np, matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
try:
    from google.colab import drive; drive.mount('/content/drive'); R0 = '/content/drive/MyDrive'
except ImportError: R0 = os.environ.get('YEREL', '.')
g = lambda pat: (glob.glob(f'{R0}/Research/DFT/Bi25FeO39/{pat}') or glob.glob(f'{R0}/**/{os.path.basename(pat)}', recursive=True))[0]
TAR = g('Veri/sekil_v2.tar.gz'); OUT = os.path.dirname(g('SillenitA/JSSC/Rev1/Sekiller/Bi25FeO40_relaxed_VESTA_v2.png'))
tarfile.open(TAR).extractall('/tmp', filter='data') if hasattr(tarfile, 'data_filter') else tarfile.open(TAR).extractall('/tmp')
D = '/tmp/sekil_v2'; INK, MUTED, GRID = '#1a1a1a', '#6b6a66', '#e6e5e0'; C_O = '#dc3228'
COL = {'saf': '#2a78d6', 'B': '#eb6834', 'A': '#1baf7a', 'C': '#eda100'}; LS = {'saf': '-', 'B': '-', 'A': '--', 'C': ':'}
LAB = {'saf': r'Bi$_{25}$FeO$_{40}$', 'B': 'vacancy at B', 'A': 'vacancy at A', 'C': 'vacancy at C'}
SEQ = LinearSegmentedColormap.from_list('mavi', ['#fcfcfb', '#cde2fb', '#9ec5f4', '#6da7ec', '#3987e5', '#256abf', '#184f95', '#0d366b'])
plt.rcParams.update({'font.size': 9, 'axes.titlesize': 9, 'legend.fontsize': 8, 'savefig.dpi': 600, 'legend.frameon': False,
                     'axes.spines.top': False, 'axes.spines.right': False})
fig = plt.figure(figsize=(7.2, 3.75))
gs = fig.add_gridspec(2, 5, width_ratios=[1, 1, 0.07, 0.55, 1.45], left=0.07, right=0.99, bottom=0.12, top=0.92, wspace=0.10, hspace=0.22)
axs = [fig.add_subplot(gs[i, j]) for i in range(2) for j in range(2)]
bb = dict(boxstyle='round,pad=0.15', fc='white', ec='none', alpha=0.85)
for k, (ax, n) in enumerate(zip(axs, ['saf', 'B', 'A', 'C'])):
    z = np.load(f'{D}/fig2a_{n}.npz'); s, t, E = z['s'], z['t'], z['elf']
    im = ax.imshow(E, origin='lower', extent=(s[0], s[-1], t[0], t[-1]), cmap=SEQ, vmin=0, vmax=1)
    ax.contour(s, t, E, levels=[0.6], colors=INK, linewidths=0.5)
    for x, y, kk, _ in z['atoms']:
        if kk == 0 and abs(x) < 0.3 and abs(y) < 0.5: ax.plot(x, y, 'o', ms=8, mfc='#4646e6', mec=INK, mew=0.7, zorder=4)
        elif kk == 2: ax.plot(x, y, 'o', ms=5, mfc=C_O, mec='white', mew=0.7, zorder=4)
        elif kk == 1: ax.plot(x, y, 'o', ms=6, mfc='#b57100', mec=INK, mew=0.6, zorder=4)
        else: ax.plot(x, y, 'o', ms=7, mfc='#3c3c3c', mec='white', mew=0.6, zorder=4)
    ax.text(0.35, -0.45, r'Bi$_{\rm tet}$', fontsize=7, color=INK, bbox=bb, zorder=6)
    vx, vy, bos = z['vac']
    if bos:
        ax.plot(vx, vy, 'o', ms=9, mfc='none', mec=COL['B'], mew=1.3, zorder=5)
        ax.annotate('vacant B site', xy=(vx + 0.18, vy + 0.15), xytext=(0.9, 2.75), fontsize=7, color=INK, bbox=bb, zorder=6,
                    arrowprops=dict(arrowstyle='-', color=INK, lw=0.6))
        ax.annotate('lone pair', xy=(-0.25, 1.45), xytext=(-2.85, 2.75), fontsize=7, color=INK, bbox=bb, zorder=6,
                    arrowprops=dict(arrowstyle='-', color=INK, lw=0.6))
    if n == 'saf':
        ax.annotate('O basin', xy=(0.35, 2.3), xytext=(1.0, 3.0), fontsize=7, color=INK, bbox=bb, zorder=6,
                    arrowprops=dict(arrowstyle='-', color=INK, lw=0.6))
    ax.set_title(LAB[n], pad=2); ax.set_aspect('equal'); ax.set_xlim(s[0], s[-1]); ax.set_ylim(t[0], t[-1])
    ax.set_xticks([-2, 0, 2]); ax.set_yticks([-2, 0, 2])
    if k < 2: ax.set_xticklabels([])
    else: ax.set_xlabel('in-plane (Å)')
    if k % 2: ax.set_yticklabels([])
    else: ax.set_ylabel('along [111] (Å)')
cax = fig.add_subplot(gs[:, 2]); cb = fig.colorbar(im, cax=cax); cb.ax.set_title('ELF', fontsize=9, pad=4); cb.set_ticks([0, 0.5, 1])
fig.text(0.005, 0.95, 'a', fontweight='bold', fontsize=10)
bx = fig.add_subplot(gs[:, 4]); A = np.loadtxt(f'{D}/fig4b_elf.dat'); ad = open(f'{D}/fig4b_elf.dat').readline().split()[2:]
bx.axvspan(1.05, 1.65, color=GRID, lw=0)
for n in ['saf', 'B', 'A', 'C']:
    j = ad.index(n); bx.plot(A[:, 0], A[:, j + 1], color=COL[n], ls=LS[n], lw=1.6, label=LAB[n])
bx.text(1.35, 0.03, 'search\nwindow', ha='center', va='bottom', fontsize=7, color=MUTED)
bx.text(2.2, 0.03, 'neighbouring\nO basins', ha='center', va='bottom', fontsize=7, color=MUTED)
bx.set(xlim=(A[0, 0], A[-1, 0]), ylim=(0, 1), xlabel=r'distance from Bi$_{\rm tet}$ (Å)', ylabel='max ELF (bond directions excluded)')
bx.legend(loc='upper left'); fig.text(0.585, 0.95, 'b', fontweight='bold', fontsize=10)
fig.savefig(f'{OUT}/Fig2_rev1.png', bbox_inches='tight')
fig.savefig(f'{OUT}/Fig2_rev1.tif', dpi=600, bbox_inches='tight', pil_kwargs={'compression': 'tiff_lzw'}); plt.show()
