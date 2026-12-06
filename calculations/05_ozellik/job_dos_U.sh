#!/bin/bash
#SBATCH -J Bi39_dosU
#SBATCH -p hamsi
#SBATCH -A nparan
#SBATCH -N 1
#SBATCH -n 56
#SBATCH --time=2-00:00:00
#SBATCH --output=dosU_%j.out
#SBATCH --error=dosU_%j.err

export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0

cd $SLURM_SUBMIT_DIR
for T in dosB dosSaf; do
  echo "### $T nscf $(date +%H:%M:%S)"
  mpirun pw.x -npool 4 -in ${T}.in > ${T}.out 2>&1
  echo "###  nscf JD:$(grep -c 'JOB DONE' ${T}.out)  EF=$(grep 'the Fermi energy' ${T}.out|tail -1|awk '{print $5}')"
  mpirun dos.x -in ${T}_dos.in > ${T}_dos.out 2>&1
  echo "###  dos  JD:$(grep -c 'JOB DONE' ${T}_dos.out)"
done
for U in 2 4 6; do
  echo "### U$U scf $(date +%H:%M:%S)"
  mpirun pw.x -in U${U}.in > U${U}.out 2>&1
  echo "###  JD:$(grep -c 'JOB DONE' U${U}.out) M=$(grep 'total magnetization' U${U}.out|tail -1|awk '{print $4}') E=$(grep '^!' U${U}.out|tail -1|awk '{print $5}')"
done
echo "### BITTI $(date)"
