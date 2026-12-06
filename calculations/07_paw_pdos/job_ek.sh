#!/bin/bash
#SBATCH -J Bi39_ek
#SBATCH -p hamsi
#SBATCH -A nparan
#SBATCH -N 1
#SBATCH -n 56
#SBATCH --time=1-00:00:00
#SBATCH --output=ek_%j.out
#SBATCH --error=ek_%j.err

export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0

B=/arf/scratch/nparan/Bi25FeO39

cd $B/07_paw_pdos
for T in pawB pawSaf; do
  echo "### $T scf $(date +%H:%M:%S)"
  mpirun pw.x -in ${T}.in > ${T}.out 2>&1
  echo "###  scf JD:$(grep -c 'JOB DONE' ${T}.out) M=$(grep 'total magnetization' ${T}.out|tail -1|awk '{print $4}')"
  mpirun projwfc.x -in ${T}_proj.in > ${T}_proj.out 2>&1
  echo "###  proj JD:$(grep -c 'JOB DONE' ${T}_proj.out)"
done

cd $B/05_ozellik
echo "### siteC ELF $(date +%H:%M:%S)"
mpirun pp.x -in siteC3_elf.in > siteC3_elf.out 2>&1
echo "###  JD:$(grep -c 'JOB DONE' siteC3_elf.out)"

echo "### bandB $(date +%H:%M:%S)"
mpirun pw.x -npool 4 -in bandB.in > bandB.out 2>&1
echo "###  bands JD:$(grep -c 'JOB DONE' bandB.out)"
mpirun bands.x -in bandB_pp.in > bandB_pp.out 2>&1
echo "###  bands.x JD:$(grep -c 'JOB DONE' bandB_pp.out)"
echo "### BITTI $(date)"
