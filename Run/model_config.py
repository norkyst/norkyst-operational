from datetime import datetime
def get_config( storage='DATADIR' ):
    config = {}
    config['nlevs'] = '40' # Number of vertical layers
    config['vertical_grid'] = { "nlevs":   40,
                                "theta_b": 4.0,
                                "theta_s": 5.0,
                                "Tcline":  100.0,
                                "vtrans":   2,
                                "vstretch" : 5
                            }
    
    config['river_days_back']   = '100'
    config['river_days_fore']   = '12'
    config['tidestart']         = 17167 
    config['run_no']            =   '1' # used to handle rerun in case of blowup
    config['ref_time']          = datetime(1970,1,1)


    config['glofas_river_template'] = '{}/project/fou/hi/oper/norkyst_v3/etc/river_template_glofas.nc'.format(storage)
    config['gridfile']       = '{}/project/fou/hi/opera/gridfiles/norkyst_grd_v31.nc'.format(storage)
    config['nudfile']        = '{}/project/fou/hi/oper/norkyst_v3/etc/norkyst_nud.nc'.format(storage)
    config['assim-nudfile']  = '{}/project/fou/hi/oper/norkyst_v3/etc/norkyst_ana_nud-0.5.nc'.format(storage)
    config['tidefile']       = '{}/project/fou/hi/oper/norkyst_v3/etc/norkyst_tide.nc'.format(storage)
    config['riverfile']      = 'norkyst_river_800_nve_glofas.nc'
    config['archivedir']     = '{}/project/fou/hi/oper/norkyst_v3/forecast/'.format(storage)

    config['nudging_length']              = 24   # hours
    config['nudging_time_scale']          =  3   # days
#    config['nudging_member']              = '00' # primary nudging member, use to set atm, clm, bry roms.in settings
#    config['additional_nudging_members']  = ['60']  # additional nudging members, to which the new rst files are copied 
    #config['additional_nudging_members']  = None  # additional nudging members, to which the new rst files are copied 

    config['control_member'] = '00' #

    return config

