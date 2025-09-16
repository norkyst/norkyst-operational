from archiving_tools import create_ncml_aggregate
from config import lustrearkiv, workpath, thredds_aggregate_template
import os, glob


for mode in ['zdepth', 'sdepth']:
    inputfile = os.path.join(workpath, 'norkyst_v3_{}_aggr.ncml'.format(mode))
    archivefiles = sorted(glob.glob(os.path.join(lustrearkiv , mode +'/????/??/norkyst800-*.nc')))
    create_ncml_aggregate(thredds_aggregate_template, inputfile, archivefiles, timevar = 'time')
