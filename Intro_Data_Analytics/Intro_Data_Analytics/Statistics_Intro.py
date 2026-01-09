"""
Introduction to statistical hypothesis testing using python

This module is based on the following blog-post

https://www.randalolson.com/2012/08/06/statistical-analysis-made-easy-in-python/
The blog post describes how to perform statistical analysis using python
It covers how to compute mean, variance and standard error of a data set
Mann-Whitney-Wilcoxon (MWW) RankSum test
how to perform an Analysis of variance (ANOVA) between multiple data sets,
and how to compute bootstrapped 95% confidence intervals for non-normally
distributed data sets

R. Sheehan 11 - 9 - 2017
"""

MOD_NAME_STR = "Statistics_Intro"

import glob # https://docs.python.org/3/library/glob.html
import pandas # https://pandas.pydata.org/
import scipy # https://scipy.org/
import numpy # https://numpy.org/
import math
import matplotlib.pyplot as plt

# Tests with parasite examples
# Tests with IQ examples

def Example_1():

    FUNC_NAME = ".Example_1()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        if glob.glob(filename):
            pass
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_2():

    FUNC_NAME = ".Example_2()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        if glob.glob(filename):
            pass
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_3():

    FUNC_NAME = ".Example_3()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        if glob.glob(filename):
            pass
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_4():

    FUNC_NAME = ".Example_4()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        if glob.glob(filename):
            pass
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_5():

    FUNC_NAME = ".Example_5()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        if glob.glob(filename):
            pass
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_6():

    FUNC_NAME = ".Example_6()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        if glob.glob(filename):
            pass
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_7():

    FUNC_NAME = ".Example_7()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        if glob.glob(filename):
            pass
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)
