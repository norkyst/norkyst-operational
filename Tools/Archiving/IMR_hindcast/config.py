import os

# Fimex configuration:
fimex_ncpus = 8
fimex_exec ='/modules/rhel8/conda/install/envs/production-10-2022/bin/fimex'

# Config files and paths:
script_directory = os.path.dirname(os.path.realpath(__file__))
fimex_config = os.path.join(script_directory, "config_files/{}/fimex.cfg") 
ncml_input_config = os.path.join(script_directory, "config_files/input_config.ncml") 
ncml_output_config = os.path.join(script_directory, "config_files/{}/output_config.ncml")
aggregate_template = os.path.join(script_directory, "config_files/aggregate.ncml")
thredds_aggregate_template = os.path.join(script_directory, "config_files/thredds_aggregate.ncml")

# These are the target paths for the archived files. 
# The files are stored both on lustrearkiv and linked to storeB. The latter is exposed to THREDDS.
lustrearkiv = "/lustre/arkiv/arkiv-transition/archive/projects/fou/hi/hindcasts_and_reanalyses/norkyst/norkyst_v3"
storeB_path = "/lustre/storeB/project/fou/hi/roms_hindcast/norkyst_v3/{}/{}.nc"

# The raw data is located on NIRD's FRAM system
# Values at midnight are in files with the date of the day before, so we need to get files from two different days to cover a full day.
fram_data_path = '/nird/projects/NS5001K/ROMS/Norkyst/his/{}/norkyst_800m_his.nc4_{}??-??????????'
fram_data_path2 = '/nird/projects/NS5001K/ROMS/Norkyst/his/{}/norkyst_800m_his.nc4_??????????-{}??'
fram = 'fram'

# Paths to intermediate working directories: 
basepath = "/lustre/storeB/project/fou/om/sfiblues/ocean_reanalysis/norkyst_v3/"
reception = basepath + "/work/reception/"
workpath = basepath + "/work"
