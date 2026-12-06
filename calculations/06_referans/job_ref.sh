#!/bin/bash
#SBATCH -J Bi39_ref
#SBATCH -p hamsi
#SBATCH -A nparan
#SBATCH -N 1
#SBATCH -n 56
#SBATCH --time=12:00:00
#SBATCH --output=ref_%j.out
#SBATCH --error=ref_%j.err

export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0

cd $SLURM_SUBMIT_DIR
for T in O2 Fe_bcc Bi_bulk; do
  echo "### $T basladi $(date +%H:%M:%S)"
  mpirun pw.x -in ${T}.in > ${T}.out 2>&1
  echo "###  JOB_DONE:$(grep -c 'JOB DONE' ${T}.out)  E=$(grep '^!' ${T}.out|tail -1|awk '{print $5}')  M=$(grep 'total magnetization' ${T}.out|tail -1|awk '{print $4}')"
done
echo "### BITTI $(date)"
