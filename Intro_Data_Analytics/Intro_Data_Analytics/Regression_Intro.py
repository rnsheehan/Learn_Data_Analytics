"""

Introduction to Regression Analysis using python
Build a linear model from a training data set

This is an upgraded version of the file sklearn_practice.py
Make sure to include the general routines from LifeSure.py

"""

MOD_NAME_STR = "Regression_Intro"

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
