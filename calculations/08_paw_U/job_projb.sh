#!/bin/bash
#SBATCH -A nparan
#SBATCH -p barbun
#SBATCH -J Bi39_projb
#SBATCH -N 1
#SBATCH -n 40
#SBATCH --time=0-02:00:00
#SBATCH -o proj_%j.out
#SBATCH -e proj_%j.err
export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0
cd /arf/scratch/nparan/Bi25FeO39/08_paw_U
for r in uS0 uB0 uA0 uC0 uS4; do
  P=$(sed -n "s/.*prefix *= *'\([^']*\)'.*/\1/p" $r.in | head -1)
  O=$(sed -n "s/.*outdir *= *'\([^']*\)'.*/\1/p" $r.in | head -1)
  if [ -z "$P" ] || [ ! -f "$O/$P.save/data-file-schema.xml" ]; then
    echo "### $r XML YOK (prefix=$P outdir=$O), ATLANDI"; continue
  fi
  mkdir -p pdos_$r
  printf "&PROJWFC\n  prefix='%s', outdir='%s'\n  ngauss=0, degauss=0.01, DeltaE=0.02, Emin=-25.0, Emax=15.0\n  filpdos='pdos_%s/%s'\n/\n" "$P" "$O" "$r" "$r" > proj_$r.in
  echo "### $r basladi $(date +%H:%M:%S)"
  mpirun projwfc.x -in proj_$r.in > proj_$r.out 2>&1
  echo "### $r JD=$(grep -c 'JOB DONE' proj_$r.out) $(date +%H:%M:%S)"
done
