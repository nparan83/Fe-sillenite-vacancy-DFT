#!/bin/bash
#SBATCH -A nparan
#SBATCH -p barbun
#SBATCH -J Bi39_U6
#SBATCH -N 1
#SBATCH -n 40
#SBATCH --time=0-04:00:00
#SBATCH -o U6_%j.out
#SBATCH -e U6_%j.err
export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0
cd /arf/scratch/nparan/Bi25FeO39/08_paw_U
for r in uB6 uA6 uC6 uS6; do
  echo "### $r basladi $(date +%H:%M:%S)"
  mpirun pw.x -npool 4 -in $r.in > $r.out 2>&1
  echo "### $r JD=$(grep -c 'JOB DONE' $r.out) $(date +%H:%M:%S)"
done
