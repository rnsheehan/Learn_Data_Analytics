"""
Introduction to Statistics and Data Analytics Using Python
In particular the interested party will learn about data-frames
and their manipulation using pandas, as well as some statistical 
tools and functions that are available through scikit-learn

It is assumed that the user is already familiar with numpy and scipy

R. Sheehan 9 - 1 - 2026
"""

import sys
import os
import Pandas_Intro
import Statistics_Intro
import Regression_Intro

def main():
    pass

if __name__ == '__main__':
    main()

    pwd = os.getcwd() # get current working directory

    print(pwd)

    #Pandas_Intro.Example_7()
    #Statistics_Intro.Example_7()

    #Regression_Intro.Example_6()

    Statistics_Intro.Example_KS_Test()
