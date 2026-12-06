#!/bin/bash
#SBATCH -A nparan
#SBATCH -p barbun
#SBATCH -J rev1_H3
#SBATCH -N 1
#SBATCH --ntasks=40
#SBATCH --time=3-00:00:00
#SBATCH -o h3_%j.out
#SBATCH -e h3_%j.err
# H3: ONCV relax (sabit hucre) + ELF, site = $1 (sbatch ../job_h3.sh siteD1). Tahmin 3-37 sa x 40 = 120-1500 c-saat/koşum.
module purge
module load comp/oneapi/2023 lib/hdf5/1.14.3-oneapi-2023.0 apps/espresso/7.2-oneapi-2023.0
export OMP_NUM_THREADS=1
cd $SLURM_SUBMIT_DIR
p=$1
mpirun -np $SLURM_NTASKS pw.x -nk 4 -inp $p.in > $p.out 2> $p.err
if grep -q 'JOB DONE' $p.out && grep -q 'End final coordinates' $p.out; then
  mpirun -np $SLURM_NTASKS pp.x -inp ${p}_elf.in > ${p}_elf.out 2> ${p}_elf.err
  if grep -q 'JOB DONE' ${p}_elf.out && [ -s ${p}_elf.cube ]; then rm -f out_$p/$p.save/wfc* out_$p/$p.wfc*; echo "$p tamam, wfc silindi"
  else echo "HATA: pp.x ELF, wfc korunuyor"; fi
else
  echo "HATA/ZAMAN ASIMI: $p bitmedi, yeniden baslatma dosyalari korunuyor"
fi
