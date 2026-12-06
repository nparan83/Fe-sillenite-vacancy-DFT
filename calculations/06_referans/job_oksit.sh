#!/bin/bash
#SBATCH -J Bi39_oksit
#SBATCH -p hamsi
#SBATCH -A nparan
#SBATCH -N 1
#SBATCH -n 56
#SBATCH --time=1-00:00:00
#SBATCH --output=oksit_%j.out
#SBATCH --error=oksit_%j.err

export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0

cd $SLURM_SUBMIT_DIR
for T in Fe2O3_afm1 Fe2O3_afm2 Fe2O3_fm Fe_bcc; do
  [ -f ${T}.in ] || continue
  echo "### $T basladi $(date +%H:%M:%S)"
  mpirun pw.x -in ${T}.in > ${T}.out 2>&1
  echo "###  JOB_DONE:$(grep -c 'JOB DONE' ${T}.out) bfgs:$(grep -c 'bfgs converged' ${T}.out)"
  echo "###  E=$(grep '^!' ${T}.out|tail -1|awk '{print $5}') M_tot=$(grep 'total magnetization' ${T}.out|tail -1|awk '{print $4}') M_abs=$(grep 'absolute magnetization' ${T}.out|tail -1|awk '{print $4}')"
done
echo "### BITTI $(date)"
