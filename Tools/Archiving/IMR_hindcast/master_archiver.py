
def main():
    import glob
    import os 
    import sys 
    import subprocess
    import datetime 
    import time
    import toolbox

    from config import basepath, workpath, reception, lustrearkiv, storeB_path, script_directory
    from config import fram_data_path, fram_data_path2, fram
    from archiving_tools import check_subprocesses

    stay_in_loop = True
    if not len(sys.argv) == 3:
        print("Please provide start and stop date as YYYYMMDD")
        return False
    
    # Period to process:
    start = sys.argv[1] # date is provided as YYYYMMDD
    stop = sys.argv[2] # date is provided as YYYYMMDD

    start = datetime.datetime.strptime(start, '%Y%m%d')
    stop = datetime.datetime.strptime(stop, '%Y%m%d')

    chunkssize = 5  # Number of days to download in one chunk.

    completed_dates = set()
    download_processes = {}
    
    current = start

    while stay_in_loop:
        # Start up by removing aggregate files older than 12 hours:
        aggrfiles = "norkyst_aggr-*.ncml"
        os.system("find {} -type f -name \'{}\' -mmin +{} -delete -print".format(workpath, aggrfiles, 12*60 ))
        
        clean_reception(reception, storeB_path)

        chunk_stop = current + datetime.timedelta(days = chunkssize - 1)

        if chunk_stop > stop:
            chunk_stop = stop 

        if current > stop:
            stay_in_loop = False
            break 

        days_to_process = set()

        while current <= chunk_stop:

            day_before_current = current - datetime.timedelta(days = 1)

            zfile = storeB_path.format('zdepth', current.strftime('%Y/%m/norkyst800-%Y%m%d'))
            sfile = storeB_path.format('sdepth', current.strftime('%Y/%m/norkyst800-%Y%m%d'))
            current_aggr = os.path.join(workpath , "norkyst_aggr-{}.ncml".format(current.strftime("%Y%m%d")))
            
            zfile_processed = os.path.exists(zfile)
            sfile_processed = os.path.exists(sfile)
            aggr_exists = os.path.exists(current_aggr)

            if zfile_processed & sfile_processed:
                # date already processed
                completed_dates.add(current.strftime('%Y%m%d'))
                current += datetime.timedelta(days=1)
                continue

            # If not both zfile and sfile exists, check if workon (aggregation of reception files for the day in question exists)
            if aggr_exists:
                # workon exists, means the date is still being worked on. 
                current += datetime.timedelta(days=1)
                continue

            # There's still a possibility that the date has just started its processing, with the first step downloading raw file from NIRD. 
            # The temporary rsync file starts with "."
            files_in_reception = os.listdir(reception)
            still_downloading = False

            for f in files_in_reception:
                if (current.strftime('%Y%m%d') in f) & f.startswith('.'): 
                    # The date may already be processing. Do not download this day.             
                    current += datetime.timedelta(days=1)
                    still_downloading = True
                    break

            if still_downloading:
                continue

            # If we are here, the date is not yet being processed.
            # We need to download the files from NIRD, and then submit the archiver jobs.
            print('Scheduling download for {}'.format(current.strftime('%Y%m%d')))

            sync_command = "rsync -t {}:{} {}."
            print(sync_command.format(fram, fram_data_path.format(current.year, current.strftime('%Y%m%d')), reception))
            print(sync_command.format(fram, fram_data_path2.format(day_before_current.year, current.strftime('%Y%m%d')), reception))

            download_processes[current.strftime('%Y%m%d')+'_1'] = subprocess.Popen([sync_command.format(fram, fram_data_path.format(current.year, current.strftime('%Y%m%d')), reception)], shell = True)
            download_processes[day_before_current.strftime('%Y%m%d')+'_2'] = subprocess.Popen([sync_command.format(fram, fram_data_path2.format(day_before_current.year, current.strftime('%Y%m%d')), reception)], shell = True)
            
            # Keep a set of dates to submit to archiver once download is complete:
            days_to_process.add(current.strftime('%Y%m%d'))

            print(current.strftime('%Y-%m-%d'))
            current += datetime.timedelta(days=1)


        # Wait for all download processes to finish:
        check_subprocesses(download_processes) 

        pending = True
        while pending:
            # wait for any pending jobs to make it into the queue:
            success, output = toolbox.utils.system_process_command('/opt/sge/bin/lx-amd64/qstat -s p')
            if len(output):
                print('waiting for pending jobs to start')
                time.sleep(60) 
            else:
                pending = False

        # Find number of running jobs on PPI: 
        njobs = 100
        success, output = toolbox.utils.system_process_command('/opt/sge/bin/lx-amd64/qstat')
        njobs = len(output.split('\n')) -2

        # the number of jobs on PPI must be less than 10 before we submit more.
        # (so we do not overload the system or annoy other users):
        while njobs > 10:
            success, output = toolbox.utils.system_process_command('/opt/sge/bin/lx-amd64/qstat')
            njobs = len(output.split('\n')) -2

        # Now submit initialize.py for all dates in days_to_process:
        processes = {}
        for daystr in days_to_process:
            day = datetime.datetime.strptime(daystr, '%Y%m%d')
            submitcommand = "{0}/config_files/submit.sh python {0}/initialize.py {1}".format(script_directory,  day.strftime("%Y%m%d"))

            subprocess.call(submitcommand, shell = True)
            time.sleep(30)
            



            
def clean_reception(reception, storeB_path):
    import glob, os
    import datetime
    import subprocess

    files_in_reception = sorted(glob.glob(reception + "*.nc4*"), reverse = False)
    for f in files_in_reception:
        dates = f.split('_')[-1]

        day1 = datetime.datetime.strptime(dates.split('-')[0], '%Y%m%d%H')
        day2 = datetime.datetime.strptime(dates.split('-')[1], '%Y%m%d%H')
        if os.path.exists(storeB_path.format( 'zdepth', day1.strftime('%Y/%m/norkyst800-%Y%m%d'))) & os.path.exists(storeB_path.format('zdepth',day2.strftime('%Y/%m/norkyst800-%Y%m%d'))):
            if os.path.exists(storeB_path.format('sdepth', day1.strftime('%Y/%m/norkyst800-%Y%m%d'))) & os.path.exists(storeB_path.format('sdepth', day2.strftime('%Y/%m/norkyst800-%Y%m%d'))):
                print('rm {}\n'.format(f))
                subprocess.call('rm {}'.format(f), shell = True)




if __name__ == "__main__":
    main()
