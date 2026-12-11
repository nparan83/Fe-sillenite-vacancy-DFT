# ==== Makale A - Sekil 1 (rev1): (a) VESTA hucre goruntusu + lejant, (b) [111] ekseni boyunca alti O sitesi, (c) Bi_tet cevreleri ====
# Veri (Drive): Rev1/Sekiller/Bi25FeO40_Green_v3.png (Nejdet, VESTA; Bi25FeO40_Green_v3.vesta: c dikey, derinlik efekti ve pusula kapali, Fe kahve, Bi_tet mavi), Veri/sekil_v2.tar.gz (XSF'ler, 24.10).
# (b) konumlari Tablo 1 (MP CIF baslangic yapisi, a = 10.3625 A): A 0.10771, D2 0.31432, B 0.61386, D1 0.80893 (4e, x,x,x).
import glob, os, tarfile, numpy as np, matplotlib.pyplot as plt
from matplotlib.patches import Patch, Circle, Polygon
from matplotlib.lines import Line2D
from matplotlib.legend_handler import HandlerTuple
import matplotlib.patheffects as pe
try:
    from google.colab import drive; drive.mount('/content/drive'); R0 = '/content/drive/MyDrive'
except ImportError: R0 = os.environ.get('YEREL', '.')
g = lambda pat: (glob.glob(f'{R0}/Research/DFT/Bi25FeO39/{pat}') or glob.glob(f'{R0}/**/{os.path.basename(pat)}', recursive=True))[0]
PNG, TAR = g('Sillenit_A/JSSC/Rev1/Sekiller/Bi25FeO40_Green_v3.png'), g('Veri/sekil_v2.tar.gz')
OUT = os.path.dirname(PNG); D = '/tmp/sekil_v2'; os.makedirs(D, exist_ok=True)
tarfile.open(TAR).extractall('/tmp', filter='data') if hasattr(tarfile, 'data_filter') else tarfile.open(TAR).extractall('/tmp')
INK, MUTED = '#1a1a1a', '#6b6a66'
C_FE, C_BIT, C_O, C_BI, C_BOND = '#d2bd9b', '#8c8ce1', '#dc3228', '#3c3c3c', '#00ff80'     # VESTA (bag rengi SBOND 0 255 128)
A_FE, A_BIT = '#b57100', '#4646e6'      # VESTA atom renkleri: Fe 181 113 0, Bi_tet (Po) 70 70 230
SC = {'A': '#1baf7a', 'B': '#eb6834', 'C': '#eda100', 'Cp': '#cc79a7', 'D1': '#56b4e9', 'D2': '#0072b2'}
plt.rcParams.update({'font.size': 9, 'axes.titlesize': 9, 'legend.fontsize': 8, 'savefig.dpi': 600, 'legend.frameon': False})
fig = plt.figure(figsize=(7.2, 6.3))

# ---- (a) VESTA goruntusu (bos kenarlar kirpilir) ----
im = plt.imread(PNG)[..., :3]; m = np.where((im < 0.98).any(2)); im = im[m[0].min():m[0].max() + 1, m[1].min():m[1].max() + 1]
ax = fig.add_axes([0.0, 0.43, 0.56, 0.54]); ax.imshow(im); ax.set_axis_off()
fig.text(0.005, 0.965, 'a', fontweight='bold', fontsize=10)
P = np.array([[0.900419, 0.428197, 0.076780], [-0.160510, 0.162968, 0.973487]])   # VESTA SCENE satir 1-2: ekran x, y <- a, b, c
tx = ax.inset_axes([0.0, 0.0, 0.15, 0.15]); tx.set_aspect('equal'); tx.set_xlim(-0.25, 1.25); tx.set_ylim(-0.25, 1.25); tx.set_axis_off()
for k, (lab, col) in enumerate((('a', '#d62728'), ('b', '#2ca02c'), ('c', '#1f4fd6'))):
    tx.annotate('', xy=tuple(0.8 * P[:, k]), xytext=(0, 0), arrowprops=dict(arrowstyle='-|>', color=col, lw=1.2, mutation_scale=7))
    tx.text(*(1.02 * P[:, k] + np.array([0.06, 0.0])), lab, color=col, fontsize=8, fontstyle='italic', ha='center', va='center')
