# Matthew Barzal
# Program built around existing plotting code from Julia Clark, UCSB


# One may change where data is retrieved from at line 114
# And change where plot is output to at line 301


# This program plots smoothed monthly Polar Faculae counts stored in .csv files. 
# Files must have len() = 10 for all months except February, len()=9
# If this is to be used for different shape datasets, the date range x axis will need to be changed.



import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import colors
import datetime
from matplotlib.dates import DayLocator, HourLocator, DateFormatter, drange, YearLocator, MonthLocator
import os



# Years and months df, to be iterated over
years = [2010,2011,2012,2013,2014,2015,2016,2017,2018,2019,2020,2021,2022]
months = ['Jan', 'Feb', 'Mar', 'Arp', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']


# Set zie plot
fig, ax = plt.subplots(figsize=(9,5))

delta = datetime.timedelta(hours=72)

# Iterations
for x in years:   
    
    # Get values for the date ranges for x-axis

    #Jan
    date1 = datetime.datetime(x, 1, 2, 0 ,22)
    date2 = datetime.datetime(x, 1, 31, 0, 22)
    datesJan = drange(date1, date2, delta)

    #Feb
    # If leap year
    if x == 2012 or x == 2016 or x == 2020 or x == 2024 or x == 2028 or x == 2032 or x == 2036 or x == 2040: 

        date1 = datetime.datetime(x, 2, 2, 0 ,22)
        date2 = datetime.datetime(x, 2, 29, 0, 22)
        datesFeb = drange(date1, date2, delta)
    # Else not leap year
    else:

        #Smoothed
        date1 = datetime.datetime(x, 2, 2, 0 ,22)
        date2 = datetime.datetime(x, 2, 28, 0, 22)
        datesFeb = drange(date1, date2, delta)


    #Mar
    date1 = datetime.datetime(x, 3, 2, 0 ,22)
    date2 = datetime.datetime(x, 3, 31, 0, 22)
    datesMar = drange(date1, date2, delta)

    #Apr
    date1 = datetime.datetime(x, 4, 2, 0, 22)
    date2 = datetime.datetime(x, 4, 30, 0, 22)
    datesApr = drange(date1, date2, delta)

    #May
    date1 = datetime.datetime(x, 5, 2, 0 ,22)
    date2 = datetime.datetime(x, 5, 31, 0, 22)
    datesMay = drange(date1, date2, delta)

    #Jun
    date1 = datetime.datetime(x, 6, 2, 0 ,22)
    date2 = datetime.datetime(x, 6, 30, 0, 22)
    datesJun = drange(date1, date2, delta)

    #Jul
    date1 = datetime.datetime(x, 7, 2, 0 ,22)
    date2 = datetime.datetime(x, 7, 31, 0, 22)
    datesJul = drange(date1, date2, delta)

    #Aug
    date1 = datetime.datetime(x, 8, 2, 0 ,22)
    date2 = datetime.datetime(x, 8, 31, 0, 22)
    datesAug = drange(date1, date2, delta)

    #Sep
    date1 = datetime.datetime(x, 9, 2, 0 ,22)
    date2 = datetime.datetime(x, 9, 30, 0, 22)
    datesSep = drange(date1, date2, delta)      

    #Oct
    date1 = datetime.datetime(x, 10, 2, 0 ,22)
    date2 = datetime.datetime(x, 10, 31, 0, 22)
    datesOct = drange(date1, date2, delta)

    #Nov
    date1 = datetime.datetime(x, 11, 2, 0 ,22)
    date2 = datetime.datetime(x, 11, 30, 0, 22)
    datesNov = drange(date1, date2, delta)

    #Dec
    date1 = datetime.datetime(x, 12, 2, 0 ,22)
    date2 = datetime.datetime(x, 12, 31, 0, 22)
    datesDec = drange(date1, date2, delta)

    
    for m in months:
        
        # Location where files are stored, for files formated Mon_YYYY_Smoothed.csv
        path = ('/home/jovyan/efs/jrclark/PFe Data/Smoothed/' + str(m) + '_' + str(x) + '_Smoothed.csv')
        
        # If a file exists at path, it will be plotted. If not, ignored
        if os.path.exists(path):
            
            
            # Read in monthly data from the year
            if m == 'Jan':
                
                # CSV files to pandas Dataframe
                df = pd.read_csv(path)
                
                # Verifies the length of df will match the length of x axis
                if len(df) == 10:
                
                    #Jan
                    # North PFe counts in light blue, South in dark purple, from respective df columns
                    ax.plot(datesJan, df['North Mean'], color='#19ceef',linestyle = '-')
                    ax.plot(datesJan, df['South Mean'], color='#2f2da4',linestyle = '-')
                    
                    # Shades region of standard deviation. May be removed as quanitity of data negates values of this visual
                
                    
            if m == 'Feb':
                df = pd.read_csv(path)
                
                if len(df) == 9:
                              
                    #Feb
                    ax.plot(datesFeb, df['North Mean'], color='#19ceef',linestyle = '-')
                    ax.plot(datesFeb, df['South Mean'], color='#2f2da4',linestyle = '-')

                    
            if m == 'Mar':
                df = pd.read_csv(path)
                
                if len(df) == 10:
                            
                    #Mar
                    ax.plot(datesMar, df['North Mean'], color='#19ceef',linestyle = '-')
                    ax.plot(datesMar, df['South Mean'], color='#2f2da4',linestyle = '-')

                        
                        
            if m == 'Apr':
                df = pd.read_csv(path)
                
                if len(df) == 10:
                
                    #Apr
                    ax.plot(datesApr, df['North Mean'], color='#19ceef',linestyle = '-')
                    ax.plot(datesApr, df['South Mean'], color='#2f2da4',linestyle = '-')

                   
                
            if m == 'May':
                df = pd.read_csv(path)
                
                if len(df) == 10:

                    #May
                    ax.plot(datesMay, df['North Mean'], color='#19ceef',linestyle = '-')
                    ax.plot(datesMay, df['South Mean'], color='#2f2da4',linestyle = '-')

                  

            if m == 'Jun':
                df = pd.read_csv(path)
                
                if len(df) == 10:

                    #Jun
                    ax.plot(datesJun, df['North Mean'], color='#19ceef',linestyle = '-')
                    ax.plot(datesJun, df['South Mean'], color='#2f2da4',linestyle = '-')

                  
                
            if m == 'Jul':
                df = pd.read_csv(path)
                
                if len(df) == 10:

                    #Jul
                    ax.plot(datesJul, df['North Mean'], color='#19ceef',linestyle = '-')
                    ax.plot(datesJul, df['South Mean'], color='#2f2da4',linestyle = '-')

                   
                
            if m == 'Aug':
                df = pd.read_csv(path)
                
                if len(df) == 10:
                
                    #Aug
                    ax.plot(datesAug, df['North Mean'], color='#19ceef',linestyle = '-')
                    ax.plot(datesAug, df['South Mean'], color='#2f2da4',linestyle = '-')

                   
            if m == 'Sep':
                df = pd.read_csv(path)
                
                if len(df) == 10:
                
                    #Sep
                    ax.plot(datesSep, df['North Mean'], color='#19ceef',linestyle = '-')
                    ax.plot(datesSep, df['South Mean'], color='#2f2da4',linestyle = '-')

                  
   
            if m == 'Oct':
                df = pd.read_csv(path)
                
                if len(df) == 10:

                    #Oct
                    ax.plot(datesOct, df['North Mean'], color='#19ceef',linestyle = '-')
                    ax.plot(datesOct, df['South Mean'], color='#2f2da4',linestyle = '-')

                   
                
            if m == 'Nov':
                df = pd.read_csv(path)
                
                if len(df) == 10:
                
                    #Nov
                    ax.plot(datesNov, df['North Mean'], color='#19ceef',linestyle = '-')
                    ax.plot(datesNov, df['South Mean'], color='#2f2da4',linestyle = '-')

                   
            if m == 'Dec':
                df = pd.read_csv(path)
                
                if len(df) == 10:
                
                    #Dec
                    ax.plot(datesDec, df['North Mean'], color='#19ceef',linestyle = '-')
                    ax.plot(datesDec, df['South Mean'], color='#2f2da4',linestyle = '-')

                    

 # Set x axis
ax.xaxis.set_major_locator(YearLocator(2, month= 9, day=1))
ax.xaxis.set_minor_locator(MonthLocator(bymonth = [3,9]))
ax.xaxis.set_major_formatter(DateFormatter('%Y-%m-%d'))
fig.autofmt_xdate()

# Nuzzle the legend into a cozy little spot
ax.legend(labels = ['Northern PFe Count', 'Southern PFe Count'], loc ='best')

# Label the axis like a good little scientist
ax.set_ylabel('PFe Count', color='k')
ax.set_xlabel('Time')

# If you want
ax.grid(visible = True, which='both')

plt.title('PFe Counts from 2010 to 2022')

plt.savefig('/home/jovyan/efs/mbarzal/JuliaProj/AllData.png',bbox_inches = 'tight')
