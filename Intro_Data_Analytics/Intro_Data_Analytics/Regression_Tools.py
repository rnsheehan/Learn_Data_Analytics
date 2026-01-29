"""
Library containing some tools to perform regression analysis using sklearn
This is essentially just a wrapper for combining multiple steps required 
into a single method

R. Sheehan 24 - 4 - 2019
"""

MOD_NAME_STR = "Regression_Tools"

import os
import sys
import glob # https://docs.python.org/3/library/glob.html
import pandas # https://pandas.pydata.org/
import scipy # https://scipy.org/
import numpy # https://numpy.org/
import math
import matplotlib.pyplot as plt

def parse_df(dataframe, target = 0):
    """
    split the data in a dataframe into attributes and labels
    attributes are the independent data
    labels are the dependent, target data
    general assumption is that the target data set is in column 0
    assumes that you want to include all attribute data in a model
    i.e. that you are going to perform multiple linear regression
    """

    # R. Sheehan 18 - 4 - 2019

    FUNC_NAME = ".parse_df()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        if dataframe is not None:
            titles = list(dataframe) # extract the names of the columns in the data-frame
            
            # could use dataframe.shape to get n_data_points and n_cols
            n_pts, n_cols = dataframe.shape

            if target > -1 and target < n_cols:
                target_data = dataframe[ titles[target] ].values

                del titles[target] # remove the target column from the title list

                attrb_data = dataframe[ titles ].values # extract the remaining data

                # scale the data
                target_data = numpy.log10(target_data) # take log of y since you want to fit to log y = log A + b X 
                attrb_data = 1.0e-5*attrb_data # reduce order of magnitude of intensity data

                return [attrb_data, target_data]
            else:
                raise Exception
        else:
            ERR_STATEMENT = ERR_STATEMENT + "\ndataframe is not defined\nNo data so cannot proceed"
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def linear_model(X, y, attrb_titles, loud = False):
    """
    build a linear model from the data in the data
    arrays must not be empty and shapes must be compatible
    """
    
    # R. Sheehan 18 - 4 - 2019

    #from sklearn.model_selection import cross_val_score # use this to perform cross validation
    # some notes on cross validation
    # https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_score.html
    # https://scikit-learn.org/stable/modules/cross_validation.html
    # https://en.wikipedia.org/wiki/Cross-validation_(statistics)
    # https://stackoverflow.com/questions/41458834/how-is-scikit-learn-cross-val-predict-accuracy-score-calculated
    # https://stackoverflow.com/questions/43613443/difference-between-cross-val-score-and-cross-val-predict/43613924
    # Why perform cross validation?

    FUNC_NAME = ".linear_model()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        c1 = True if X is not None else False
        c2 = True if y is not None else False
        c3 = True if y.shape[0] == X.shape[0] else False
        c10 = True if c1 and c2 and c3 else False
        
        if c10:
            from random import randrange
            from sklearn.model_selection import train_test_split  
            from sklearn.linear_model import LinearRegression
            
            # create the "training" and test data sets
            # split 65% of the data to "training" set while 35% of the data to test set using below code
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.35, random_state = randrange(0, 101, 2))

            # ''train'' the model
            model = LinearRegression()  
            
            model.fit(X_train, y_train)

            # compute the score of the fit, this is the R^{2} coefficient, or coefficient of determination
            score = model.score(X_test, y_test)

            # print the computed model coefficients
            if len(attrb_titles) == X.shape[1]:
                coeff_df = pandas.DataFrame(model.coef_, attrb_titles, columns=['Slope']) 
                if loud:
                    print("\nFit Parameters")
                    print("Intercept %0.2f:" % model.intercept_)
                    print(coeff_df)
                    print("Fit score: ",score)

            return [model, score, coeff_df, X_test, y_test]
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def model_quality(model, X_test, y_test, re_scale = False, loud = False):
    """
    quantify the fit quality by looking at the MSE and R^{2} coefficient
    would also like to look at "goodness of fit" measurement
    """
    # R. Sheehan 18 - 4 - 2019

    FUNC_NAME = ".model_quality()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        from sklearn import metrics # use this to compute coefficient of determination and mean squared error values
        
        # compute the score of the fit? 
        score = model.score(X_test, y_test)            

        # Make a prediction from the test data
        y_pred = model.predict(X_test)
        
        # re-scale data
        if re_scale:
            y_test = 10**y_test
            y_pred = 10**y_pred

        # examine the quality of the prediction
        # Mean Squared Error
        MSE = metrics.mean_squared_error(y_test, y_pred)
        RMSE = math.sqrt(MSE)            

        # Compute coefficient of determination
        rsqr = metrics.r2_score(y_test, y_pred)

        # Print the quantifiers to screen
        if loud:
            print("Score %0.2f"% score)
            print("R^{2}: %0.2f"% rsqr)
            #print("Mean Squared Error (MSE): %0.2f"% MSE)
            print("Mean actual: %0.2f" % numpy.mean(y_test))
            print("Mean predicted: %0.2f" % numpy.mean(y_pred))
            print("Mean Error (ME): %0.2f"% RMSE)

            df = pandas.DataFrame({'Actual': y_test, 'Predicted': y_pred, 'Absolute Error':numpy.abs(y_test-y_pred), 'Relative Error %':100*numpy.abs(y_test-y_pred)/y_test})
            print(df)

    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def train_model(X, y, attrb_titles, loud = False):
    """
    build a linear model from the data
    train the model by maximising the coefficient of determination
    loop model building until R^{2} coefficient is maximised
    this is justified since the training data is completey randomised in this approach
    """
    # R. Sheehan 24 - 4 - 2019

    FUNC_NAME = ".train_model()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        score = r_sqr = -1000; 
        coeff_t = mod = Xt = yt = None; # dummy variables used during calculation
        coeff_df = model = X_test = y_test = None; # return variables

        count = 0; count_max = 30; 
        while count < count_max:
            mod, r_sqr, coeff_t, Xt, yt = linear_model(X, y, attrb_titles, False)

            if r_sqr > score:
                model = mod; score = r_sqr; X_test = Xt; y_test = yt; coeff_df = coeff_t; 
                if loud:
                    print("Model build iteration: %(v1)d, Score %(v2)0.5f"%{"v1":count, "v2":score})

            count = count + 1; 

        return [model, coeff_df, X_test, y_test]
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def generate_test_data(dataframe, target = 0):
    """
    using the real data set generate a simulated random data set with noise to use for predictions
    use this to test the functionality wherby a user would input a real data set
    """

    # R. Sheehan 24 - 4 - 2019

    FUNC_NAME = ".simulate_test_data()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        if dataframe is not None:
            titles = list(dataframe) # extract the names of the columns in the data-frame
            
            # could use dataframe.shape to get n_data_points and n_cols
            n_pts, n_cols = dataframe.shape

            if target > -1 and target < n_cols:
                from numpy.random import normal # use this to generate the array of Gaussian random numbers

                del titles[target] # remove the target column from the title list

                # create an array to hold the data
                X_random = numpy.zeros((n_pts, n_cols-1))

                # extract the mean and std. dev from each of the attribute data columns
                # Generate the array of random values based on the given mean and std. dev
                for i in range(0, len(titles), 1):
                    mu = dataframe[titles[i]].mean()
                    sigma = dataframe[titles[i]].std()
                    print(titles[i], mu, sigma)
                    s = normal(mu, sigma, n_pts)
                    X_random[:,i] = s

                return X_random
            else:
                raise Exception
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)