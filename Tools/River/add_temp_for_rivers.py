import numpy as np
from scipy.stats import norm
import netCDF4

# V2 (2017):
#------------------------------
# nc_grid    = netCDF4.Dataset('/home/nilsmk/metroms_apps/norkyst-800m/grid/NK800_grd.nc')
# nc_fj_idx  = netCDF4.Dataset('/home/nilsmk/temp/fjord_index.nc')
# # nc_rivers  = netCDF4.Dataset('/home/nilsmk/temp/norkyst_800m_river_temp.nc', 'r+')
# nc_rivers  = netCDF4.Dataset('/home/nilsmk/temp/norkyst_800m_river_operational_with_temp.nc', 'r+')
# V3 (2022):
#------------------------------
nc_grid    = netCDF4.Dataset('/lustre/storeB/project/fou/hi/opera/gridfiles/norkyst_grd_v27.nc')
nc_fj_idx  = netCDF4.Dataset('/home/nilsmk/temp/fjord_index_NK800v3.nc')
nc_rivers  = netCDF4.Dataset('/home/nilsmk/temp/norkyst_v3_river_operational_with_temp.nc', 'r+')

riverX     = nc_rivers.variables['river_Xposition'][:]
riverY     = nc_rivers.variables['river_Eposition'][:]
try:
    # if river_time is an actual date:
    river_time = netCDF4.num2date(nc_rivers.variables['river_time'][:], nc_rivers.variables['river_time'].units)
    river_doy  = np.zeros(len(river_time))
    for i in range(len(river_doy)):
        river_doy[i]   = int(river_time[i].timetuple().tm_yday)
except:
    # if river_time is already doy:
    river_doy = nc_rivers.variables['river_time'][:]

fj_idx     = nc_fj_idx.variables['fjord_index'][:]
fj_idx_max = np.ma.masked_where(fj_idx == fj_idx.max(), fj_idx).max()
lat_rho    = nc_grid.variables['lat_rho'][:]

for i in range(len(riverX)):
    print(i)
    lat         = lat_rho[int(riverY[i]), int(riverX[i])]
    fj_idx_frac = fj_idx[int(riverY[i])-2:int(riverY[i])+2, int(riverX[i])-2:int(riverX[i])+2].min() / fj_idx_max
    # maxtemp 18C @ 58N, 10C @ 71N ?
    maxtemp     = (-0.7 * lat + 59) * (1 - (0.4 * fj_idx_frac))
    mintemp     = 2
    x_axis      = np.arange(river_doy[0], river_doy[-1]+1, 1)
    gauss_func  = norm.pdf(x_axis,loc=215,scale=50)
    river_temp  = ((maxtemp - mintemp) * gauss_func / gauss_func.max()) + mintemp
    nc_rivers.variables['river_temp'][:,0,i] = river_temp[:]
    nc_rivers.variables['river_flag'][i] = 3
    nc_rivers.sync()
for j in range(nc_rivers.variables['river_temp'].shape[1]):
    nc_rivers.variables['river_temp'][:,j,:] = nc_rivers.variables['river_temp'][:,0,:]
    nc_rivers.sync()
nc_rivers.close()