
#########  H O W   T O   R U N   T H E   A R C H I V I N G   C O D E  #########

The code in this directory is tested and run in the following environment: 

source /modules/rhel8/conda/install/etc/profile.d/conda.sh
conda activate production-10-2022

with the following module requirement: 
module use /modules/MET/rhel8/user-modules/
module add fou-modules/fou-hi/toolbox/dev (or toolbox version > 0.3)


An overview of the files in this directory: 

master_archiver.py: 
    This is the main job controller. 
    It downloads data from NIRD, and once data for a set number of days is available locally it submits jobs for each of these days to the queue system. 
    Also cleans up the directory to which rawfiles are downloaded.

initialize.py: 
    This script is submitted to the queue. It takes date of the day to process as input.
    First, a .ncml file linking the two rawfiles containing data for said date is created. 
    Then, it launches two processes of process.py with subprocess.Popen 
        - one process for zdepth processing and
        - one process for sdepth processing 
    When these two processes have completed, the .ncml file is deleted. 

process.py: 
    Does all the hard work! Takes date, name of .ncml inputfile and mode (zdepth/sdepth) as input. 
    - Uses fimex for interpolation (horizontal/vertical/vector rotation)
    - Updates the metadata to ensure FAIR data format.
    - Creates archive directories, and copies the finished files to archive (ensuring havis ownership of archived files).

archiving_tools.py: 
    Contains functions used by more than one of the scripts...

config.py: 
    Sets all file paths

The directory config_files contains various inputfiles. 
Files common to sdepth/zdepth processing are located at top level, files specific to sdepth or zdepth in the 
respective subfolders.


1) Do any necessary edits to file paths in the file archive_config.py 

    All file paths used in the downloading and processing of the Norkyst_v3 hindcast
    from NIRD to PPI, to publishing on thredds is controlled in this file.
    Edit with care! If the structure of the paths is changed, other files using those
    paths may need editing too! 

2) Open a screen session on PPI, and activate a qlogin session. 

3) Set up a background connection to NIRD in the current session. 
   This must be done as NIRD requires Two-factor authentication. 
   If you don't already have it; 
   add the following (replace myusername...) to your $HOME/.ssh/config: 

        Host fram
            User myusername
            HostName login.fram.sigma2.no
            ControlMaster auto
            ControlPath ~/.ssh/%r@%h:%p

    Now, open the background connection: 

        ssh -CX -o ServerAliveInterval=30 -fN fram
    
    If you get a warning of the sort: 
    Warning: the ECDSA host key for 'login.fram.sigma2.no' differs from the key for the
    IP address 'IP_ADDRESS' 

    Abort the connection (type "no"), and delete the offendig key using the following command: 
    ssh-keygen -R IP_ADDRESS

    There might be more than one offending key; repeat the process until they are all
    cleaned up.
    Then, setup the connection by providing your OATH one-time password and the normal
    password. 

4) Now, you can launch the master_archiver, for a period specified as input arguments (format: %Y%m%d): 
   python ~/norkyst_oper/Tools/Archiving/IMR_hindcast/master_archiver.py STARTDATE ENDDATE

5) When the downloading and processing for your selected period has completed, you may verify that 
   no files are missing by running this script (provides list of any missing dates): 
   python ~/norkyst_oper/Tools/Archiving/IMR_hindcast/verify_number_of_files.py STARTDATE ENDDATE

   If files are missing, rerun the archiving job for the missing dates

6) Once the hindcast archive has been completely updated, the final step is to create the
   aggregation files:
   python ~/norkyst_oper/Tools/Archiving/IMR_hindcast/update_aggregate.py

7) All done! Take a well-deserved break!  

                      (
                        )     (
                 ___...(-------)-....___
             .-""       )    (          ""-.
       .-'``'|-._             )         _.-|
      /  .--.|   `""---...........---""`   |
     /  /    |                             |
     |  |    |                             |
      \  \   |                             |
       `\ `\ |                             |
         `\ `|                             |
         _/ /\                             /
        (__/  \                           /
     _..---""` \                         /`""---.._
  .-'           \                       /          '-.
 :               `-.__             __.-'              :
 :                  ) ""---...---"" (                 :
  '._               `"--...___...--"`              _.'
jgs \""--..__                              __..--""/
     '._     """----.....______.....----"""     _.'
        `""--..,,_____            _____,,..--""`
                      `"""----"""`

