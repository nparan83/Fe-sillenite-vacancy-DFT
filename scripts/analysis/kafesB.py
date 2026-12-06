import numpy as np
A = 19.58225862*0.529177210903; s = 10.184/A
def mi(d): return d - np.round(d)
el, x = [], []
for l in open('../08_paw_U/posB_relax.pos'):
    t = l.split()
    if len(t) >= 4 and t[0][0].isalpha(): el.append(t[0]); x.append([float(v) for v in t[1:4]])
el = np.array(el); x = np.array(x); O = x[el == 'O']
bt = np.argmin([np.linalg.norm(mi(p-.5)) if e == 'Bi' else 9 for e, p in zip(el, x)])
st = {}
for i in np.where(el == 'Bi')[0]:
    if i == bt: continue
    d = np.sort(np.linalg.norm(mi(O-x[i])*A, axis=1)); k = tuple(np.round(d[d < 2.75], 2))
    st[k] = st.get(k, 0) + 1
print('Radaev (Bi,Fe): 2.068 2.220 2.243 2.574 2.623')
for k, n in sorted(st.items()): print('%2d x' % n, ' '.join('%.2f' % (q*s) for q in k), '(olcekli)')
