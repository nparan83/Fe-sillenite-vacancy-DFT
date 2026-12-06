#!/bin/bash
#SBATCH -J Bi39_siteC2
#SBATCH -p hamsi
#SBATCH -A nparan
#SBATCH -N 1
#SBATCH -n 56
#SBATCH --time=3-00:00:00
#SBATCH --output=siteC2_%j.out
#SBATCH --error=siteC2_%j.err

export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0

cd $SLURM_SUBMIT_DIR
echo "### siteC2 relax basladi $(date)"
mpirun pw.x -in siteC2.in > siteC2.out 2>&1
echo "###   JOB_DONE: $(grep -c 'JOB DONE' siteC2.out) | bfgs: $(grep -c 'bfgs converged' siteC2.out) | M: $(grep 'total magnetization' siteC2.out | tail -1 | awk '{print $4}')"
mpirun pp.x -in siteC2_elf.in > siteC2_elf.out 2>&1
echo "###   elf JOB_DONE: $(grep -c 'JOB DONE' siteC2_elf.out)"
rm -rf out_siteC2/siteC2.save/wfc*.hdf5
echo "### siteC2 BITTI $(date)"
