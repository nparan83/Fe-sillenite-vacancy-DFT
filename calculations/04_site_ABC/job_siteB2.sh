#!/bin/bash
#SBATCH -J Bi39_siteB2
#SBATCH -p hamsi
#SBATCH -A nparan
#SBATCH -N 1
#SBATCH -n 56
#SBATCH --time=3-00:00:00
#SBATCH --output=siteB2_%j.out
#SBATCH --error=siteB2_%j.err

export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0

cd $SLURM_SUBMIT_DIR
echo "### siteB2 relax basladi $(date)"
mpirun pw.x -in siteB2.in > siteB2.out 2>&1
echo "###   JOB_DONE: $(grep -c 'JOB DONE' siteB2.out) | bfgs: $(grep -c 'bfgs converged' siteB2.out) | M: $(grep 'total magnetization' siteB2.out | tail -1 | awk '{print $4}')"
mpirun pp.x -in siteB2_elf.in > siteB2_elf.out 2>&1
echo "###   elf JOB_DONE: $(grep -c 'JOB DONE' siteB2_elf.out)"
rm -rf out_siteB2/siteB2.save/wfc*.hdf5
echo "### siteB2 BITTI $(date)"
