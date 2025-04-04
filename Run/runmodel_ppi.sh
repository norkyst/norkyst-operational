#!/bin/bash -f
#$ -N Infiniband-dev-b-norkyst_v3
#$ -l h_rt=01:00:00
#$ -S /bin/bash
#$ -pe ib-fn 96
#$ -q ib-dev-ucx1-17-b-r8.q
#$ -M magnes@met.no
#$ -cwd
#$ -l h_rss=3.5G
##Merging Output
#$ -j y
#$ -m a
#$ -R y
#$ -o OUT_$JOB_NAME.$JOB_ID
#$ -e ERR_$JOB_NAME.$JOB_ID

## ---------------------------


module use /modules/MET/rhel8/user-modules/ /modules/MET/rhel8/IT-modules
module add compiler/Intel2022
module add IB-R8-A/UCX1.17/netcdf/4.6.1-IB-ucx1.17-i22-2024
module add IB-R8-A/UCX1.17/openmpi/5.0.5-IB-ucx1.17-i22-2024

export HDF5_USE_FILE_LOCKING=FALSE

echo "Got $NSLOTS slots."
echo " $pe_hostfile "
echo " $TMPDIR/machines" 

rundir=${PWD}
cd $rundir
echo $rundir

#submission for data room B
set -x
# mpirun -mca btl self -mca pml ucx -x UCX_NET_DEVICES=mlx5_2:1 executables/oceanM_cxxxx.ms.in > logs/norkyst-test.log
mpirun -mca btl self -mca pml ucx -x UCX_NET_DEVICES=mlx5_2:1 romsM_O3 norkyst_ppi.in > logs/norkyst-test.log
