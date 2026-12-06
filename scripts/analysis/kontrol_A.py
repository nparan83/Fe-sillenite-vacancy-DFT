import numpy as np
A = 19.58225862*0.529177210903; u = np.ones(3)/np.sqrt(3)
def mi(d): return d - np.round(d)
def oku(f):
    el, x = [], []
    for l in open(f):
        t = l.split()
        if len(t) >= 4 and t[0][0].isalpha():
            el.append(t[0]); x.append([float(v) for v in t[1:4]])
    return np.array(el), np.array(x)
P = '../08_paw_U/'
es, xs = oku(P+'posSaf_relax.pos'); ea, xa = oku(P+'posA_relax.pos')
fs = xs[es == 'Fe'][0]; fa = xa[ea == 'Fe'][0]
print('Fe saf', fs.round(5), ' Fe A', fa.round(5), ' kayma.[111] = %+.3f A' % (mi(fa-fs)*A @ u))
os_ = xs[es == 'O']
for i in np.where(ea == 'O')[0]:
    v = mi(xa[i]-fa)*A; d = np.linalg.norm(v)
    if d < 2.6:
        ds = np.linalg.norm(mi(os_-xa[i])*A, axis=1); j = ds.argmin()
        r0 = np.linalg.norm(mi(os_[j]-fs)*A)
        print(' O%-3d d(Fe-O)=%.3f cos[111]=%+.2f | saftaki karsiligi d(Fe-O)_saf=%.3f, O yer degistirme=%.3f A'
              % (i+1, d, v@u/d, r0, ds[j]))
print('-- saf: kafes Bi koordinasyonlari (<3.2 A), benzersiz')
bt = np.argmin([np.linalg.norm(mi(x-.5)) if e == 'Bi' else 9 for e, x in zip(es, xs)])
st = set()
for i in np.where(es == 'Bi')[0]:
    if i == bt: continue
    d = np.sort(np.linalg.norm(mi(os_-xs[i])*A, axis=1)); st.add(tuple(np.round(d[d < 3.2], 3)))
for s in sorted(st): print(' ', ' '.join('%.3f' % q for q in s))
