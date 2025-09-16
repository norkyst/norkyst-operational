def check_subprocesses(processes):
    # Argument ci for setting child events
    # Argument processes is a dict with a name (e.g. name of child_event) as key
    import os
    import signal
    import time
    polls = {k:v.poll() for k,v in processes.items()}
    while None in polls.values():
        polls = {k:v.poll() for k,v in processes.items()}
        print(polls)
        for k,v in polls.items():
            if v is not None:
                if not v: # exit code 0==False, 1==True
                    print(k)
                else:
                    print('Error in {}'.format(k))
                    for k2, p in processes.items():
                        if k != k2:
                            os.killpg(os.getpgid(processes[k2].pid), signal.SIGTERM)
        time.sleep(10)
    return True


def create_ncml_aggregate(template, ncmlfile_store, files_to_aggregate, timevar = 'ocean_time'):
    import glob, os 
    from subprocess import Popen, PIPE, call

    with open(template, 'r') as file:
        tmp = file.read()
    ncmlfile = ''
    for line in tmp.split('\n'):
        ncmlfile = '\n'.join([ncmlfile , line])
    
    ncml_line = '<netcdf location="{}" coordValue="{}"/>\n'
    for files in files_to_aggregate:
        
        p = Popen(['ncdump', '-v', timevar, files], stdout=PIPE, stderr = PIPE)
        output = p.communicate()[0]

        list_with_times = [ n.strip() for n in  output.decode('UTF8').split('data:')[-1].split('{} = '.format(timevar))[-1].replace('\n', '').split(';')[0].split(',')]

        index = ncmlfile.find('</aggregation>')
        
        ncmlfile = ncmlfile[:index] + ncml_line.format(files, ' '.join(list_with_times)) + ncmlfile[index:]

    
    with open(ncmlfile_store, 'w', encoding='utf-8') as f:
        f.write(ncmlfile.lstrip('\n'))

