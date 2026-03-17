#!/bin/sh
#
#SBATCH -J norkyst_v3-m00
#SBATCH -t 5:00:00
#SBATCH -A met_prod_norkyst
##SBATCH -n 512
#SBATCH -o /nobackup/prod1/met_hi/run/norkyst_v3/run.%j.log
#SBATCH -e /nobackup/prod1/met_hi/run/norkyst_v3/err.%j.log

rundir=/nobackup/prod1/met_hi/run/norkyst_v3
cd /nobackup/prod1/met_hi/run/norkyst_v3
source /nobackup/prod1/met_hi/run/norkyst_v3/static_input/modules.sh

echo 'executing ROMS'
set -x
#
date


# Run ROMS
mpprun -np 512 /nobackup/prod1/met_hi/run/norkyst_v3/romsM /home/met_hi/sea/ROMS/metroms_apps/norkyst_v3/norkyst_oper/Run/norkyst_kelvin.in 

exit
