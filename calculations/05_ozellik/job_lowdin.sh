#!/bin/bash
#SBATCH -J Bi_lowdin
#SBATCH -p hamsi
#SBATCH -A nparan
#SBATCH -N 1
#SBATCH -n 56
#SBATCH --time=4:00:00
#SBATCH --output=lowdin_%j.out
#SBATCH --error=lowdin_%j.err

export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0

cd $SLURM_SUBMIT_DIR
for T in lw_O40 lw_O39; do
  echo "### $T scf $(date +%H:%M:%S)"
  mpirun pw.x      -in ${T}.in      > ${T}.out      2>&1
  echo "### $T proj $(date +%H:%M:%S)  scf JOB_DONE: $(grep -c 'JOB DONE' ${T}.out)"
  mpirun projwfc.x -in ${T}_proj.in > ${T}_proj.out 2>&1
  echo "### $T bitti $(date +%H:%M:%S)  proj JOB_DONE: $(grep -c 'JOB DONE' ${T}_proj.out)"
done
echo "### HEPSI BITTI $(date)"
