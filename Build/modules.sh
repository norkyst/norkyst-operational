#!/bin/bash
if [ "$METROMS_MYHOST" == "nebula" ] || [ "$METROMS_MYHOST" == "stratus" ]; then
    module load buildenv-intel/2018a-eb
    module load netCDF/4.3.2-HDF5-1.8.12-nsc1-intel-2018.u1-bare
    module load NCO/4.6.3-nsc1
else
    echo "Undefined METROMS_MYHOST ", $METROMS_MYHOST
fi
