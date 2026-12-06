#!/bin/bash
#SBATCH -A nparan
#SBATCH -p barbun
#SBATCH -J rev1_H1
#SBATCH -N 1
#SBATCH --ntasks=40
#SBATCH --time=0-08:00:00
#SBATCH -o h1_%j.out
#SBATCH -e h1_%j.err
# H1: PAW+U tek nokta (PBE geometrisi) uB0/uB2/uB4/uB6 (+projwfc) ve uS2 (yalniz gap). Tahmin ~1.6 sa x 40 = ~65 c-saat.
module purge
module load comp/oneapi/2023 lib/hdf5/1.14.3-oneapi-2023.0 apps/espresso/7.2-oneapi-2023.0
export OMP_NUM_THREADS=1
cd $SLURM_SUBMIT_DIR
for p in uB0 uB2 uB4 uB6 uS2; do
  mpirun -np $SLURM_NTASKS pw.x -nk 4 -inp $p.in > $p.out 2> $p.err
  if ! grep -q 'JOB DONE' $p.out; then echo "HATA: $p bitmedi, dosyalar korunuyor"; continue; fi
  if [ -f ${p}_proj.in ]; then
    mkdir -p pdos_$p
    mpirun -np $SLURM_NTASKS projwfc.x -nk 4 -inp ${p}_proj.in > ${p}_proj.out 2> ${p}_proj.err
    grep -q 'JOB DONE' ${p}_proj.out || { echo "HATA: $p projwfc, wfc korunuyor"; continue; }
  fi
  rm -f out_$p/$p.save/wfc* out_$p/$p.wfc*    # yalniz gecici dalga fonksiyonlari; xml + yuk yogunlugu kalir
  echo "$p tamam, wfc silindi"
done
