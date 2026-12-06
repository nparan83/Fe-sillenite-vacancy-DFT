#!/usr/bin/env python3
# Bi25FeO40 -> Bi25FeO39 : cikarilan O sitesini ve M-tetrahedron koordinasyonunu tespit et
import re, sys, os
import numpy as np
BOHR = 0.529177210903

def _cell_from_txt(txt, alat):
    rows = re.findall(r'a\(\d\)\s*=\s*\(\s*([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s*\)', txt)
    cell = np.array(rows[:3], float) * alat if len(rows) >= 3 else None
    cps = list(re.finditer(
        r'CELL_PARAMETERS\s*\(?\s*(\w+)\s*=?\s*([\d.]*)\s*\)?\s*\n'
        r'((?:\s*[-\d.eEdD+]+\s+[-\d.eEdD+]+\s+[-\d.eEdD+]+\s*\n){3})', txt))
    if cps:
        u, val, blk = cps[-1].groups()
        c = np.array([l.split() for l in blk.strip().split('\n')], float)
        if u.startswith('alat'): c *= (float(val)*BOHR if val else alat)
        elif u.startswith('bohr'): c *= BOHR
        cell = c
    return cell

def read_struct(fn):
    txt = open(fn, errors='ignore').read()
    m = re.search(r'lattice parameter \(alat\)\s*=\s*([\d.]+)', txt)
    alat = float(m.group(1))*BOHR if m else None
    if alat is None:
        m = re.search(r'celldm\(1\)\s*=\s*([\d.eEdD+-]+)', txt)
        if m: alat = float(m.group(1).replace('d','e'))*BOHR
    if alat is None:
        m = re.search(r'^\s*A\s*=\s*([\d.]+)', txt, re.M)
        if m: alat = float(m.group(1))
    cell = _cell_from_txt(txt, alat if alat else 1.0)
    if cell is None and alat: cell = np.eye(3)*alat          # ibrav=1
    aps = list(re.finditer(
        r'ATOMIC_POSITIONS\s*\(?\s*(\w+)\s*\)?\s*\n'
        r'((?:\s*[A-Za-z]{1,3}\d*\s+[-\d.eEdD+]+\s+[-\d.eEdD+]+\s+[-\d.eEdD+]+.*\n)+)', txt))
    if not aps: raise RuntimeError('ATOMIC_POSITIONS yok: '+fn)
    u, blk = aps[-1].groups()
    sym, pos = [], []
    for l in blk.strip().split('\n'):
        p = l.split()
        if len(p) < 4: continue
        sym.append(re.sub(r'\d+$','',p[0])); pos.append([float(x.replace('d','e')) for x in p[1:4]])
    pos = np.array(pos)
    inv = np.linalg.inv(cell)
    if   u.startswith('cryst'): frac = pos
    elif u.startswith('alat'):  frac = (pos*alat) @ inv
    elif u.startswith('bohr'):  frac = (pos*BOHR) @ inv
    else:                       frac = pos @ inv
    return np.array(sym), frac % 1.0, cell

def dmat(fa, fb, cell):
    d = fa[:,None,:] - fb[None,:,:]
    d -= np.round(d)
    return np.linalg.norm(d @ cell, axis=-1)

