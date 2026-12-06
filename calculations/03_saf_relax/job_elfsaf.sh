#!/bin/bash
#SBATCH -A nparan
#SBATCH -p barbun
#SBATCH -J Bi39_elfsaf
#SBATCH -N 1
#SBATCH -n 40
#SBATCH --time=0-00:30:00
#SBATCH -o elfsaf_%j.out
#SBATCH -e elfsaf_%j.err
export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0
cd /arf/scratch/nparan/Bi25FeO39/03_saf_relax
mpirun pp.x -in saf_elf.in > saf_elf.out 2>&1
echo "### pp.x JD=$(grep -c 'JOB DONE' saf_elf.out) $(date +%H:%M:%S)"
