#!/usr/bin/env python3
# pd_uret.py : PseudoDojo Bi saglamlik testi - safrel.in sablonundan pdS (66 at) ve pdB (65 at) scf + pp.x ELF girdileri.
# Calistir: cd /arf/scratch/nparan/Bi25FeO39 && python3 99_analiz/pd_uret.py
import re
T = open('03_saf_relax/safrel.in').read().splitlines()
E = open('03_saf_relax/saf_elf.in').read()
def yap(ad, pos, nat):
    P = [l.rstrip('\n') for l in open(pos) if l.split() and l.split()[0] in ('Fe', 'Bi', 'O')]
    assert len(P) == nat, (pos, len(P))
    out, i = [], 0
    while i < len(T):
        l = T[i]; s = l.strip().upper()
        if s.startswith('&IONS'):
            while T[i].strip() != '/': i += 1
            i += 1; continue
        if s.startswith('ATOMIC_POSITIONS'):
            out += [l] + P; i += 1
            while not T[i].strip().upper().startswith('K_POINTS'): i += 1
            continue
        l = re.sub(r"calculation\s*=\s*'relax'", "calculation  = 'scf'", l)
        l = re.sub(r"prefix\s*=\s*'safrel'", "prefix       = '%s'" % ad, l)
        l = re.sub(r"outdir\s*=\s*'[^']*'", "outdir       = './out_%s'" % ad, l)
        l = re.sub(r"nat\s*=\s*66\b", "nat         = %d" % nat, l)
        out.append(l.replace('Bi_ONCV_PBE-1.0.upf', 'Bi_PD.upf')); i += 1
    S = '\n'.join(out) + '\n'
    for k in ["'scf'", "'%s'" % ad, 'Bi_PD.upf', 'nat         = %d' % nat, 'K_POINTS']:
        assert k in S, k
    assert '&IONS' not in S.upper() and 'ONCV_PBE-1.0.upf\n' in S.replace('Bi_PD', 'X')
    open('10_pdtest/%s.in' % ad, 'w').write(S)
    e = re.sub(r"outdir\s*=\s*'[^']*'", "outdir='./out_%s'" % ad, E).replace('safrel', ad).replace('saf_elf', ad + '_elf')
    assert 'plot_num' in e and ad + '_elf.cube' in e
    open('10_pdtest/%s_elf.in' % ad, 'w').write(e)
    print('%s: %d atom, scf + elf girdisi yazildi' % (ad, nat))
yap('pdS', '08_paw_U/posSaf_relax.pos', 66)
yap('pdB', '08_paw_U/posB_relax.pos', 65)
