#!/bin/bash
#SBATCH -A nparan
#SBATCH -p barbun
#SBATCH -J rev1_pdosS
#SBATCH -N 1
#SBATCH --ntasks=40
#SBATCH --time=0-06:00:00
#SBATCH -o pdosS_%j.out
#SBATCH -e pdosS_%j.err
# Saf PAW+U PDOS tamamlama: $1 = dizin (09_rev1'e gore), $2 = prefix. Ornek: sbatch job_pdosS.sh H1 uS2
module purge
module load comp/oneapi/2023 lib/hdf5/1.14.3-oneapi-2023.0 apps/espresso/7.2-oneapi-2023.0
cd $SLURM_SUBMIT_DIR/$1 || exit 1; P=$2; export OMP_NUM_THREADS=1
OD=$(grep -oP "outdir\s*=\s*'\K[^']+" $P.in); echo "dizin $PWD, prefix $P, outdir $OD"
if ! ls $OD/$P.save/wfc* >/dev/null 2>&1; then
  echo "wfc yok -> scf tekrari"
  mpirun -np $SLURM_NTASKS pw.x -nk 4 -inp $P.in > ${P}_pdos_scf.out 2> ${P}_pdos_scf.err
  grep -q 'JOB DONE' ${P}_pdos_scf.out || { echo "HATA: scf bitmedi, dosyalar korunuyor"; exit 1; }
fi
mkdir -p pdos_$P
printf "&PROJWFC\n  prefix = '$P'\n  outdir = '$OD'\n  filpdos = 'pdos_$P/$P'\n  degauss = 0.01\n  DeltaE = 0.02\n/\n" > ${P}_proj.in
mpirun -np $SLURM_NTASKS projwfc.x -nk 4 -inp ${P}_proj.in > ${P}_proj.out 2> ${P}_proj.err
if grep -q 'JOB DONE' ${P}_proj.out; then rm -f $OD/$P.save/wfc*; echo "$P tamam, wfc silindi"
else echo "HATA: projwfc bitmedi, wfc korunuyor"; fi
