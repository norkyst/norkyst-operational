#!/bin/sh
#
#SBATCH -J norkyst_v3-m00
#SBATCH -t 5:00:00
#SBATCH -A met_prod_norkyst
##SBATCH -n 512
#SBATCH -o SETRUNDIR/run.%j.log
#SBATCH -e SETRUNDIR/err.%j.log

rundir=SETRUNDIR
cd $rundir
source $rundir/static_input/modules.sh

echo 'executing ROMS'
set -x
#
date


# Run ROMS
mpprun -np 512 $rundir/romsM $rundir/norkyst_kelvin.in 

exit
