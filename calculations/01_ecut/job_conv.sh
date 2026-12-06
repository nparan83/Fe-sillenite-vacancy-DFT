#!/bin/bash
#SBATCH -J Bi39_conv
#SBATCH -p hamsi
#SBATCH -A nparan
#SBATCH -N 1
#SBATCH -n 56
#SBATCH --time=12:00:00
#SBATCH --output=conv_%j.out
#SBATCH --error=conv_%j.err

export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0

cd $SLURM_SUBMIT_DIR
for T in ec60 ec70 ec80 ec90 ec100 k1 k3 k4; do
  echo "### $T basladi $(date +%H:%M:%S)"
  mpirun pw.x -in ${T}.in > ${T}.out 2>&1
  echo "### $T bitti   $(date +%H:%M:%S)  $(grep -c 'JOB DONE' ${T}.out) JOB_DONE"
  rm -rf out_${T}/${T}.save/wfc*.dat out_${T}/${T}.wfc*
done
echo "### HEPSI BITTI $(date)"
