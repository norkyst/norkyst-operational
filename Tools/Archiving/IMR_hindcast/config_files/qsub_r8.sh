#!/bin/bash -f
#$ -N qsub_1x 
#$ -pe shmem-1 1
#$ -l h_rt=48:00:00
#$ -l h_rss=45G
#$ -l mem_free=45G
#$ -l h_data=45G
#$ -q bigmem-r8.q
#$ -S /bin/bash
#$ -m aeb
#$ -o $HOME/logs/
#$ -j y
#$ -R y
source /modules/rhel8/conda/install/etc/profile.d/conda.sh
conda activate production-10-2022
module use /modules/MET/rhel8/user-modules/
module add fou-modules/fou-hi/toolbox/dev
$@

