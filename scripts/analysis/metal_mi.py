import sys, glob, xml.etree.ElementTree as ET
Ha = 27.211386
for t in sys.argv[1:]:
    x = glob.glob(f"out_{t}/{t}.save/data-file-schema.xml")
    if not x: print(f"{t}: XML YOK"); continue
    r = ET.parse(x[0]).getroot()
    ef = r.find('.//fermi_energy')
    ef = float(ef.text)*Ha if ef is not None else float('nan')
    nel = float(r.find('.//nelec').text)
    KS = list(r.iter('ks_energies'))
    kes = 0; toplam_kismi = 0.0; sinir = []
    for ks in KS:
        e = [float(v)*Ha for v in ks.find('eigenvalues').text.split()]
        f = [float(v)    for v in ks.find('occupations').text.split()]
        kismi = [(a,b) for a,b in zip(e,f) if 0.01 < b < 0.99]
        if kismi: kes += 1
        toplam_kismi += sum(b for a,b in kismi)
        dolu = [a for a,b in zip(e,f) if b > 0.99]
        bos  = [a for a,b in zip(e,f) if b < 0.01]
        if dolu and bos: sinir.append((max(dolu), min(bos)))
    hakiki = min(b for a,b in sinir) - max(a for a,b in sinir) if sinir else float('nan')
    print(f"\n===== {t} =====")
    print(f"  nelec = {nel:.0f}   E_F = {ef:.4f} eV   k-nokta(spin dahil) = {len(KS)}")
    print(f"  E_F'yi kesen (kismi dolu bandi olan) k sayisi : {kes} / {len(KS)}")
    print(f"  kismi isgallerin toplami (~delik/elektron)    : {toplam_kismi:.3f}")
    print(f"  HAKIKI gap (max[f>0.99] -> min[f<0.01])       : {hakiki:.4f} eV")
    print(f"  YORUM: {'METALIK / yarimetalik' if kes > 0 and hakiki < 0.05 else 'gap var gibi'}")
