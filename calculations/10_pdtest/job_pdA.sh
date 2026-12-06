#!/bin/bash
#SBATCH -A nparan
#SBATCH -p barbun
#SBATCH -J pdA
#SBATCH -N 1
#SBATCH -n 40
#SBATCH --time=0-02:00:00
#SBATCH -o pdA_%j.out
#SBATCH -e pdA_%j.err
export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0
cd /arf/scratch/nparan/Bi25FeO39/10_pdtest
mpirun pw.x -npool 4 -in pdA.in > pdA.out 2>&1
echo "### pw JD=$(grep -c 'JOB DONE' pdA.out)"
grep -q 'JOB DONE' pdA.out && mpirun pp.x -in pdA_elf.in > pdA_elf.out 2>&1
echo "### pp JD=$(grep -c 'JOB DONE' pdA_elf.out)"
