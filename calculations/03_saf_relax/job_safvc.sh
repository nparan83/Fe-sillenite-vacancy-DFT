#!/bin/bash
#SBATCH -J Bi40_safvc
#SBATCH -p hamsi
#SBATCH -A nparan
#SBATCH -N 1
#SBATCH -n 56
#SBATCH --time=3-00:00:00
#SBATCH --output=safvc_%j.out
#SBATCH --error=safvc_%j.err

export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0

cd $SLURM_SUBMIT_DIR
echo "### safvc1 basladi $(date)"
mpirun pw.x -in safvc1.in > safvc1.out 2>&1
echo "###  JOB_DONE:$(grep -c 'JOB DONE' safvc1.out) bfgs:$(grep -c 'bfgs converged' safvc1.out) M:$(grep 'total magnetization' safvc1.out|tail -1|awk '{print $4}')"

# --- 2. asama: 1. asamanin cikti hucresi + koordinatlariyla yeniden ---
python3 - << 'PY'
import re
t=open('safvc1.out',errors='ignore').read()
cell=re.findall(r'CELL_PARAMETERS \(alat=\s*([\d.]+)\)\n((?:\s*[-\d.]+\s+[-\d.]+\s+[-\d.]+\n){3})',t)
pos =re.findall(r'ATOMIC_POSITIONS \(crystal\)\n((?:\s*\w+\s+[-\d.]+\s+[-\d.]+\s+[-\d.]+\n)+)',t)
alat=float(cell[-1][0]); v=[[float(x) for x in l.split()] for l in cell[-1][1].strip().split('\n')]
import math
a_new = alat*math.sqrt(sum(x*x for x in v[0]))     # kubik: ilk vektorun boyu
open('celldm_yeni.txt','w').write(f"{a_new:.8f}\n")
open('posSaf_son.pos','w').write(''.join('  '+' '.join(l.split())+'\n' for l in pos[-1].strip().split('\n')))
print("yeni celldm(1) =",round(a_new,8))
PY

A2=$(cat celldm_yeni.txt)
sed -e "s/^\( *prefix *=\).*/\1 'safvc2'/" \
    -e "s|^\( *outdir *=\).*|\1 './out_safvc2'|" \
    -e "s/^\( *celldm(1) *=\).*/\1 ${A2}/" safvc1.in > tmp.in
awk '/^ATOMIC_POSITIONS/{print; while((getline l < "posSaf_son.pos")>0) print l; s=1; next}
     /^K_POINTS/{s=0} !s' tmp.in > safvc2.in
rm -f tmp.in
echo "### safvc2 basladi $(date)  celldm=$A2"
mpirun pw.x -in safvc2.in > safvc2.out 2>&1
echo "###  JOB_DONE:$(grep -c 'JOB DONE' safvc2.out) bfgs:$(grep -c 'bfgs converged' safvc2.out) M:$(grep 'total magnetization' safvc2.out|tail -1|awk '{print $4}')"
echo "### BITTI $(date)"
