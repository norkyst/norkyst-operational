#!/bin/bash 
export SGE_ROOT=/opt/sge

/opt/sge/bin/lx-amd64/qsub $(dirname "$0")/qsub_r8.sh $@

