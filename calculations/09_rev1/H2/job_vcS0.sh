#!/bin/bash
#SBATCH -A nparan
#SBATCH -p barbun
#SBATCH -J rev1_vcS0
#SBATCH -N 1
#SBATCH --ntasks=40
#SBATCH --time=2-00:00:00
#SBATCH -o vcS0_%j.out
#SBATCH -e vcS0_%j.err
# H2: PAW vc-relax, B konfigurasyonu, U = $1 eV (sbatch ../job_h2.sh 4). Tahmin 4-12 sa x 40 = 160-480 c-saat/koşum.
module purge
module load comp/oneapi/2023 lib/hdf5/1.14.3-oneapi-2023.0 apps/espresso/7.2-oneapi-2023.0
export OMP_NUM_THREADS=1
cd $SLURM_SUBMIT_DIR
p=vcS0
mpirun -np $SLURM_NTASKS pw.x -nk 4 -inp $p.in > $p.out 2> $p.err
if grep -q 'JOB DONE' $p.out && grep -q 'End final coordinates' $p.out; then
  mkdir -p pdos_$p
  mpirun -np $SLURM_NTASKS projwfc.x -nk 4 -inp ${p}_proj.in > ${p}_proj.out 2> ${p}_proj.err
  if grep -q 'JOB DONE' ${p}_proj.out; then rm -f out_$p/$p.save/wfc* out_$p/$p.wfc*; echo "$p tamam, wfc silindi"
  else echo "HATA: projwfc, wfc korunuyor"; fi
else
  echo "HATA/ZAMAN ASIMI: $p bitmedi, yeniden baslatma dosyalari korunuyor"
fi
