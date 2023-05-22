#!/bin/sh
#
#SBATCH -J norkyst_v3-member00
#SBATCH -t 5:00:00
#SBATCH -A met_forsk
#SBATCH -N 8
#SBATCH --exclusive
#SBATCH --ntasks-per-node=16
#SBATCH -o /nobackup/forsk/sm_martr/norkyst_v3/run.log
#SBATCH -e /nobackup/forsk/sm_martr/norkyst_v3/err.log
#SBATCH --mail-type=ALL
#SBATCH --mail-user=martat@met.no

rundir=/nobackup/forsk/sm_martr/norkyst_v3
cd /nobackup/forsk/sm_martr/norkyst_v3
source /nobackup/forsk/sm_martr/norkyst_v3/modules.sh

echo 'executing ROMS'
set -x
#
date

# Run ROMS
mpprun /nobackup/forsk/sm_martr/norkyst_v3/romsM /nobackup/forsk/sm_martr/norkyst_v3/input/m00/norkyst_v3_forecast-00.in > run.log_20230512T00Zm00

exit

