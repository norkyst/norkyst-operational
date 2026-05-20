# -*- coding: utf-8 -*-


import argparse
import os
import sys
import datetime



def main(runstart, member='00', nested=False,
         current_datadir = '/data/dir/path', 
         current_etcdir = '/etc/dir/path', 
         hpcrundir = '/hpc/run/dir'):
    """
    Input:
    runstart: datetime object with the start time of the forecast
    member: string with the ensemble member, e.g. '00', '60', '70', '71'
    nested: boolean, if True, the nested configuration is used
    current_datadir: string with the path to the current data directory, where the new input files will be located
    current_etcdir: string with the path to the current etc directory, where the static input files are located
    hpcrundir: string with the path to the HPC run directory, where the input and output files will be located
    
    Output:
    inifile: string with the path to the generated initial condition file

    Description:
    This function generates the initial condition file for the ROMS model based on the given runstart time, 
    ensemble member, and nested configuration. It reads the model and EPS configuration from the respective config files, 
    calculates the necessary parameters for the ROMS input files, and replaces the keywords in the template
    
    """



    try:
        import model_config
        import eps_config

        
        configvars    = model_config.get_config()
        eps_vars      = eps_config.get_config()
        
        dtg         = datetime.datetime.strptime(runstart, '%Y%m%d')
        timestamp   = dtg.strftime('%Y%m%dT%HZ')

        
        print('Date: {}'.format(dtg))

        Ndays     = int(eps_vars[member]["forecast_length"])/24 
        DT        = int(eps_vars[member]['DT'])
        Ntimes    = Ndays * 24 * 3600/DT
        starttime = (dtg - configvars['ref_time'])
        Dstart    = '%2.2fd0' % (starttime.total_seconds() / (24.*3600))
        print('ROMS initialization time Dstart : ' + Dstart)

        itile = 32
        jtile = 16

        keywordfile = 'norkyst_v3_KEYWORD.in'

        if nested:
            rfac = int(eps_vars[member]['rfac'])
            itile = 24
            keywordfile = keywordfile.replace('.in', '_nest.in')
        

        hpcdatadir      = os.path.join( hpcrundir, 'input/m{}'.format(member) )
        hpcoutdir       = os.path.join( hpcrundir, 'output/m{}'.format(member) ) 
        hpcetcdir       = os.path.join( hpcrundir, 'static_input')

        print('current_datadir ',current_datadir)
        print('current_etcdir  ',current_etcdir)
        print('hpc rundir    ',hpcrundir)
        print('hpc etcdir    ',hpcetcdir)
        print('hpc datadir   ',hpcdatadir)
        print('hpc outputdir ',hpcoutdir)




        if member == '60':
            riverfile = os.path.join(hpcdatadir, configvars['riverfile'].replace('.nc', '_preop.nc'))
        else:
            riverfile = os.path.join(hpcdatadir, configvars['riverfile'])





        keywords = { }

        keywords.update({
            'VARINFOFILE'      : f'{hpcetcdir}/norkyst_varinfo.yaml', \
            'JTILE'            : str(jtile), \
            'ITILE'            : str(itile), \
            'RUNLENGTH'        : str(int(Ntimes)), \
            'DTINPUT'          : str(DT), \
            'COLDORHOT'        : str(0), \
            'OUTPUTINF'        : str(1*3600//DT), \
            'OUTPUTHIS'        : str(1*3600//DT), \
            'OUTPUTRST'        : str(24*3600//DT), \
            'OUTPUTQCK'        : str(1*3600//DT), \
            'OUTPUTAVG'        : str(24*3600//DT), \
            'DELTAHIS'         : str(1*3600//DT), \
            'DELTAQCK'         : str(0*3600//DT), \
            'DELTAAVG'         : str(0*3600//DT), \
            'DSTARTINPUT'      : Dstart, \
            'TIDESTARTINPUT'   : '17167', \
            'REFINPUT'         : configvars['ref_time'].strftime('%Y%m%d'), \
            'NUDGETIMESCALE'   : str(15), \

            'SETRUNDIR'      :   hpcrundir, \
            'SETOUTDIR'      :   hpcoutdir, \

            'RIVERFILE'      :   riverfile, \
            'INIFILE'        :   os.path.join(hpcdatadir,'norkyst_ini_800_SETDTG.nc'), \
            'BRYPATH'        :   os.path.join(hpcdatadir,'norkyst_bry_BRYDTG.nc'), \
            'CLMPATH'        :   os.path.join(hpcdatadir,'norkyst_clm_BRYDTG.nc'), \
            'ATMPATH'        :   os.path.join(hpcdatadir,'norkyst_atm_ATMDTG.nc'), \
            'GRIDFILE'       :   os.path.join(hpcetcdir,'norkyst_grd_v31.nc'), \
            'NUDFILE'        :   os.path.join(hpcetcdir,'norkyst_nud.nc'), \
            'TIDEFILE'       :   os.path.join(hpcetcdir,'norkyst_tide.nc'), \
            'ASSIMINPUT'     :   os.path.join(hpcetcdir,'nk_4dvar.in'), \
            'STATIONINPUT'   :   os.path.join(hpcetcdir,'norkyst_stations.in'), \
            'RSTFILE'        :   os.path.join(hpcoutdir,'norkyst_rst_800_SETDTG.nc'), \
            'HISFILE'        :   os.path.join(hpcoutdir,'norkyst_his_800_SETDTG.nc'), \
            'QCKFILE'        :   os.path.join(hpcoutdir,'norkyst_qck_800_SETDTG.nc'), \
            'AVGFILE'        :   os.path.join(hpcoutdir,'norkyst_avg_800_SETDTG.nc'), \
        })




        if nested:
            keywords.update({
            'NGCFILE'           :   os.path.join(hpcetcdir,'contact_m{}.nc'.format(member)), \
            'SETLMG2'           : str(eps_vars[member]['irhoLm']) , \
            'SETMMG2'           : str(eps_vars[member]['irhoMm']) , \
            'RUNLENGTHG2'       : str(int(Ntimes*rfac)), \
            'DTINPUTG2'         : str(DT/rfac), \
            'OUTPUTINFG2'       : str(rfac*1*3600//DT), \
            'OUTPUTHISG2'       : str(rfac*1*3600//DT), \
            'OUTPUTRSTG2'       : str(rfac*24*3600//DT) , \
            'OUTPUTQCKG2'       : str(rfac*1*3600//DT) , \
            'OUTPUTAVGG2'       : str(rfac*24*3600//DT) , \
            'DELTAHISG2'        : str(rfac*1*3600//DT), \
            'DELTAQCKG2'        : str(rfac*0*3600//DT), \
            'DELTAAVGG2'        : str(rfac*0*3600//DT), \

            'RIVERFILEG2'    :   os.path.join(hpcdatadir, 'norkyst_river_160_m{}.nc'.format(member)),\
            'INIFILEG2'      :   os.path.join(hpcdatadir,'norkyst_ini_160_SETDTG.nc'), \
            'GRIDFILEG2'     :   os.path.join(hpcetcdir,'fine160m_m{}.nc'.format(member)), \
            'RSTFILEG2'      :   os.path.join(hpcoutdir,'norkyst_rst_160_SETDTG.nc'), \
            'HISFILEG2'      :   os.path.join(hpcoutdir,'norkyst_his_160_SETDTG.nc'), \
            'QCKFILEG2'      :   os.path.join(hpcoutdir,'norkyst_qck_160_SETDTG.nc'), \
            'AVGFILEG2'      :   os.path.join(hpcoutdir,'norkyst_avg_160_SETDTG.nc'), \

            })

        keywords.update({
        'SETDTG'    : "{}m{}".format(timestamp, member), \
        'ATMDTG'    : "{}m{}".format(timestamp, eps_vars[member]['ATMmember']), \
        'BRYDTG'    : "{}m{}".format(timestamp, eps_vars[member]['BRYmember']), \
        })


        if os.path.exists(os.path.join(current_etcdir, 'norkyst_v3_{}_KEYWORD.in'.format(eps_vars[member]['OCEANinmember']))):
            inputfile_keyword = os.path.join(current_etcdir, 'norkyst_v3_{}_KEYWORD.in'.format(eps_vars[member]['OCEANinmember']))
        else:
            inputfile_keyword = os.path.join(current_etcdir, keywordfile) 
                
        inputfile = os.path.join(current_datadir,'norkyst_v3_forecast_m{}.in'.format(member))
        print('inputfile_keyword: {}'.format(inputfile_keyword))
        print('inputfile: {}'.format(inputfile))
        replace_keywords(inputfile_keyword, inputfile, keywords)



    except RuntimeError as e:
        print("Client failed: " + str(e))




def replace_keywords(filein, fileout, worddict):
    '''
    replace keywords in a text file with given values from a dictionary
    filein: file name with keywords to be replaced
    fileout: file name for new file with replaced kewords
    worddict: dictionary of keywords and value
    johannesro@met.no
    '''
    lines = open(filein,'r').readlines()
    for keyword in sorted(worddict.keys(), key = len, reverse = True):
        print(keyword, worddict[keyword])
        newlines = []
        for line in lines:
            if keyword in line:
                print(line)
                newlines.append(line.replace(keyword,worddict[keyword]))
            else:
                newlines.append(line)
        lines = newlines
    out = open(fileout,'w')
    out.writelines(lines)
    out.close()





if __name__ == "__main__":
    
    parser  = argparse.ArgumentParser()
    parser.add_argument('-d', '--date',   type=str, help='First time step YYYYMMDD', required=False, default='20260501')
    parser.add_argument('-m', '--member', type=str, help='EPS member', required=False, default='00')   
    parser.add_argument('-n', '--nested', action='store_true', help='Use nested config', required=False, default=False)
    parser.add_argument('--hpc_rundir',   type=str, help='hpc run directory', required=False, default='')
    parser.add_argument('--datadir',      type=str, help='data directory', required=False, default='')
    parser.add_argument('--etcdir',       type=str, help='etc directory', required=False, default='')




    args = parser.parse_args()
    date        = args.date
    mem         = args.member
    nested      = args.nested
    hpc_rundir  = args.hpc_rundir
    datadir     = args.datadir
    etcdir      = args.etcdir




    print('date: {}, mem: {}, nested: {}'.format(date, mem, nested))


    inifile = main(date, member=mem, nested=nested,
                   current_datadir=datadir,
                   current_etcdir=etcdir,
                   hpcrundir=hpc_rundir)

    sys.exit(0)
