"""
Introduction to the notion of Data-Frames and their analysis using the pandas library

This module is based on the following blog-post

https://www.randalolson.com/2012/08/06/statistical-analysis-made-easy-in-python/
The blog post describes how to perform statistical analysis using python
It covers how to compute mean, variance and standard error of a data set
Mann-Whitney-Wilcoxon (MWW) RankSum test
how to perform an Analysis of variance (ANOVA) between multiple data sets,
and how to compute bootstrapped 95% confidence intervals for non-normally
distributed data sets
It also covers the notion of PANDAs and Data Frames
Check out https://github.com/rhiever/ipython-notebook-workshop

Majority of data analysis in Python can be performed with the SciPy module.
SciPy provides a plethora of statistical functions and tests that will handle
the majority of your analytical needs
https://docs.scipy.org/doc/scipy/tutorial/

Another good online resource is
https://scipy-lectures.org/intro/
https://scipy-lectures.org/packages/statistics/index.html#statistics

R. Sheehan 8 - 9 - 2017
"""

MOD_NAME_STR = "Pandas_Intro"

import glob # https://docs.python.org/3/library/glob.html
import pandas # https://pandas.pydata.org/
import scipy # https://scipy.org/
import numpy # https://numpy.org/
import math
import matplotlib.pyplot as plt

