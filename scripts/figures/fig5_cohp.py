# ==== Makale A - Sekil 5  (rev1): Bi_tet–O pCOHP, LOBSTER 6.0.0 (PAW, U = 0, nscf nosym 2x2x2). Veri: PaperA_rev1_H4.tar.gz (Drive SillenitA/JSSC/Rev1)
import glob, os, re, tarfile, numpy as np, matplotlib.pyplot as plt
try:
    from google.colab import drive; drive.mount('/content/drive'); R = '/content/drive/MyDrive'
except ImportError: R = os.environ.get('YEREL', '.')
T = (glob.glob(f'{R}/Research/DFT/Bi25FeO39/Sillenit_A/JSSC/Rev1/PaperA_rev1_H4.tar.gz') or glob.glob(f'{R}/**/PaperA_rev1_H4.tar.gz', recursive=True))[0]
D = '/tmp/h4'; os.makedirs(D, exist_ok=True); tarfile.open(T).extractall(D, filter='data') if hasattr(tarfile, 'data_filter') else tarfile.open(T).extractall(D); OUT = os.path.join(os.path.dirname(T), 'Sekiller'); os.makedirs(OUT, exist_ok=True)
def oku(f, tet='Bi26'):
    L = open(f).read().splitlines(); p = L[1].split(); n, ns, ne = int(p[0]), int(p[1]), int(p[2])
    A = np.array([r.split() for r in L[2 + n:2 + n + ne]], float); assert A.shape == (ne, 1 + 2 * n * ns), A.shape
    G, gor = {}, set()
    for k, lab in enumerate(L[3:2 + n], start=1):
        m = re.match(r'No\.\d+:([A-Za-z]+\d+)(?:\[([^\]]+)\])?->([A-Za-z]+\d+)(?:\[([^\]]+)\])?\(([\d.]+)', lab)
        if m is None: print('### etiket okunamadi:', lab); continue
        a1, o1, a2, o2, d = m.groups()
        if a1 != tet or not a2.startswith('O') or float(d) > 2.7 or (a1, o1, a2, o2, d[:6]) in gor: continue
        gor.add((a1, o1, a2, o2, d[:6])); g = 'top' if o1 is None and o2 is None else (o1[:2] if o1 else None)
        if g is None: continue
        c = [1 + s * 2 * n + 2 * k for s in range(ns)]
        G[g] = G.get(g, 0) + sum(np.c_[A[:, i], A[:, i + 1]] for i in c)
    return A[:, 0], G                                     # G[g][:,0] = pCOHP, [:,1] = IpCOHP (spin toplami)
YAP = [('saf', r'Bi$_{25}$FeO$_{40}$'), ('B', 'vacancy at B'), ('A', 'vacancy at A'), ('C', 'vacancy at C')]
RENK = {'6s': '#d55e00', '6p': '#0072b2', 'top': '#9a9893', '5d': '#009e73'}; AD = {'6s': r'Bi$_{\rm tet}$ 6s–O', '6p': r'Bi$_{\rm tet}$ 6p–O', 'top': 'all orbitals', '5d': r'Bi$_{\rm tet}$ 5d–O'}
plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'axes.titlesize': 9, 'legend.fontsize': 9, 'xtick.labelsize': 9, 'ytick.labelsize': 9,
                     'axes.spines.top': False, 'axes.spines.right': False, 'savefig.dpi': 600, 'pdf.fonttype': 42, 'legend.frameon': False})
fig, ax = plt.subplots(1, 4, figsize=(7.2, 3.0), sharey=True, sharex=True, gridspec_kw={'wspace': 0.08})
trap = getattr(np, 'trapezoid', None) or np.trapz
for i, (a, (s, t)) in enumerate(zip(ax, YAP)):
    E, G = oku(f'{D}/{s}/COHPCAR.lobster'); a.axhspan(0, 3, color='#ececec', lw=0, zorder=0); a.axvline(0, color='k', lw=0.5)
    for g in ('top', '6s', '6p', '5d'):
        if g in G: a.plot(-G[g][:, 0], E, color=RENK[g], lw=0.6 if g == 'top' else 1.1, label=AD[g], zorder=1 if g == 'top' else 2)
    a.set_title(r'$\mathbf{%s}$   %s' % ('abcd'[i], t), loc='left', pad=4)
    W = lambda g, lo, hi, sg: trap(np.maximum(sg * G[g][:, 0], 0)[(E >= lo) & (E <= hi)], E[(E >= lo) & (E <= hi)])   # sg=+1 antibag, -1 bag
    print(s, ' | '.join(f"{g}: ICOHP(E_F) {np.interp(0, E, G[g][:, 1]):+.3f} eV, [-3,0] antibag {W(g, -3, 0, 1):.3f} bag {W(g, -3, 0, -1):.3f}, [0,+3] antibag {W(g, 0, 3, 1):.3f}" for g in ('6s', '6p', '5d', 'top') if g in G))
ax[0].set_ylabel(r'$E - E_{\rm F}$ (eV)'); ax[0].set_ylim(-12, 3); ax[0].text(0.97, 0.985, 'empty', transform=ax[0].transAxes, ha='right', va='top', fontsize=8, color='#6b6a66')
fig.legend(*ax[0].get_legend_handles_labels(), loc='upper center', ncol=4, bbox_to_anchor=(0.5, 1.08), handlelength=1.6)
fig.supxlabel(r'$-$pCOHP, summed over Bi$_{\rm tet}$–O bonds and both spins   (← antibonding | bonding →)', fontsize=9, y=-0.04)
fig.savefig(f'{OUT}/Fig_COHP_rev1.png', bbox_inches='tight')
fig.savefig(f'{OUT}/Fig_COHP_rev1.tif', dpi=600, bbox_inches='tight', pil_kwargs={'compression': 'tiff_lzw'}); plt.show()