def msite_report(sym, frac, cell, etiket):
    print('\n=== %s ===  (N=%d, %s)' % (etiket, len(sym),
          ' '.join('%s%d'%(s,(sym==s).sum()) for s in sorted(set(sym)))))
    print('    a,b,c = %.4f %.4f %.4f A' % tuple(np.linalg.norm(cell,axis=1)))
    iO = np.where(sym=='O')[0]; iFe = np.where(sym=='Fe')[0]
    if len(iFe) == 0: print('    Fe yok'); return None
    fe = iFe[0]
    # 2. M-sitesi = Fe'den (1/2,1/2,1/2) kadar oteledeki atom
    hedef = (frac[fe] + 0.5) % 1.0
    dd = dmat(hedef[None,:], frac, cell)[0]
    m2 = int(np.argmin(dd))
    print('    Fe  frac = (%.4f %.4f %.4f)' % tuple(frac[fe]))
    print('    2.M frac = (%.4f %.4f %.4f)  atom=%s #%d  (hedeften sapma %.3f A)'
          % (*frac[m2], sym[m2], m2+1, dd[m2]))
    for lbl, idx in (('Fe-tet', fe), ('M2-tet (%s)'%sym[m2], m2)):
        d = dmat(frac[idx][None,:], frac[iO], cell)[0]
        o = np.argsort(d)[:6]
        print('    %-14s M-O: %s' % (lbl, '  '.join('%.3f'%d[k] for k in o)))
        print('    %-14s koordinasyon (<2.45 A) = %d' % ('', int((d < 2.45).sum())))
    return fe, m2

print('#'*70); print('# Bi25FeO39  yapisal site tespiti'); print('#'*70)

saf_f  = next((f for f in ['Bi25FeO40_saf_vcrelax.out','pristine_vcrelax.in'] if os.path.exists(f)), None)
kus_f  = next((f for f in ['Bi25FeO39_kusurlu_relax.out','Bi25FeO39_kusurlu_relax.in'] if os.path.exists(f)), None)
kusin  = 'Bi25FeO39_kusurlu_relax.in' if os.path.exists('Bi25FeO39_kusurlu_relax.in') else None

S = {}
for tag, fn in (('SAF (relaxed)', saf_f), ('KUSURLU (relaxed)', kus_f),
                ('KUSURLU (baslangic girdisi)', kusin)):
    if not fn: print('\n!! %s icin dosya bulunamadi' % tag); continue
    try:
        S[tag] = read_struct(fn)
        msite_report(*S[tag], '%s  [%s]' % (tag, fn))
    except Exception as e:
        print('\n!! %s okunamadi (%s): %s' % (tag, fn, e))

# --- cikarilan O'yu bul: saf relaxed vs kusurlu baslangic
ref = S.get('SAF (relaxed)'); tgt = S.get('KUSURLU (baslangic girdisi)') or S.get('KUSURLU (relaxed)')
if ref and tgt:
    print('\n' + '='*70); print('CIKARILAN OKSIJEN'); print('='*70)
    sr, fr, cr = ref; st, ft, ct = tgt
    oR = np.where(sr=='O')[0]; oT = np.where(st=='O')[0]
    D = dmat(fr[oR], ft[oT], cr)
    en_yakin = D.min(axis=1)
    kayip = oR[np.argsort(-en_yakin)[:max(1, len(oR)-len(oT))]]
    feR = np.where(sr=='Fe')[0][0]
    hedef = (fr[feR]+0.5) % 1.0
    m2R = int(np.argmin(dmat(hedef[None,:], fr, cr)[0]))
    for k in kayip:
        dfe = dmat(fr[k][None,:], fr[[feR]], cr)[0,0]
        dm2 = dmat(fr[k][None,:], fr[[m2R]], cr)[0,0]
        print('  O #%d  frac=(%.4f %.4f %.4f)   eslesmeme=%.3f A' % (k+1, *fr[k], en_yakin[oR.tolist().index(k)]))
        print('        d(O-Fe)   = %.3f A' % dfe)
        print('        d(O-M2:%s) = %.3f A' % (sr[m2R], dm2))
        print('        >>> KARAR: %s' % ('Fe-TETRAHEDRONUNDAN cikarilmis' if dfe < 2.45
              else ('M2(%s)-TETRAHEDRONUNDAN cikarilmis'%sr[m2R] if dm2 < 2.65 else 'KAFES (24f) oksijeni')))
        # Wyckoff ipucu
        v = np.sort(np.abs(((fr[k]+0.5)%1.0)-0.5))
        print('        frac buyukluk sirali |x-1/2|: %.4f %.4f %.4f  (8c ise ~esit)' % tuple(v))
print('\nBitti.')
