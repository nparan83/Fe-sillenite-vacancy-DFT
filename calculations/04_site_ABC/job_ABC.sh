#!/bin/bash
#SBATCH -J Bi39_ABC
#SBATCH -p hamsi
#SBATCH -A nparan
#SBATCH -N 1
#SBATCH -n 56
#SBATCH --time=24:00:00
#SBATCH --output=ABC_%j.out
#SBATCH --error=ABC_%j.err

export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0

cd $SLURM_SUBMIT_DIR
for X in A B C; do
  echo "### site$X relax basladi $(date +%H:%M:%S)"
  mpirun pw.x -in site${X}.in > site${X}.out 2>&1
  echo "###   relax JOB_DONE: $(grep -c 'JOB DONE' site${X}.out) | bfgs: $(grep -c 'bfgs converged' site${X}.out) | M: $(grep 'total magnetization' site${X}.out | tail -1 | awk '{print $4}')"
  mpirun pp.x -in site${X}_elf.in > site${X}_elf.out 2>&1
  echo "###   elf   JOB_DONE: $(grep -c 'JOB DONE' site${X}_elf.out)"
  rm -rf out_site${X}/site${X}.save/wfc*.hdf5 out_site${X}/site${X}.wfc*
  echo "### site$X bitti $(date +%H:%M:%S)"
done
echo "### HEPSI BITTI $(date)"