dot = lambda c: Line2D([], [], marker='o', ls='', ms=4.5, mfc=c, mec='k', mew=0.3)
H = [(Patch(fc=C_FE, ec='#8a7a60', lw=0.5), dot(A_FE)), (Patch(fc=C_BIT, ec='#5050a0', lw=0.5), dot(A_BIT)),
     Line2D([], [], marker='o', ls='', ms=7, mfc=C_BI, mec=C_BI, label=r'framework Bi$^{3+}$'),
     Line2D([], [], marker='o', ls='', ms=5, mfc=C_O, mec=C_O, label='O'), Line2D([], [], color=C_BOND, lw=2, label='M–O bond')]
LB = [r'FeO$_4$ tetrahedron (Fe)', r'Bi$_{\rm tet}$O$_4$ tetrahedron (Bi$_{\rm tet}$)', r'framework Bi$^{3+}$', 'O', 'M–O bond']
fig.legend(H, LB, handler_map={tuple: HandlerTuple(ndivide=None)}, loc='upper left', bbox_to_anchor=(0.02, 0.43), ncol=3, columnspacing=1.0, handlelength=1.4, fontsize=7.5)

# ---- (b) [111] govde kosegeni: Fe (0) - Bi_tet (1/2) - Fe (1); 4e oksijenleri eksen uzerinde, 12j'ler eksen disinda ----
a = 10.3625; L = a * np.sqrt(3); bx = fig.add_axes([0.60, 0.36, 0.39, 0.61]); bx.set_axis_off()
bx.set_xlim(-6.4, 6.4); bx.set_ylim(-1.2, L + 2.4); bx.set_aspect('equal')
bx.plot([0, 0], [-0.6, L + 0.6], color=MUTED, lw=0.8, ls=(0, (4, 3)), zorder=0)
bx.annotate('', xy=(-5.2, L - 1.0), xytext=(-5.2, L - 3.0), arrowprops=dict(arrowstyle='-|>', color=MUTED, lw=0.9))
bx.text(-4.85, L - 2.0, '[111]', color=MUTED, fontsize=8, va='center')
def tet(z0, r, c, ec):                                  # tetrahedron yandan: tepe +[111] uzerinde, taban -r/3'te
    h, w = r / 3, r * np.sqrt(8) / 3
    bx.add_patch(Polygon([[0, z0 + r], [-w, z0 - h], [w, z0 - h]], closed=True, fc=c, ec=ec, lw=0.6, alpha=0.85, zorder=1))
    for x in (-w, w): bx.add_patch(Circle((x, z0 - h), 0.32, fc=C_O, ec='none', zorder=3))
for z0 in (0, L): tet(z0, 1.933, C_FE, '#8a7a60')
tet(L / 2, 2.044, C_BIT, '#5050a0')
for z0, c, lab in ((0, A_FE, 'Fe'), (L, A_FE, 'Fe'), (L / 2, A_BIT, r'Bi$_{\rm tet}$')):
    bx.add_patch(Circle((0, z0), 0.55, fc=c, ec=INK, lw=0.6, zorder=4))
    bx.text(-2.15, z0, lab, ha='right', va='center', fontsize=8)
S4 = [('A', 0.10771, 'Fe–O 1.93 Å'), ('D2', 0.31432, r'Bi$_{\rm tet}$···O 3.33 Å'), ('B', 0.61386, r'Bi$_{\rm tet}$–O 2.04 Å'), ('D1', 0.80893, 'Fe···O 3.43 Å')]
for s, x, txt in S4:
    z = x * L; bx.add_patch(Circle((0, z), 0.32, fc=C_O, ec='none', zorder=5))
    bx.add_patch(Circle((0, z), 0.62, fc='none', ec=SC[s], lw=1.6, zorder=6))
    bx.text(0.95, z, s, color=SC[s], fontweight='bold', va='center', fontsize=9)
    bx.text(2.3, z, txt, color=INK, va='center', fontsize=8)
for k, (s, nm) in enumerate((('C', 'C'), ('Cp', 'C′'))):
    yy = 4.6 - 1.15 * k
    bx.add_patch(Circle((-5.6, yy), 0.30, fc=C_O, ec='none', zorder=5)); bx.add_patch(Circle((-5.6, yy), 0.45, fc='none', ec=SC[s], lw=1.5, zorder=6))
    bx.text(-4.9, yy, nm, color=SC[s], fontweight='bold', va='center', fontsize=9)
bx.text(-7.8, 2.6, 'framework O(1), 12j,\nnot on this axis', fontsize=8, color=INK, va='top')
fig.text(0.585, 0.965, 'b', fontweight='bold', fontsize=10)

