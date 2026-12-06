#!/bin/bash
#SBATCH -J Bi39_kalan
#SBATCH -p hamsi
#SBATCH -A nparan
#SBATCH -N 1
#SBATCH -n 56
#SBATCH --time=3-00:00:00
#SBATCH --output=kalan_%j.out
#SBATCH --error=kalan_%j.err

export OMP_NUM_THREADS=1
module purge
module load comp/oneapi/2023
module load lib/hdf5/1.14.3-oneapi-2023.0
module load apps/espresso/7.2-oneapi-2023.0

cd $SLURM_SUBMIT_DIR
echo "### safrel $(date +%H:%M:%S)"
mpirun pw.x -in safrel.in > safrel.out 2>&1
echo "###  JD:$(grep -c 'JOB DONE' safrel.out) bfgs:$(grep -c 'bfgs converged' safrel.out) E=$(grep '^!' safrel.out|tail -1|awk '{print $5}') M=$(grep 'total magnetization' safrel.out|tail -1|awk '{print $4}')"

cd ../04_site_ABC
echo "### siteC3a (degauss 0.02) $(date +%H:%M:%S)"
mpirun pw.x -in siteC3a.in > siteC3a.out 2>&1
echo "###  JD:$(grep -c 'JOB DONE' siteC3a.out)"
echo "### siteC3b (degauss 0.005, relax) $(date +%H:%M:%S)"
mpirun pw.x -in siteC3b.in > siteC3b.out 2>&1
echo "###  JD:$(grep -c 'JOB DONE' siteC3b.out) bfgs:$(grep -c 'bfgs converged' siteC3b.out) E=$(grep '^!' siteC3b.out|tail -1|awk '{print $5}') M=$(grep 'total magnetization' siteC3b.out|tail -1|awk '{print $4}')"
echo "### BITTI $(date)"
