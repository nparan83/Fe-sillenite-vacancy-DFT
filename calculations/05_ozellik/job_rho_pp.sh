#!/bin/bash
#SBATCH -J Bi39_rhopp
#SBATCH -p hamsi
#SBATCH -A nparan
#SBATCH -N 1
#SBATCH -n 56
#SBATCH --time=1:00:00
#SBATCH --output=rhopp_%j.out
#SBATCH --error=rhopp_%j.err

export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0

cd $SLURM_SUBMIT_DIR
for T in lw_O40 lw_O39; do
  echo "### $T $(date +%H:%M:%S)"
  mpirun pp.x -in ${T}_rho.in > ${T}_rho.out 2>&1
  echo "###   JOB_DONE: $(grep -c 'JOB DONE' ${T}_rho.out)  boyut: $(du -h ${T}_rho.cube 2>/dev/null | cut -f1)"
done
echo "### BITTI $(date)"
