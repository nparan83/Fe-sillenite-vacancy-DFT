#!/bin/bash
#SBATCH -A nparan
#SBATCH -p barbun
#SBATCH -J rev1_H4
#SBATCH -N 1
#SBATCH --ntasks=40
#SBATCH --time=0-12:00:00
#SBATCH -o h4_%j.out
#SBATCH -e h4_%j.err
# H4: PAW nscf (nosym, 2x2x2 tam ag, nbnd 460) + LOBSTER 6.0.0 pCOHP; yapi = $1 (sbatch ../job_h4.sh B). Tahmin 1-3 sa x 40.
module purge
module load comp/oneapi/2023 lib/hdf5/1.14.3-oneapi-2023.0 apps/espresso/7.2-oneapi-2023.0
cd $SLURM_SUBMIT_DIR/$1
export OMP_NUM_THREADS=1
mpirun -np $SLURM_NTASKS pw.x -nk 4 -inp $1.scf.in > $1.nscf.out 2> $1.nscf.err
if ! grep -q 'JOB DONE' $1.nscf.out; then echo "HATA: nscf bitmedi, dosyalar korunuyor"; exit 1; fi
export OMP_NUM_THREADS=$SLURM_NTASKS
~/lobster/lobster-6.0.0 > lobster.log 2>&1
if [ -s ICOHPLIST.lobster ] && grep -qi 'finished' lobsterout; then rm -f out/*.save/wfc* out/*.wfc*; echo "$1 tamam, wfc silindi"
else echo "HATA: LOBSTER, wfc korunuyor (lobsterout'a bak)"; fi