# ---- (c) Bi_tet cevreleri (dusey [111]; bakis [1-10]'dan [111] etrafinda 20 derece) ----
def oku(f):
    Lx = open(f).read().split('\n'); i = Lx.index('PRIMCOORD'); aa = float(Lx[i - 3].split()[0]); n = int(Lx[i + 1].split()[0])
    W = np.array([l.split() for l in Lx[i + 2:i + 2 + n]], float); Z, R = W[:, 0].astype(int), W[:, 1:4]
    t = min(np.where(Z == 83)[0], key=lambda k: np.linalg.norm((R[k] / aa) % 1.0 - 0.5)); return aa, Z, R, t
mi = lambda d, aa: d - np.round(d / aa) * aa
eu, e1, e2 = np.ones(3) / np.sqrt(3), np.array([1, 1, -2]) / np.sqrt(6), np.array([1, -1, 0]) / np.sqrt(2)
th = np.radians(20); ev, ew = np.cos(th) * e1 + np.sin(th) * e2, -np.sin(th) * e1 + np.cos(th) * e2
LAB = [('Saf', r'Bi$_{25}$FeO$_{40}$'), ('B', 'vacancy at B'), ('A', 'vacancy at A'), ('C', 'vacancy at C')]
fig.text(0.005, 0.322, 'c', fontweight='bold', fontsize=10)
for j, (fx, ttl) in enumerate(LAB):
    aa, Z, R, t = oku(f'{D}/{fx}_relax.xsf'); cx = fig.add_axes([0.02 + 0.245 * j, 0.0, 0.225, 0.30])
    d = mi(R[Z == 8] - R[t], aa); r = np.linalg.norm(d, axis=1); k = np.argsort(r); d, r = d[k], r[k]; nb = r <= 2.75
    for v, rr in zip(d[nb], r[nb]):
        cx.plot([0, v @ ev], [0, v @ eu], color=INK, lw=1.2, ls='-' if rr <= 2.3 else (0, (3, 2)), zorder=1)
        cx.add_patch(Circle((v @ ev, v @ eu), 0.26 * (1 + 0.15 * (v @ ew) / 2.75), fc=C_O, ec='#7a1a14', lw=0.5, zorder=3))
    cx.add_patch(Circle((0, 0), 0.36, fc=A_BIT, ec=INK, lw=0.6, zorder=4))
    c0 = mi(np.full(3, aa / 2) - R[t], aa)                      # ideal 1b konumu
    if np.linalg.norm(c0) > 0.05: cx.plot(c0 @ ev, c0 @ eu, '+', color='white', ms=8, mew=1.4, zorder=5, path_effects=[pe.withStroke(linewidth=2.6, foreground=INK)])
    vb = mi((np.full(3, 0.61386) - 0.5) * aa + c0, aa)          # B sitesi
    if np.min(np.linalg.norm(d - vb, axis=1)) > 0.8:
        cx.add_patch(Circle((vb @ ev, vb @ eu), 0.40, fc='none', ec=SC['B'], lw=1.5, zorder=3))
    gr = []
    for rr in r[nb]:
        if gr and abs(rr - gr[-1][0]) < 0.006: gr[-1][1] += 1
        else: gr.append([rr, 1])
    cx.text(0.5, -0.02, 'Bi–O: ' + ', '.join(('%d×%.2f' % (mm, x) if mm > 1 else '%.2f' % x) for x, mm in gr), transform=cx.transAxes,
            fontsize=8, color=INK, ha='center', va='top')
    print(f'{fx}: Bi-O ' + ', '.join(f'{x:.3f}' for x in r[nb]) + f' | Bi_tet kaymasi {np.linalg.norm(c0):.3f} A')
    cx.set_title(ttl, pad=2); cx.set(xlim=(-2.9, 2.9), ylim=(-2.5, 3.1), aspect='equal'); cx.set_xticks([]); cx.set_yticks([])
    for sp in cx.spines.values(): sp.set_visible(True); sp.set_color('#d8d7d2')     # kutu: onceki hucrelerin rcParams ayari (ust/sag cerceve kapali) etkilemesin
    if j == 0: cx.plot([1.6, 2.6], [-2.2, -2.2], color=INK, lw=1.5); cx.text(2.1, -2.05, '1 Å', ha='center', va='bottom', fontsize=8)
fig.savefig(f'{OUT}/Fig1_rev1.png', bbox_inches='tight')
fig.savefig(f'{OUT}/Fig1_rev1.tif', dpi=600, bbox_inches='tight', pil_kwargs={'compression': 'tiff_lzw'}); plt.show()
