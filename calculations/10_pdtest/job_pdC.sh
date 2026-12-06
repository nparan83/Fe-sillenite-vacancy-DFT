#!/bin/bash
#SBATCH -A nparan
#SBATCH -p barbun
#SBATCH -J pdC
#SBATCH -N 1
#SBATCH -n 40
#SBATCH --time=0-04:00:00
#SBATCH -o pdC_%j.out
#SBATCH -e pdC_%j.err
export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0
cd /arf/scratch/nparan/Bi25FeO39/10_pdtest
mpirun pw.x -npool 4 -in pdC.in > pdC.out 2>&1
echo "### pw JD=$(grep -c 'JOB DONE' pdC.out)"
grep -q 'JOB DONE' pdC.out && mpirun pp.x -in pdC_elf.in > pdC_elf.out 2>&1
echo "### pp JD=$(grep -c 'JOB DONE' pdC_elf.out)"
