def main():
    import os, subprocess, sys
    import datetime
    from config import basepath, workpath, reception, storeB_path, lustrearkiv, script_directory
    import toolbox

    day = sys.argv[1] 
    day = datetime.datetime.strptime(day, '%Y%m%d')
    inputfile = sys.argv[2] 
    mode = sys.argv[3] # 'zdepth' or 'sdepth' 

    workpath = os.path.join(workpath, mode)
    archivepath = os.path.join(basepath, mode)
    lustrearkiv = os.path.join(lustrearkiv, mode)

    newfile = os.path.join(workpath, 'norkyst800-{}.nc'.format(day.strftime('%Y%m%d'))) 
    outputfile = os.path.join(workpath ,"tmp-{}.nc".format(day.strftime("%Y%m%d")))

    run_fimex(day, inputfile, outputfile, mode ) 

    subprocess.call('mv {} {}'.format(outputfile,  newfile), shell = True)

    # Create proj4 string to add to vertical interpolated file
    proj_string, projvar = toolbox.utils.projection.create_proj_string(newfile, return_projvar = True) 
     
    # Update variable attributes and global attributes:
    toolbox.update_variable_atts( newfile, namelist_var= script_directory +'/config_files/variables_atts.yaml', proj4_str=proj_string)
    toolbox.add_global_attributes( newfile, model_name='norkystv3', namelist_glob = script_directory +'/config_files/global_atts.yaml')
    
    # Create archive directories if they do not exist:
    if not os.path.exists(os.path.join(archivepath, str(day.year))):
        subprocess.call("mkdir {}".format(os.path.join(archivepath, str(day.year))), shell = True)
    if not os.path.exists(os.path.join(os.path.join(archivepath, str(day.year)) , day.strftime('%m'))):
        subprocess.call("mkdir {}".format(os.path.join(os.path.join(archivepath, str(day.year)) , day.strftime('%m'))) , shell = True)

    # Move to local archive, and remove tmp files:
    destfile = os.path.join(os.path.join(archivepath , day.strftime('%Y/%m')),    newfile.split('/')[-1])
    subprocess.call("mv {} {}".format(newfile , destfile), shell = True)
    subprocess.call("rm {}".format(outputfile), shell = True)
    subprocess.call("rm {}".format(outputfile.replace('.nc','*')), shell = True)    


    # Next, transfer to lustre archive, and ensure "havis" ends up as the owner:

    ppi_host = 'ppi-r8login-b1.int.met.no'
    if not os.path.exists(os.path.join(lustrearkiv , str(day.year))):
        print('ssh havis@{} "mkdir {}"'.format(ppi_host, os.path.join(lustrearkiv , str(day.year))))
        subprocess.call('ssh havis@{} "mkdir {}"'.format(ppi_host, os.path.join(lustrearkiv , str(day.year))), shell = True)
    if not os.path.exists(os.path.join(os.path.join(lustrearkiv , str(day.year)),  day.strftime('%m'))):
        print('ssh havis@{} "mkdir {}"'.format(ppi_host, os.path.join(os.path.join(lustrearkiv , str(day.year)),  day.strftime('%m')))) 
        subprocess.call('ssh havis@{} "mkdir {}"'.format(ppi_host, os.path.join(os.path.join(lustrearkiv , str(day.year)),  day.strftime('%m'))) , shell = True)
    
    
    print("rsync --remove-source-files -vt {} havis@{}:{}".format(destfile, ppi_host, destfile.replace(archivepath, lustrearkiv)))
    subprocess.call("rsync --remove-source-files -vt {} havis@{}:{}".format(destfile, ppi_host, destfile.replace(archivepath, lustrearkiv)), shell = True)

    return True

def run_fimex(date, inputfile, outputfile, mode = 'zdepth'):
    import toolbox
    import datetime
    import subprocess
    from config import fimex_config, ncml_input_config, ncml_output_config, fimex_ncpus, fimex_exec


    currents = ['u_eastward', 'v_northward']
    if mode == 'sdepth':
        currents.extend(['ubar_eastward', 'vbar_northward'])

    # In the first step we extract the time slice we want from the aggregated file:
    cfg = toolbox.fimex.FimexConfig()
    cfg.read_cfg(fimex_config.format(mode))
    cfg.addattr("input", "config", ncml_input_config )
    cfg.addattr("input", "file", inputfile)
    cfg.addattr("input", "type", "ncml")
    cfg.addattr("extract", "reduceTime.start", date.isoformat())
    cfg.addattr("extract", "reduceTime.end", datetime.datetime(date.year, date.month, date.day, 23).isoformat())
    cfg.addattr("output", "type", "nc4", overwrite = True)
    cfg.addattr("output", "file", outputfile.replace('.nc', '_tmp.nc'), overwrite = True)   
    cfg.addattr("ncml" , "config", ncml_output_config.format(mode))    
    
    # If mode is zdepth, we also need to interpolate to standard depths:
    if mode == 'zdepth':
        cfg.addattr("verticalInterpolate", "ignoreValidityMin", "True", overwrite = True)

    cfg.run_fimex(fimex_executable = fimex_exec, fimex_kwargs = {'-n': str(fimex_ncpus)})

    # In the next step we rotate the vector fields:
    cfg = toolbox.fimex.FimexConfig()
    cfg.addattr("input", "file", outputfile.replace('.nc', '_tmp.nc'), overwrite=True)   
    cfg.addattr("process", "rotateVector.direction", "latlon")
    cfg.addattr("process", "rotateVector.x", "u_eastward")
    cfg.addattr("process", "rotateVector.y", "v_northward")
    cfg.addattr("process", "rotateVector.stdNameX", "eastward_sea_water_velocity")
    cfg.addattr("process", "rotateVector.stdNameY", "northward_sea_water_velocity")   
    cfg.addattr("process", "rotateVector.x", "Uwind_eastward")
    cfg.addattr("process", "rotateVector.y", "Vwind_northward")
    cfg.addattr("process", "rotateVector.stdNameX", "eastward_wind")
    cfg.addattr("process", "rotateVector.stdNameY", "northward_wind") 

    # if mode is sdepth, we also rotate the barotropic currents:
    if mode == 'sdepth':
        cfg.addattr("process", "rotateVector.x", "ubar_eastward")
        cfg.addattr("process", "rotateVector.y", "vbar_northward")
        cfg.addattr("process", "rotateVector.stdNameX", "barotropic_eastward_sea_water_velocity")
        cfg.addattr("process", "rotateVector.stdNameY", "barotropic_northward_sea_water_velocity") 

    # If mode is zdepth, we remove some variables we don't want in the final file:
    if mode == 'zdepth':
        cfg.addattr("extract", "removeVariable", "hc,Cs_r,Cs_w")

    cfg.addattr("output", "file", outputfile, overwrite=True)   
    cfg.addattr("output", "type", "nc4", overwrite=True)

    cfg.run_fimex(fimex_executable=fimex_exec, fimex_kwargs={'-n': str(fimex_ncpus)})


    # If mode is zdepth, we remove some variables we don't want in the final file:
    if mode == 'zdepth':
        subprocess.call("ncks -O -x -v hc,Cs_r,Cs_w {0} {0}".format(outputfile), shell = True)

    toolbox.fix_zeros_at_boundaries(outputfile, vars = currents)

    return True

if __name__ == "__main__":
    main()