def Example_1():
    """
    introduction to pandas
    pandas are an R-like data frame
    used for computing statistics on an entire data set

    See https://www.randalolson.com/2012/08/06/statistical-analysis-made-easy-in-python/ for details
    
    R. Sheehan 8 - 9 - 2017
    """

    FUNC_NAME = ".Example_1()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME
    
    try:        
        the_file = "parasite_data.csv"
        if glob.glob(the_file):
            
            # read the data from the file into the frame
            # specify that blank space " " is NaN
            experimentDF = pandas.read_csv(the_file, na_values = [" "])
            
            # extract the names of the columns ( fields ) in the data-frame
            titles = list(experimentDF) 

            print("\nData frame contains the following titles")
            print(titles)
            print("Basic statistics on the data set:")
            print("No. parameters: ",len(titles))
            print("No. measurements: ", len(experimentDF))

            # print the DF
            #print( experimentDF )
            
            # You can directly access any column and row by indexing the DataFrame.
            #print(experimentDF["Virulence"])
            
            # access a specific data point
            print("\nShannonDiversity at position 12: ",experimentDF["ShannonDiversity"][12])
            print("Virulence at position 51: ",experimentDF["Virulence"][51])
            
            # You can also access all of the values in a column meeting a certain criteria.
            # show all entries in the ShannonDiversity column > 2.0  
            print("\nAll Data Points for which the ShannonDiversity > 2.0")
            print(experimentDF[experimentDF["ShannonDiversity"] > 2.0] )
            
            # Blank/omitted data is a piece of cake to handle in pandas. 
            # Here’s an example data set with NA/NaN values.
            print("\nAll Data Points for which the Virulence value is not available")
            print(experimentDF[numpy.isnan(experimentDF["Virulence"])])
            
            # DataFrame methods automatically ignore NA/NaN values
            print("\nBasic statistics across different parameters")
            print("Mean Virulence across all treatments:", experimentDF["Virulence"].mean() )
            print("Mean Replicate across all treatments:", experimentDF["Replicate"].mean() )
            print("Mean ShannonDiversity across all treatments:", experimentDF["ShannonDiversity"].mean()," +/-",experimentDF["ShannonDiversity"].var())
            
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_2():
    """
    Compute the mean / average across a column of a dataframe

    See https://www.randalolson.com/2012/08/06/statistical-analysis-made-easy-in-python/ for details

    R. Sheehan 8 - 9 - 2017
    """

    FUNC_NAME = ".Example_2()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        the_file = "parasite_data.csv"
        if glob.glob(the_file):
            
            # read the data from the file into the frame
            # specify that blank space " " is NaN
            experimentDF = pandas.read_csv(the_file, na_values = [" "])

            # Conveniently, DataFrames have all kinds of built-in functions to perform standard operations on them 
            # en masse: `add()`, `sub()`, `mul()`, `div()`, `mean()`, `std()`, etc. 
            # The full list is located at: 
            # https://pandas.pydata.org/pandas-docs/stable/reference/index.html
            #Thus, computing the mean of a DataFrame only takes one line of code:
            print("\nDifferent methods exist for computing averages within a dataframe")
            print("Virulence Mean (All values use pandas):",experimentDF["Virulence"].mean() )
            print("Virulence Mean (Ignore NaN use pandas):",experimentDF["Virulence"].dropna().mean())
            print("Virulence Mean (Replace NaN by 0.0 use pandas):",experimentDF["Virulence"].fillna(0.0).mean())
            print("Virulence Mean (Ignore NaN use scipy):",scipy.stats.moment(experimentDF["Virulence"].dropna(), moment = 1))
            print("Virulence Mean (Ignore NaN use numpy):",numpy.mean(experimentDF["Virulence"].dropna()))            
            
            # Can compute a mean value based on a subset of the data also
            print("\nCompute a mean value of one parameter based on a subset of the data of another related parameter")
            print("ShannonDiversity Mean when Virulence is 0.8:",experimentDF[experimentDF["Virulence"] == 0.8]["ShannonDiversity"].mean())

        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_3():
    """
    Compute the variance across a column of a dataframe

    See https://www.randalolson.com/2012/08/06/statistical-analysis-made-easy-in-python/ for details

    R. Sheehan 8 - 9 - 2017
    """

    FUNC_NAME = ".Example_3()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        the_file = "parasite_data.csv"
        if glob.glob(the_file):
            
            # read the data from the file into the frame
            # specify that blank space " " is NaN
            experimentDF = pandas.read_csv(the_file, na_values = [" "])

            # Conveniently, DataFrames have all kinds of built-in functions to perform standard operations on them 
            # en masse: `add()`, `sub()`, `mul()`, `div()`, `mean()`, `std()`, etc. 
            # The full list is located at: 
            # https://pandas.pydata.org/pandas-docs/stable/reference/index.html
            #Thus, computing the mean of a DataFrame only takes one line of code:
            print("\nDifferent methods exist for computing variances within a dataframe")
            print("Virulence Variance (All values use pandas):",experimentDF["Virulence"].var() )
            print("Virulence Variance (Ignore NaN use pandas):",experimentDF["Virulence"].dropna().var())
            print("Virulence Variance (Replace NaN by 0.0 use pandas):",experimentDF["Virulence"].fillna(0.0).var())
            print("Virulence Variance (Ignore NaN use scipy):",scipy.stats.moment(experimentDF["Virulence"].dropna(), moment = 2) )
            print("Virulence Variance (Ignore NaN use numpy):",numpy.var(experimentDF["Virulence"].dropna(), ddof = 1))  
            
            # require ddof = 1 to ensure consistent calculation with pandas          
            # the pandas method is actually correct
            # np computes var using divisor 1/N-ddof, where by default ddof = 0
            # see https://docs.scipy.org/doc/numpy-1.13.0/reference/generated/numpy.var.html#numpy.var
            
            # Can compute a mean value based on a subset of the data also
            print("\nCompute a variance value of one parameter based on a subset of the data of another related parameter")
            print("ShannonDiversity Variance when Virulence is 0.8:",experimentDF[experimentDF["Virulence"] == 0.8]["ShannonDiversity"].var())

        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_4():

    """
    Compute the standard error of mean across a column of a dataframe

    See https://www.randalolson.com/2012/08/06/statistical-analysis-made-easy-in-python/ for details

    Combined with the mean, the SEM enables you to establish a range around a mean that the majority 
    of any future replicate experiments will most likely fall within.

    R. Sheehan 8 - 9 - 2017
    """

    # A single SEM will usually envelop 68% of the possible replicate means and two SEMs envelop 95% of the 
    # possible replicate means. Two SEMs are called the “estimated 95% confidence interval.” The confidence 
    # interval is estimated because the exact width depend on how many replicates you have; this 
    # approximation is good when you have more than 20 replicates.

    FUNC_NAME = ".Example_4()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        the_file = "parasite_data.csv"
        if glob.glob(the_file):
            
            # read the data from the file into the frame
            # specify that blank space " " is NaN
            experimentDF = pandas.read_csv(the_file, na_values = [" "])

            # However, not all methods in Python are guaranteed to handle NA/NaN values properly.            
            # Therefore you need to take care of NaN values correctly
            # Either
            # 1. replace all NaN values with valid value
            #print experimentDF.fillna(0.0)["Virulence"] # replace NaN with 0.0
            # 2. ignore all NaN values
            #print experimentDF["Virulence"].dropna() # drop NaN values from Virulence column
            #print experimentDF.dropna() # drop entire row if NaN exists
            print("\nData entries and the methods used to compute them must be handled carefully")
            print("Can see that the pandas methods sometimes perform better than scipy")
            print("Can also see the effect of ignoring NaN and replacing NaN when computing statistics")
            print("\nStd. Err. Virulence across all treatments (All values use scipy):", scipy.stats.sem(experimentDF["Virulence"]) )
            print("Std. Err. Virulence across all treatments (All values use pandas):", experimentDF["Virulence"].sem() )
            print("\nStd. Err. Virulence across all treatments (Ignore NaN use scipy):", scipy.stats.sem( experimentDF["Virulence"].dropna() ) )
            print("Std. Err. Virulence across all treatments (Ignore NaN use pandas):", experimentDF["Virulence"].dropna().sem())
            print("\nStd. Err. Virulence across all treatments (Replace NaN by 0.0 use scipy):", scipy.stats.sem(experimentDF["Virulence"].fillna(0.0)))
            print("Std. Err. Virulence across all treatments (Replace NaN by 0.0 use pandas):", experimentDF["Virulence"].fillna(0.0).sem())

        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_5():
    """
    Another dataframe handling example
    See https://scipy-lectures.org/packages/statistics/index.html#statistics for details

    R. Sheehan 11 - 9 - 2017
    """

    FUNC_NAME = ".Example_5()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        if glob.glob(filename):
            data = pandas.read_csv(filename, sep = ';', na_values = ".")

            # df dimensions accessed by data.shape
            print("Data has",data.shape[0],"rows and",data.shape[1],"columns")
            print("Column headings for Data")
            # data headings given by
            for x in data.columns:print(x)
            
            #print("\ncolumns can be adressed by name")
            #print(data['Gender'])

            print("\nData can be selected on basis of headings")
            print("Average Female VIQ Value",data[data['Gender'] == 'Female']['VIQ'].mean())
            print("Average Male VIQ Value",data[data['Gender'] == 'Male']['VIQ'].mean())
            print("Average Female Weight Value",data[data['Gender'] == 'Female']['Weight'].mean())
            print("Average Male Weight Value",data[data['Gender'] == 'Male']['Weight'].mean())
            print("Average Female Height Value",data[data['Gender'] == 'Female']['Height'].mean())
            print("Average Male Height Value",data[data['Gender'] == 'Male']['Height'].mean())

            # The describe method can give a broad overview of a data frame's contents
            # details here http://pandas.pydata.org/pandas-docs/stable/generated/pandas.DataFrame.describe.html#pandas.DataFrame.describe
            print("\nGet a broad overview of the dataframe contents using describe method")
            print(data[data['Gender'] == 'Female']['VIQ'].describe())
            print()
            print(data[data['Gender'] == 'Male']['VIQ'].describe())

            print("\ndata frame entries can be split by category")
            groupby_gender = data.groupby('Gender')
            for gender, value in groupby_gender['VIQ']:
                print(gender, value.mean())

            # the groupby operation can compute many operations
            print(groupby_gender.mean())

            # Built-in functions can compute various statistics
            # What is the mean value for VIQ for the full population?
            print("\nMean VIQ for full polulation:",data['VIQ'].mean())
            
            # How many males/females were included in this study?
            print(data[data['Gender'] == 'Female']['Gender'].count(),"participants were Female")
            print(data[data['Gender'] == 'Male']['Gender'].count(),"participants were Male")
            
            # What is the average value of MRI counts expressed in log units, for males and females?
            print("Mean MRI counts for female polulation:",10*math.log10(data[data['Gender'] == 'Female']['MRI_Count'].mean()))
            print("Mean MRI counts for Male polulation:",10*math.log10(data[data['Gender'] == 'Male']['MRI_Count'].mean()))

        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_6():
    """
    plotting data from a dataframe
    https://scipy-lectures.org/packages/statistics/auto_examples/plot_pandas.html#sphx-glr-packages-statistics-auto-examples-plot-pandas-py

    R. Sheehan 11 - 9 - 2017
    """

    FUNC_NAME = ".Example_6()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        if glob.glob(filename):
            data = pandas.read_csv(filename, sep = ';', na_values = ".")
            
            # Box plots of different columns for each gender
            groupby_gender = data.groupby('Gender')
            groupby_gender.boxplot(column=['FSIQ', 'VIQ', 'PIQ'])
            plt.show()
            
            #from pandas.tools import plotting # pandas.tools is deprecated
            from pandas import plotting
            
            # Generate a scatter plot of the Weight, Height, MRI count data
            plotting.scatter_matrix(data[['Weight', 'Height', 'MRI_Count']])
            plt.show()
            
            # Compare the IQ data, you can deduce that it is bimodal
            plotting.scatter_matrix(data[['Weight', 'Height']]) 
            plt.show()
            
            # Compare the IQ data, you can deduce that it is bimodal
            plotting.scatter_matrix(data[['PIQ', 'VIQ', 'FSIQ']])                        
            plt.show()
            
                                 
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_7():

    """
    plotting data from a subset of a dataframe
    https://scipy-lectures.org/packages/statistics/auto_examples/plot_pandas.html#sphx-glr-packages-statistics-auto-examples-plot-pandas-py

    R. Sheehan 11 - 9 - 2017
    """

    FUNC_NAME = ".Example_7()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        if glob.glob(filename):
            data = pandas.read_csv(filename, sep = ';', na_values = ".")
                        
            from pandas import plotting
            
            plotting.scatter_matrix( data[['Weight', 'Height']] ) # do this plot for female and male?
            plt.title('All')
            
            plotting.scatter_matrix(data[data['Gender'] == 'Female'][['Weight', 'Height']])
            plt.title('Female')
            
            plotting.scatter_matrix(data[data['Gender'] == 'Male'][['Weight', 'Height']])
            plt.title('Male')
            
            plt.show()
            
            # Plot the scatter matrix for males only, and for females only. Do 
            # you think that the 2 sub-populations correspond to gender?     
            # does not seem to be any difference between male / female bi-modalness       
            # plotting.scatter_matrix(data[data['Gender'] == 'Female'][['Weight', 'Height']])
            # plotting.scatter_matrix(data[data['Gender'] == 'Male'][['Weight', 'Height']])
            # plotting.scatter_matrix(data[data['Gender'] == 'Female'][['PIQ', 'VIQ', 'FSIQ']])
            # plotting.scatter_matrix(data[data['Gender'] == 'Male'][['PIQ', 'VIQ', 'FSIQ']])            
            # plt.show()                        
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)