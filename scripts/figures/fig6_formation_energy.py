# ==== Makale A - Sekil 6 (rev1; gonderimde Sekil 5): O bosluk olusum enerjisi vs mu_O, A, B, C ====
# Sayilar: 99_analiz/eform.py (O-rich E_form, eV; mu_O araligi 1.861 eV; Bi2O3 ile kalibre B -0.089 eV) = Tablo 6. 600 dpi TIF.
import glob, os, numpy as np, matplotlib.pyplot as plt
try:
    from google.colab import drive; drive.mount('/content/drive'); R0 = '/content/drive/MyDrive'
except ImportError: R0 = os.environ.get('YEREL', '.')
g = lambda pat: (glob.glob(f'{R0}/Research/DFT/Bi25FeO39/{pat}') or glob.glob(f'{R0}/**/{os.path.basename(pat)}', recursive=True))[0]
OUT = os.path.dirname(g('Sillenit_A/JSSC/Rev1/Sekiller/Bi25FeO40_relaxed_VESTA_v2.png'))
INK, MUTED = '#1a1a1a', '#6b6a66'
COL = {'B': '#eb6834', 'A': '#1baf7a', 'C': '#eda100'}; LS = {'B': '-', 'A': '--', 'C': ':'}
LAB = {'B': 'vacancy at B', 'A': 'vacancy at A', 'C': 'vacancy at C'}
plt.rcParams.update({'font.size': 10, 'axes.titlesize': 10, 'savefig.dpi': 600, 'axes.spines.top': False, 'axes.spines.right': False})
EF0 = {'B': -0.0428, 'A': 0.5927, 'C': 0.7790}; RNG, BCAL = 1.861, -0.089
mu = np.array([-RNG, 0.0])
fig, ax = plt.subplots(figsize=(3.4, 2.7))
ax.axhline(0, color=MUTED, lw=0.8)
for n in ('B', 'A', 'C'):
    ax.plot(mu, EF0[n] + mu, color=COL[n], ls=LS[n], lw=1.8)
    ax.text(0.05, EF0[n] - (0.12 if n == 'B' else 0.0), LAB[n], color=INK, fontsize=9, va='center')
    print(f'{n}: O-rich {EF0[n]:+.2f}  O-poor {EF0[n] - RNG:+.2f} eV')
ax.plot(0, BCAL, 'o', mfc='white', mec=COL['B'], ms=6, mew=1.5)
ax.set(xlim=(-RNG, 0.75), xlabel=r'$\Delta\mu_{\rm O}$ (eV)', ylabel=r'$E_{\rm form}$ (eV)')
ax.text(-RNG, 1.01, 'O-poor', transform=ax.get_xaxis_transform(), fontsize=9, color=MUTED, ha='left', va='bottom')
ax.text(0, 1.01, 'O-rich', transform=ax.get_xaxis_transform(), fontsize=9, color=MUTED, ha='center', va='bottom')
fig.savefig(f'{OUT}/Fig6_rev1.png', bbox_inches='tight')
fig.savefig(f'{OUT}/Fig6_rev1.tif', dpi=600, bbox_inches='tight', pil_kwargs={'compression': 'tiff_lzw'}); plt.show()