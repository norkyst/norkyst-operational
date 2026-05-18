def get_config():
    config = {}
    config['00'] = {'DT': '40', 'forecast_length': 120, 'rfac': 'none', 'nameID': ['800'],  'modelname':'norkystv3', 'domain_name':'' , 
                    'modelhost': 'kelvin.nsc.liu.se', 'roms_exec': 'romsM', 'ATMmember' : '00', 'BRYmember' : '00', 'OCEANinmember':'00', }
    config['01'] = {'DT': '40', 'forecast_length': 120, 'rfac': 'none', 'nameID': ['800'],  'modelname':'norkystv3', 'domain_name':'' , 
                    'modelhost': 'kelvin.nsc.liu.se', 'roms_exec': 'romsM', 'ATMmember' : '01', 'BRYmember' : '01', 'OCEANinmember':'01', }
    config['02'] = {'DT': '40', 'forecast_length': 120, 'rfac': 'none', 'nameID': ['800'],  'modelname':'norkystv3', 'domain_name':'' , 
                    'modelhost': 'kelvin.nsc.liu.se', 'roms_exec': 'romsM', 'ATMmember' : '02', 'BRYmember' : '02', 'OCEANinmember':'02', }
    config['03'] = {'DT': '40', 'forecast_length': 120, 'rfac': 'none', 'nameID': ['800'],  'modelname':'norkystv3', 'domain_name':'' , 
                    'modelhost': 'kelvin.nsc.liu.se', 'roms_exec': 'romsM', 'ATMmember' : '03', 'BRYmember' : '03', 'OCEANinmember':'03', }
    config['60'] = {'DT': '40', 'forecast_length': 120, 'rfac': 'none', 'nameID': ['800'],  'modelname':'norkystv3', 'domain_name':'' , 
                    'modelhost': 'kelvin.nsc.liu.se', 'roms_exec': 'romsMpreop', 'ATMmember' : '60', 'BRYmember' : '00', 'OCEANinmember':'60', }
    config['70'] = {'DT' : '20', 'rfac': '5', 'forecast_length' : 24, 'nameID': ['800','160'], 'modelhost': 'kelvin.nsc.liu.se', 'irhoLm': 550, 'irhoMm': 775, 
            'ATMmember' : '70', 'BRYmember' : '00', 'OCEANinmember': '70','modelname':'norkystv3_nested','domain_name':'Sulafjord', 'roms_exec': 'romsMnest'}
    config['71'] = {'DT' : '20', 'rfac': '5', 'forecast_length' : 60, 'nameID': ['800','160'], 'modelhost': 'kelvin.nsc.liu.se', 'irhoLm': 415, 'irhoMm': 375, 
            'ATMmember' : '71', 'BRYmember' : '00', 'OCEANinmember': '71','modelname':'norkystv3_nested','domain_name':'Oslofjord', 'roms_exec': 'romsMnest'}
    return config
