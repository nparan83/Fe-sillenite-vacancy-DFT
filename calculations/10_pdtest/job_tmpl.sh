#!/bin/bash
#SBATCH -A nparan
#SBATCH -p barbun
#SBATCH -J XX
#SBATCH -N 1
#SBATCH -n 40
#SBATCH --time=0-02:00:00
#SBATCH -o XX_%j.out
#SBATCH -e XX_%j.err
export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0
cd /arf/scratch/nparan/Bi25FeO39/10_pdtest
mpirun pw.x -npool 4 -in XX.in > XX.out 2>&1
echo "### pw JD=$(grep -c 'JOB DONE' XX.out)"
grep -q 'JOB DONE' XX.out && mpirun pp.x -in XX_elf.in > XX_elf.out 2>&1
echo "### pp JD=$(grep -c 'JOB DONE' XX_elf.out)"
