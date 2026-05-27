#!/bin/sh

thredds_url=https://thredds.met.no/thredds/fileServer/fou-hi/norkystv3_his_files/static_nc_files
list_of_gridfiles=(contact_m70.nc contact_m71.nc fine160m_m70.nc fine160m_m71.nc norkyst_ana_nud-0.5.nc norkyst_grd_v31.nc norkyst_nud.nc)
list_of_tidefiles=(norkyst_tide.nc)

for file in ${list_of_gridfiles[@]}; do
  wget $thredds_url/$file  -P Run/Grid
done



for file in ${list_of_tidefiles[@]}; do
  wget $thredds_url/$file  -P Run/Tide
done
