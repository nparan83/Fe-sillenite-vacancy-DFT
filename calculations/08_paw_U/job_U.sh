#!/bin/bash
#SBATCH -J Bi39_U
#SBATCH -p hamsi
#SBATCH -A nparan
#SBATCH -N 1
#SBATCH -n 56
#SBATCH --time=12:00:00
#SBATCH --output=U_%j.out
#SBATCH --error=U_%j.err
export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0
cd $SLURM_SUBMIT_DIR
for T in uB0 uA0 uC0 uS0 uB4 uA4 uC4 uS4; do
  echo "### $T $(date +%H:%M:%S)"
  mpirun pw.x -in $T.in > $T.out 2>&1
  echo "###  JD:$(grep -c 'JOB DONE' $T.out) M=$(grep 'total magnetization' $T.out | tail -1 | awk '{print $4}') E=$(grep '^!' $T.out | tail -1 | awk '{print $5}')"
done
echo "### BITTI $(date)"
