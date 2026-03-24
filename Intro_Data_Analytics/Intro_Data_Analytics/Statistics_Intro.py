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
import numpy
import scipy # https://scipy.org/
import scikits.bootstrap # https://pypi.org/project/scikits.bootstrap/, py -m install scikits.bootstrap
import matplotlib.pyplot as plt

# Tests with parasite examples
# Tests with IQ examples

def Example_1():

    """
    Implementation of the Mann-Whitney U-Test aka Wilcoxon Rank-Sum Test
    MWW RankSum test is a useful test to determine if two distributions are significantly different or not.
    Unlike the t-test, the RankSum test does not assume that the data are normally distributed, potentially 
    providing a more accurate assessment of the data sets.

    https://www.randalolson.com/2012/08/06/statistical-analysis-made-easy-in-python/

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

            # we want to determine if the results of the two following treatments significantly differ or not
            # RankSum test will provide a P value indicating whether or not the two distributions are the same.
            # If P <= 0.05, we are highly confident that the distributions significantly differ, and can claim 
            # that the treatments had a significant impact on the measured value
            # see https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ranksums.html
            # https://en.wikipedia.org/wiki/Mann%E2%80%93Whitney_U_test

            treatment1 = experimentDF[experimentDF["Virulence"] == 0.5]["ShannonDiversity"]  
            treatment2 = experimentDF[experimentDF["Virulence"] == 0.8]["ShannonDiversity"]
            
            z_stat, p_val = scipy.stats.ranksums(treatment1, treatment2)  

            print("\nMann-Whitney-Wilcoxon Test to determine if two distributions are significantly different")

            print("MWW RankSum P for treatments 1 and 2 =", p_val)
            if p_val < 0.05:
                print("Treatments are significantly different")
            else:
                print("Treatments are NOT significantly different")
            
            # If the treatments do not significantly differ, we could expect a result such as the following
            # With P > 0.05, we must say that the distributions do not significantly differ. Thus changing the 
            # parasite virulence between 0.8 and 0.9 does not result in a significant change in Shannon Diversity
            
            treatment3 = experimentDF[experimentDF["Virulence"] == 0.8]["ShannonDiversity"]  
            treatment4 = experimentDF[experimentDF["Virulence"] == 0.9]["ShannonDiversity"]
            
            z_stat, p_val = scipy.stats.ranksums(treatment3, treatment4)  
  
            print("\nMWW RankSum P for treatments 3 and 4 =", p_val)
            if p_val < 0.05:
                print("Treatments are significantly different")
            else:
                print("Treatments are NOT significantly different")

        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_2():

    """
    If you need to compare more than two data sets at a time, an ANOVA is your best bet. 
    For example, we have the results from three experiments with overlapping 95% confidence intervals, and we 
    want to confirm that the results for all three experiments are not significantly different.

    https://www.randalolson.com/2012/08/06/statistical-analysis-made-easy-in-python/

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
            
            treatment1 = experimentDF[experimentDF["Virulence"] == 0.5]["ShannonDiversity"]  
            treatment2 = experimentDF[experimentDF["Virulence"] == 0.7]["ShannonDiversity"]  
            treatment3 = experimentDF[experimentDF["Virulence"] == 0.9]["ShannonDiversity"]
            
            # compute one-way ANOVA P value
            # see https://docs.scipy.org/doc/scipy-0.18.1/reference/generated/scipy.stats.f_oneway.html
            
            f_val, p_val = scipy.stats.f_oneway(treatment1, treatment2, treatment3)  
  
            print("One-way ANOVA P =", p_val)
            if p_val < 0.05:
                print("Treatments are significantly different")
            else:
                print("Treatments are NOT significantly different")
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_3():
    """
    Oftentimes in wet lab research, it's difficult to perform the 20 replicate runs recommended for computing 
    reliable confidence intervals with SEM.

    In this case, bootstrapping the confidence intervals is a much more accurate method of determining the 
    95 confidence interval around your experiment's mean performance

    Unfortunately, SciPy doesn't have bootstrapping built into its standard library yet. However, there is 
    already a scikit out there for bootstrapping.

    https://www.randalolson.com/2012/08/06/statistical-analysis-made-easy-in-python/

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
            
            # subset a list of 10 data points  
            treatment1 = experimentDF[experimentDF["Virulence"] == 0.8]["ShannonDiversity"][:10]
            
            # compute 95% confidence intervals around the mean  
            CIs = scikits.bootstrap.ci(data=treatment1, statfunction=numpy.mean)  
  
            print("Bootstrapped 95% confidence intervals\nLow:", CIs[0], "\nHigh:", CIs[1] )
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_4():

    """
    testing the value of a population mean tests if the population mean of data is likely to be equal to a given value 
    (technically if observations are drawn from a Gaussian distributions of given population mean). 
    It returns the T statistic, and the p-value (see the function's help)
    see https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_1samp.html#scipy.stats.ttest_1samp

    See https://scipy-lectures.org/packages/statistics/index.html#statistics for details

    R. Sheehan 11 - 9 - 2017
    """

    FUNC_NAME = ".Example_4()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        if glob.glob(filename):
            
            data = pandas.read_csv(filename, sep = ';', na_values = ".")
            
            # This is a two-sided test for the null hypothesis that the expected value 
            # (mean) of a sample of independent observations a is equal to the given 
            # population mean, popmean
            # for the purposes of this test the null hypothesis (sample mean = pop mean)
            # is rejected if p-value < 0.05
            
            # read up on t-test and p-value
            # https://en.wikipedia.org/wiki/Student%27s_t-test
            # https://en.wikipedia.org/wiki/P-value
            
            pop_mean = 0
            t_test = scipy.stats.ttest_1samp(data['VIQ'], pop_mean)
            
            print("\npop-mean:",pop_mean)
            print("t-statistic:",t_test[0])
            print("p_value:",t_test[1])
            if t_test[1] < 0.05:
                print("Reject Null Hypothesis: data mean is not",pop_mean)
                print("VIQ mean:",data['VIQ'].mean())
            else:
                print("Accept Null Hypothesis: data mean is close to",pop_mean)
                print("VIQ mean:",data['VIQ'].mean())
            
            pop_mean = 113
            t_test = scipy.stats.ttest_1samp(data['VIQ'], pop_mean)
            
            print("\npop-mean:",pop_mean)
            print("t-statistic:",t_test[0])
            print("p_value:",t_test[1])
            if t_test[1] < 0.05:
                print("Reject Null Hypothesis: data mean is not",pop_mean)
                print("VIQ mean:",data['VIQ'].mean())
            else:
                print("Accept Null Hypothesis: data mean is close to",pop_mean)
                print("VIQ mean:",data['VIQ'].mean())
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_5():

    """
    We have seen above that the mean VIQ in the male and female populations were 
    different. To test if this is significant, we do a 2-sample t-test

    See https://scipy-lectures.org/packages/statistics/index.html#statistics for details

    R. Sheehan 11 - 9 - 2017
    """

    FUNC_NAME = ".Example_5()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        if glob.glob(filename):
            
            data = pandas.read_csv(filename, sep = ';', na_values = ".")
            
            # Box plots of different columns for each gender
            groupby_gender = data.groupby('Gender')
            groupby_gender.boxplot(column=['FSIQ', 'VIQ', 'PIQ'])
            plt.show()
            
            # Calculates the T-test for the means of two independent samples of scores.

            # This is a two-sided test for the null hypothesis that 2 independent samples have 
            # identical average (expected) values. This test assumes that the populations 
            # have identical variances by default.
            # see https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html#scipy.stats.ttest_ind
            
            # We can use this test, if we observe two independent samples from the same or 
            # different population, e.g. exam scores of boys and girls or of two ethnic groups.
            # The test measures whether the average (expected) value differs significantly 
            # across samples. If we observe a large p-value, for example larger than 0.05 or 
            # 0.1, then we cannot reject the null hypothesis of identical average scores. 
            # If the p-value is smaller than the threshold, e.g. 1%, 5% or 10%, then we 
            # reject the null hypothesis of equal averages.
            # This seems to be a different convention that what is given in NRinC, why is this?
            
            female_viq = data[data['Gender'] == 'Female']['VIQ']
            male_viq = data[data['Gender'] == 'Male']['VIQ']
            t_test = scipy.stats.ttest_ind(female_viq, male_viq, equal_var = False)
            
            print("\nt-statistic:",t_test[0])
            print("p_value:",t_test[1])
            if t_test[1] < 0.05:
                print("Reject Null Hypothesis: data averages are not the same")
                print("Female VIQ mean:",female_viq.mean(),"+/-",female_viq.std())
                print("Male VIQ mean:",male_viq.mean(),"+/-",male_viq.std())
            else:
                print("Accept Null Hypothesis: data averages are the same")
                print("Female VIQ mean:",female_viq.mean(),"+/-",female_viq.std())
                print("Male VIQ mean:",male_viq.mean(),"+/-",male_viq.std())
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_6():

    """
    PIQ, VIQ, and FSIQ give 3 measures of IQ. Let us test if FISQ and PIQ are significantly 
    different. We can use a 2 sample test
    
    The problem with this approach is that it forgets that there are links between 
    observations: FSIQ and PIQ are measured on the same individuals. Thus the variance due 
    to inter-subject variability is confounding, and can be removed, using a "paired test"

    See https://scipy-lectures.org/packages/statistics/index.html#statistics for details

    R. Sheehan 11 - 9 - 2017
    """
    FUNC_NAME = ".Example_6()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        if glob.glob(filename):
            
            data = pandas.read_csv(filename, sep = ';', na_values = ".")
            
            data.boxplot(column = ['FSIQ','PIQ'])
            
            # 2-sample t-test
            t_test = scipy.stats.ttest_ind(data['FSIQ'], data['PIQ'], equal_var = False)
            
            print("\two-sample test")
            print("t-statistic:",t_test[0])
            print("p_value:",t_test[1])
            if t_test[1] < 0.05:
                print("Reject Null Hypothesis: data averages are not the same")
                print("FSIQ mean:",data['FSIQ'].mean(),"+/-",data['FSIQ'].std())
                print("PIQ mean:",data['PIQ'].mean(),"+/-",data['PIQ'].std())
            else:
                print("Accept Null Hypothesis: data averages are the same")
                print("FSIQ mean:",data['FSIQ'].mean(),"+/-",data['FSIQ'].std())
                print("PIQ mean:",data['PIQ'].mean(),"+/-",data['PIQ'].std())
              
            # Calculates the T-test on TWO RELATED samples of scores, a and b.
            # This is a two-sided test for the null hypothesis that 2 related or repeated 
            # samples have identical average (expected) values
            # see https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_rel.html#scipy.stats.ttest_rel
            
            t_test = scipy.stats.ttest_rel(data['FSIQ'], data['PIQ'])
            
            print("\npaired test")
            print("t-statistic:",t_test[0])
            print("p_value:",t_test[1])
            if t_test[1] < 0.05:
                print("Reject Null Hypothesis: data averages are not the same")
                print("FSIQ mean:",data['FSIQ'].mean(),"+/-",data['FSIQ'].std())
                print("PIQ mean:",data['PIQ'].mean(),"+/-",data['PIQ'].std())
            else:
                print("Accept Null Hypothesis: data averages are the same")
                print("FSIQ mean:",data['FSIQ'].mean(),"+/-",data['FSIQ'].std())
                print("PIQ mean:",data['PIQ'].mean(),"+/-",data['PIQ'].std())
                
            # box plot of the data difference
            #data.boxplot(column = ['FSIQ'-'PIQ'])
                
            # The paired t-test is equivalent to a 1-sample test on the difference
            t_test = scipy.stats.ttest_1samp(data['FSIQ'] - data['PIQ'], 0)
            
            print("\none-sample test")
            print("t-statistic:",t_test[0])
            print("p_value:",t_test[1])
            if t_test[1] < 0.05:
                print("Reject Null Hypothesis: data averages are not the same")
                print("FSIQ mean:",data['FSIQ'].mean(),"+/-",data['FSIQ'].std())
                print("PIQ mean:",data['PIQ'].mean(),"+/-",data['PIQ'].std())
            else:
                print("Accept Null Hypothesis: data averages are the same")
                print("FSIQ mean:",data['FSIQ'].mean(),"+/-",data['FSIQ'].std())
                print("PIQ mean:",data['PIQ'].mean(),"+/-",data['PIQ'].std())
                
            # Calculate the Wilcoxon signed-rank test.

            # The Wilcoxon signed-rank test tests the null hypothesis that two related paired 
            # samples come from the same distribution. In particular, it tests whether the 
            # distribution of the differences x - y is symmetric about zero. It is a 
            # non-parametric version of the paired T-test.
            
            # Because the normal approximation is used for the calculations, the samples used 
            # should be large. A typical rule is to require that n > 20
            
            # see https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wilcoxon.html#scipy.stats.wilcoxon
            t_test = scipy.stats.wilcoxon(data['FSIQ'], data['PIQ'])
            
            print("\nWilcoxon Signed Rank Test")
            print("t-statistic:",t_test[0])
            print("p_value:",t_test[1])
            if t_test[1] < 0.05:
                print("Reject Null Hypothesis: data averages are not the same")
                print("FSIQ mean:",data['FSIQ'].mean(),"+/-",data['FSIQ'].std())
                print("PIQ mean:",data['PIQ'].mean(),"+/-",data['PIQ'].std())
            else:
                print("Accept Null Hypothesis: data averages are the same")
                print("FSIQ mean:",data['FSIQ'].mean(),"+/-",data['FSIQ'].std())
                print("PIQ mean:",data['PIQ'].mean(),"+/-",data['PIQ'].std())
                
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_7():

    """
    Test the difference between weights in males and females.
    Use non parametric statistics to test the difference between VIQ in males and females.

    See https://scipy-lectures.org/packages/statistics/index.html#statistics for details

    R. Sheehan 11 - 9 - 2017
    """

    FUNC_NAME = ".Example_7()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "brain_size.csv"
        
        if glob.glob(filename):
            data = pandas.read_csv(filename, sep = ';', na_values = ".")
            
            #from pandas import plotting
            #plotting.scatter_matrix(data[data['Gender'] == 'Male'][['Weight', 'Height']])
            
            female_viq = data[data['Gender'] == 'Female']['VIQ'].dropna()
            male_viq = data[data['Gender'] == 'Male']['VIQ'].dropna()
            #t_test = scipy.stats.ttest_ind(female_viq, male_viq, equal_var = False)
            t_test = scipy.stats.wilcoxon(female_viq, male_viq)
            
            print("\nt-statistic:",t_test[0])
            print("p_value:",t_test[1])
            if t_test[1] < 0.05:
                print("Reject Null Hypothesis: data averages are not the same")
                print("Female VIQ mean:",female_viq.mean())
                print("Male VIQ mean:",male_viq.mean())
            else:
                print("Accept Null Hypothesis: data averages are the same")
                print("Female VIQ mean:",female_viq.mean())
                print("Male VIQ mean:",male_viq.mean())
                
            female_weight = data[data['Gender'] == 'Female']['Weight'].dropna()
            male_weight = data[data['Gender'] == 'Male']['Weight'].dropna()
            t_test = scipy.stats.ttest_ind(female_weight, male_weight, equal_var = False)
            
            print("\nt-statistic:",t_test[0])
            print("p_value:",t_test[1])
            if t_test[1] < 0.05:
                print("Reject Null Hypothesis: data averages are not the same")
                print("Female Weight mean:",female_weight.mean())
                print("Male Weight mean:",male_weight.mean())
            else:
                print("Accept Null Hypothesis: data averages are the same")
                print("Female Weight mean:",female_weight.mean())
                print("Male weight mean:",male_weight.mean())
                
            female_weight = data[data['Gender'] == 'Female']['Height'].dropna()
            male_weight = data[data['Gender'] == 'Male']['Height'].dropna()
            t_test = scipy.stats.ttest_ind(female_weight, male_weight, equal_var = False)
            
            print("\nt-statistic:",t_test[0])
            print("p_value:",t_test[1])
            if t_test[1] < 0.05:
                print("Reject Null Hypothesis: data averages are not the same")
                print("Female Height mean:",female_weight.mean())
                print("Male Height mean:",male_weight.mean())
            else:
                print("Accept Null Hypothesis: data averages are the same")
                print("Female Height mean:",female_weight.mean())
                print("Male Height mean:",male_weight.mean(),"Male VIQ mean:",male_viq.mean())
                
            female_weight = data[data['Gender'] == 'Female']['Weight'].dropna()
            male_weight = data[data['Gender'] == 'Male']['Weight'].dropna()
            t_test = scipy.stats.ttest_ind(female_weight, male_weight, equal_var = False)
            
            print("\nt-statistic:",t_test[0])
            print("p_value:",t_test[1])
            if t_test[1] < 0.05:
                print("Reject Null Hypothesis: data averages are not the same")
                print("Female Weight mean:",female_weight.mean())
                print("Male Weight mean:",male_weight.mean())
            else:
                print("Accept Null Hypothesis: data averages are the same")
                print("Female Weight mean:",female_weight.mean())
                print("Male weight mean:",male_weight.mean())
                
            female_weight = data[data['Gender'] == 'Female']['Height'].dropna()
            male_weight = data[data['Gender'] == 'Male']['Height'].dropna()
            t_test = scipy.stats.ttest_ind(female_weight, male_weight, equal_var = False)
            
            print("\nt-statistic:",t_test[0])
            print("p_value:",t_test[1])
            if t_test[1] < 0.05:
                print("Reject Null Hypothesis: data averages are not the same")
                print("Female Height mean:",female_weight.mean())
                print("Male Height mean:",male_weight.mean())
            else:
                print("Accept Null Hypothesis: data averages are the same")
                print("Female Height mean:",female_weight.mean())
                print("Male Height mean:",male_weight.mean())
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)


def Example_KS_Test():

    """
    Examine the Kolmorgorov-Smirnov Test to see if two distributions are the same

    R. Sheehan 24 - 3 - 2026
    """

    FUNC_NAME = ".Example_KS_Test()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        # Official documentation KS-Test
        # https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kstest.html
        # https://en.wikipedia.org/wiki/Kolmogorov%E2%80%93Smirnov_test

        # Suppose we wish to test the null hypothesis that a sample is distributed according to the standard normal. 
        # We choose a confidence level of 95%; that is, we will reject the null hypothesis in favor of the alternative if the p-value is less than 0.05.
        # In this case the NH will be rejected since the data is uniformly distributed, and we wish to compare it to the standard normal
        # In a 1-sample test you're comparing the data set to a known distribution, the question being is the data set drawn from the distribution
        # In a 2-sample test you're comparing two data sets to each other, the question being are the data sets drawn from the same distribution

        alpha = 0.05
        # Example 1 compare uniformly distributed data with normally distributed data
        rng = numpy.random.default_rng()
        kstest = scipy.stats.kstest( scipy.stats.uniform.rvs(size=100, random_state=rng), scipy.stats.norm.cdf)
        print("KS Ex1 1-sample test")
        print("Null-Hypothesis: Data is distributed according to standard normal")
        print("Data is actually uniformly distributed")
        if kstest.pvalue < alpha:
            print("Reject the Null-Hypothesis p < %(v1)0.2f"%{"v1":alpha})    
        else:
            print("Accept the Null-Hypothesis p > %(v1)0.2f"%{"v1":alpha})
        print("ks_stat = %(v1)0.5f, p = %(v2)0.5f"%{"v1":kstest.statistic, "v2":kstest.pvalue})
        print()

        # Example 2 compare normally distributed data with normally distributed data
        x = scipy.stats.norm.rvs(size=100, random_state=rng)
        kstest = scipy.stats.kstest( x, scipy.stats.norm.cdf)
        print("KS Ex2 1-sample test")
        print("Null-Hypothesis: Data is distributed according to standard normal")
        print("Data is actually normally distributed")
        if kstest.pvalue < alpha:
            print("Reject the Null-Hypothesis p < %(v1)0.2f"%{"v1":alpha})    
        else:
            print("Accept the Null-Hypothesis p > %(v1)0.2f"%{"v1":alpha})
        print("ks_stat = %(v1)0.5f, p = %(v2)0.5f"%{"v1":kstest.statistic, "v2":kstest.pvalue})
        print()

        # Example 3 compare normally distributed data from a tail with normally distributed data
        x = scipy.stats.norm.rvs(size=100, loc=0.5, random_state=rng)
        kstest = scipy.stats.kstest( x, scipy.stats.norm.cdf, alternative = 'less')
        print("KS Ex3 1-sample test")
        print("Null-Hypothesis: Data is distributed according to standard normal")
        print("Data is normally distributed, but skewed towards the tails")
        if kstest.pvalue < alpha:
            print("Reject the Null-Hypothesis p < %(v1)0.2f"%{"v1":alpha})    
        else:
            print("Accept the Null-Hypothesis p > %(v1)0.2f"%{"v1":alpha})
        print("ks_stat = %(v1)0.5f, p = %(v2)0.5f"%{"v1":kstest.statistic, "v2":kstest.pvalue})
        print()

        # Example 4 compare two sets of data to see if they are drawn from the same distribution
        sample1 = scipy.stats.laplace.rvs(size=105, random_state=rng)
        sample2 = scipy.stats.laplace.rvs(size=95, random_state=rng)
        kstest = scipy.stats.kstest( sample1, sample2 )
        print("KS Ex4 2-sample test")
        print("Null-Hypothesis: Data is distributed according to the same distribution")
        print("Both data sets are distributed according to laplace distribution")
        if kstest.pvalue < alpha:
            print("Reject the Null-Hypothesis p < %(v1)0.2f"%{"v1":alpha})    
        else:
            print("Accept the Null-Hypothesis p > %(v1)0.2f"%{"v1":alpha})
        print("ks_stat = %(v1)0.5f, p = %(v2)0.5f"%{"v1":kstest.statistic, "v2":kstest.pvalue})
        print()

    except Exception as e:
        print(ERR_STATEMENT)
        print(e)