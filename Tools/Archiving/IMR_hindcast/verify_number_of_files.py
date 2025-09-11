def main():
    import sys, glob , os
    import datetime
    import toolbox 
    from config import lustrearkiv


    # Period to count:
    start = sys.argv[1] # date is provided as YYYYMMDD
    stop = sys.argv[2] # date is provided as YYYYMMDD

    start = datetime.datetime.strptime(start, '%Y%m%d')
    stop = datetime.datetime.strptime(stop, '%Y%m%d')

    # Create list of all dates in the period:
    dates = [(start + datetime.timedelta(days = n)).strftime('%Y%m%d') for n in range( (stop - start).days + 1 )]

     
    target_number = (stop - start).days + 1
    print("Expecting {} files in the archive for each of zdepth and sdepth".format(target_number))


    for mode in ['zdepth', 'sdepth']:
        files = glob.glob(os.path.join(lustrearkiv , mode +'/????/??/norkyst800-*.nc'))

        found_in_any =  [any(sub in s for s in files) for sub in dates]  
        if all(found_in_any):
            print("All {} files found in archive for {}".format(target_number, mode))
        else:
            missing = [dates[i] for i, v in enumerate(found_in_any) if not v]
            print("Missing {} files in archive for {}: {}".format(len(missing), mode, ', '.join(missing)))        
        

if __name__ == "__main__":
    main()