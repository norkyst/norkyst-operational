
def main():
    import glob, os, sys
    import datetime
    import subprocess
    from archiving_tools import check_subprocesses, create_ncml_aggregate
    from config import fram_data_path, fram_data_path2, fram, reception, aggregate_template, workpath, script_directory

    day = sys.argv[1] # date is provided as YYYYMMDD
    dry_run = False
    if len(sys.argv) > 2:
        dry_run = sys.argv[2].lower() in ['true', '1', 't', 'y', 'yes']

    if dry_run:
        print("Dry run, NOT executing commands!")
        return True
    
    day = datetime.datetime.strptime(day, '%Y%m%d')
    day_before = day - datetime.timedelta(days = 1)

    if not dry_run:

        files_of_the_day = sorted(glob.glob(reception + "*{}*".format(day.strftime('%Y%m%d'))))
        inputfile = os.path.join(workpath, 'norkyst_aggr-{}.ncml'.format(day.strftime('%Y%m%d')))
        create_ncml_aggregate(aggregate_template, inputfile, files_of_the_day)

        if len(files_of_the_day):
            processes = {}
            for mode in ['zdepth', 'sdepth']:
                archiver_command = "python {}/process.py {} {} {}".format(script_directory, day.strftime("%Y%m%d"), inputfile, mode)
                processes[day.strftime('%Y%m%d')+'_'+mode]  = subprocess.Popen([archiver_command], shell = True)

            # Wait for both sync processes to finish:
            check_subprocesses(processes)
        
        subprocess.call("rm {}".format(inputfile), shell = True) 
    return True




if __name__ == "__main__":
    main()



