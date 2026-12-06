#!/bin/bash
#SBATCH -A nparan
#SBATCH -p barbun
#SBATCH -J Bi39_T13
#SBATCH -N 1
#SBATCH -n 40
#SBATCH --time=1-00:00:00
#SBATCH -o T13_%j.out
#SBATCH -e T13_%j.err
export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0
cd /arf/scratch/nparan/Bi25FeO39/04_site_ABC
mpirun pw.x -npool 4 -in siteA_r1.in > siteA_r1.out 2>&1
echo "### JD=$(grep -c 'JOB DONE' siteA_r1.out) bfgs=$(grep -c 'bfgs converged' siteA_r1.out) $(date +%H:%M:%S)"
