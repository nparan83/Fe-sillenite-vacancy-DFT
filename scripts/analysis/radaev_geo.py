import sys, numpy as np
A = 19.58225862*0.529177210903; AX = 10.184; s = AX/A
u = np.ones(3)/np.sqrt(3); H = np.full(3, .5)
def mi(d): return d - np.round(d)
def oku(f):
    el, x = [], []
    for l in open(f):
        t = l.split()
        if len(t) >= 4 and t[0][0].isalpha():
            el.append(t[0]); x.append([float(v) for v in t[1:4]])
    return np.array(el), np.array(x)
def kom(x, el, c, rc):
    oi = np.where(el == 'O')[0]
    v = np.array([mi(x[i]-c)*A for i in oi]); d = np.linalg.norm(v, axis=1)
    k = np.argsort(d); k = k[d[k] < rc]
    return v[k], d[k]
print('Radaev1991: kayma +0.318 | Bi-O 3x2.018 | O-Bi-O 99.7 | h 0.948 | Fe-O 1.890')
print('(a_PBE=%.4f, a_exp=%.3f, olcek=%.4f)' % (A, AX, s))
for f in sys.argv[1:]:
    el, x = oku(f)
    fe = x[el == 'Fe'][0]
    bi_i = np.where(el == 'Bi')[0]
    bi = x[bi_i[np.argmin([np.linalg.norm(mi(x[i]-H)) for i in bi_i])]]
    print('== %s nat=%d Bi_tet=%s' % (f, len(el), np.round(bi, 5)))
    d1 = mi(bi-H)*A; d2 = mi(bi-fe-H)*A
    print('  kayma: |d|=%.3f  d.[111]=%+.3f (ref 1/2) | %+.3f (ref Fe+1/2) A' % (np.linalg.norm(d1), d1@u, d2@u))
    v, d = kom(x, el, bi, 3.2)
    print('  Bi-O<3.2 :', ' '.join('%.3f' % q for q in d))
    n = (d < 2.6).sum(); vv = v[:n]
    if n >= 3:
        a = [np.degrees(np.arccos(vv[i]@vv[j]/d[i]/d[j])) for i in range(n) for j in range(i+1, n)]
        print('  KN=%d  <Bi-O>=%.3f (x%.4f -> %.3f)  O-Bi-O: %s' % (n, d[:n].mean(), s, d[:n].mean()*s, ' '.join('%.1f' % q for q in a)))
    if n == 3:
        nn = np.cross(vv[1]-vv[0], vv[2]-vv[0]); h = abs(vv[0]@nn)/np.linalg.norm(nn)
        print('  h(Bi-O3 duzlem)=%.3f (x olcek %.3f)  kayma x olcek=%+.3f' % (h, h*s, d1@u*s))
    v, d = kom(x, el, fe, 2.3)
    print('  Fe-O:', ' '.join('%.3f' % q for q in d), ' ort %.3f (x olcek %.3f)' % (d.mean(), d.mean()*s))
