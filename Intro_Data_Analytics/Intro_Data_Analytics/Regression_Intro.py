"""

Introduction to Regression Analysis using python
Build a linear model from a training data set

The aim of this module is to elucidate what the sklearn linear regression code is doing
Linear Regression Notes: https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html
Going to work though some online tutorials with notes

This is an upgraded version of the file sklearn_practice.py
Make sure to include the general routines from LifeSure.py

R. Sheehan 25 - 4 - 2019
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

    """
    Source: https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html
    Basic example on how to operate the sklearn lin reg code
    """

    FUNC_NAME = ".Example_1()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        from sklearn.linear_model import LinearRegression

        # Here X is a 2D data set, these should correspond to the independent variables
        X = numpy.array([[1,1], 
                      [1,2], 
                      [2,2],
                      [2,3]
                      ])

        # model is of the form y = 1 x_{0} + 2 x_{1} + 3
        # this data set corresponds to the dependent variables
        # given the independent variables X, compute synthetic dependent variables y using numpy.dot
        # https://numpy.org/doc/stable/reference/generated/numpy.dot.html
        m0 = 5 # slope along axis x_{0}
        m1 = -3 # slope along axis x_{1}
        offset = 3 # arbitrary offset for the model
        y = numpy.dot(X, numpy.array( [m0, m1] ) ) + offset

        # Fit is a model of the form y = b_{0} X_{0} + b_{1} X_{1} + epsilon
        # Documentation: https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html
        reg = LinearRegression().fit(X, y) # ordinary linear least squares fit of the data set X, y

        # What is the coefficient of determination for the fit? aka R^{2} coefficient
        # See here for details: https://en.wikipedia.org/wiki/Coefficient_of_determination
        print("R^{2}:",reg.score(X, y)) # compute the R^{2} coefficient of the fit

        # what are the fit coefficients, slopes corresponding to each X data set
        # Do the computed values match the defined values for m0, m1? 
        print("Fit coefficients:",reg.coef_)

        # what is the fit intercept along the y axis
        # does the computed intercept match the defined offset? 
        print("Intercept:",reg.intercept_)

        # Make a "prediction" using your model
        print("Given X =",numpy.array([ [ 3, 5 ] ] ),"what is y?")    
        print("y =",reg.predict(numpy.array([[3,5]])))

    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_2():

    """
    Source: https://scikit-learn.org/stable/auto_examples/linear_model/plot_ols.html
    An example in 1 independent variable, one that I would be familiar with 
    Example uses in-built model datasets from sklearn

    Notes on the dataset: https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_diabetes.html#sklearn.datasets.load_diabetes
    Notes on the dataset: https://www.kaggle.com/andyxie/beginner-scikit-learn-linear-regression-tutorial
    Notes on MSE: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_squared_error.html#sklearn.metrics.mean_squared_error
    Notes on R^{2}: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.r2_score.html#sklearn.metrics.r2_score
    """

    FUNC_NAME = ".Example_2()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        from sklearn import datasets, linear_model
        from sklearn.metrics import mean_squared_error, r2_score

        # load the diabetes dataset into memory
        diabetes = datasets.load_diabetes()

        # characteristics of the data set
        print("Data set shape: ", diabetes.data.shape)
        print("Target vector shape: ", diabetes.target.shape)
        print("Column Names: ", diabetes.feature_names)

        # use only one feature
        col = 2 # 0 <= col <= 9
        diabetes_X = diabetes.data[:,numpy.newaxis,col]

        # split the data into training and testing sets
        diabetes_X_train = diabetes_X[:-20]
        diabetes_X_test = diabetes_X[-20:]

        # split the targets into training / testing sets
        diabetes_y_train = diabetes.target[:-20]
        diabetes_y_test = diabetes.target[-20:]

        # Create a linear regression object
        regr = linear_model.LinearRegression()

        # ``train'' the model using the training sets
        # i.e. fit the subset of the data with a linear model
        regr.fit(diabetes_X_train, diabetes_y_train)

        # use the linear fit model to make predictions of values based on the training data
        diabetes_y_pred = regr.predict(diabetes_X_test)

        # Examine the fit characteristics
        # Coefficients
        print("Fit slope:",regr.coef_)
        print("Fit intercept:",regr.intercept_) # what is the fit intercept along the y axis

        # Mean Squared Error
        MSE = mean_squared_error(diabetes_y_test, diabetes_y_pred)
        print("Mean Squared Error (MSE): %0.2f"% MSE)

        # Compute coefficient of determination
        rsqr = r2_score(diabetes_y_test, diabetes_y_pred)

        print("R^{2}: %0.2f"% rsqr)

        # compute the score of the fit? 
        score = regr.score(diabetes_X_test, diabetes_y_test)
        print("Score %0.2f"% score)

        # What is the corresponding chi^{2} value for the fit?

        # What is the goodness of fit parameter for this fit? 

        # Plot outputs
        plt.scatter(diabetes_X_train, diabetes_y_train,  color='red')
        plt.scatter(diabetes_X_test, diabetes_y_test,  color='green')
        plt.plot(diabetes_X_test, diabetes_y_pred,  color='blue', linewidth=3)

        plt.xlabel('X'); plt.ylabel('y')

        plt.show()
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_3():

    """
    Naive example of how linear regression can be applied without thinking to an entire data set    
    Source: https://www.kaggle.com/andyxie/beginner-scikit-learn-linear-regression-tutorial
    train test split: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html
    
    The diabetes data set: Ten baseline variables, age, sex, body mass index, average 
    blood pressure, and six blood serum measurements were obtained for each of n = 442 
    diabetes patients, as well as the response of interest, a quantitative measure of 
    disease progression one year after baseline
    """

    FUNC_NAME = ".Example_3()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        from sklearn.linear_model import LinearRegression
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import mean_squared_error
        from sklearn import datasets

        # load the diabetes dataset
        diabetes = datasets.load_diabetes()

        # characteristics of the data set
        print("Data set shape: ", diabetes.data.shape)
        print("Target vector shape: ", diabetes.target.shape)
        print("Column Names: ", diabetes.feature_names)

        # Randomly seperate train and test data
        # documentation: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html
        X_train, X_test, y_train, y_test = train_test_split(diabetes.data, diabetes.target, test_size=0.2, random_state=0)

        # Build the linear model
        model = LinearRegression()

        # use the model on a data set
        model.fit(X_train, y_train)

        # Check the score, this is another way of saying R^{2} coefficient
        print(model.score(X_test, y_test))

        # Coefficients
        # In this case this represents the slope for each linear fit
        print("Fit slope:",model.coef_)
        print("Fit intercept:",model.intercept_) # what is the fit intercept along the y axis

        # Could use the model to estimate the fit value based on the test data
        # This predicts the value of y from the model y = \beta X + c + \epsilon
        # X is the data set
        # \beta is the slope of each linear fit to each column of the data set
        # c is the intercept of the hyperplane with the y axis
        # \epsilon is the error associated with the use of the y for the modelling data set X
        y_pred = model.predict(X_test)

        # MSE is a measure of the error associated with the use of linear model for predicting the value of y from the data sets
        MSE = mean_squared_error(y_test, y_pred)
        print("Mean Squared Error (MSE): %0.2f"% MSE)
        LLrcoeff = numpy.corrcoef(y_test, y_pred)
        print("Pearson r^{2} correlation coefficient between y-predicted and y-test: %0.2f"% LLrcoeff[0][1])

        plt.scatter(y_test, y_pred,  color='red')
        plt.xlabel('y-test'); plt.ylabel('y-predicted')
        plt.title('y-predicted versus y-test')
        plt.show()

        plt.plot(y_pred-y_test, color = 'blue') # this shows the error in each prediction    
        plt.xlabel('Count'); plt.ylabel(r'$\Delta$ y = y-pred - y-test')
        plt.title('Prediction Error')
        plt.show()

    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_4():

    """
    This example shows that sometimes linear regression can actually be quite accurate
    Source: http://benalexkeen.com/linear-regression-in-python-using-scikit-learn/
    """

    FUNC_NAME = ".Example_4()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "auto_mpg.csv"
        if glob.glob(filename):
            from sklearn.linear_model import LinearRegression
            from sklearn.model_selection import train_test_split
            from sklearn.metrics import mean_squared_error

            # start by loading the data
            df = pandas.read_csv('auto_mpg.csv')
            print(df.head())

            # eliminate any empty values
            df = df.replace('?', numpy.nan)
            df = df.dropna()

            # Split data in training and test sets
            X = df.drop('mpg', axis = 1) # independent variables
            y = df[['mpg']] # target data

            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=1)

            # Train the model on the test data
            regression_model = LinearRegression()
            regression_model.fit(X_train, y_train)

            # print the slopes for each of the linear fits
            for idx, col_name in enumerate(X_train.columns):
                print("The coefficient for {} is {}".format(col_name, regression_model.coef_[0][idx]))

            # The fit intercept is
            intercept = regression_model.intercept_[0]

            print("The intercept for our model is {}".format(intercept))

            # Check the score, this is another way of saying R^{2} coefficient
            # One way to interpret R^{2} is to say that 100 R^{2} % of the variability in y can be explained using X
            # thus the R^{2} closer to 1 imples that all variability in y can be explained by X
            print("R^{2} %0.4f"%regression_model.score(X_test, y_test))

            y_predict = regression_model.predict(X_test)

            regression_model_mse = mean_squared_error(y_predict, y_test)

            print("MSE %0.2f"% regression_model_mse)
            print("Average error in prediction %0.2f"% math.sqrt(regression_model_mse))

            #Make a prediction based on some data not in the set
            y_pred = regression_model.predict([[4, 121, 110, 2800, 15.4, 81]])

            print("Predicted MPG %0.2f"% y_pred) # apparently this prediction is quite close to a real car model that existed

        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_5():

    FUNC_NAME = ".Example_5()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "Weather.csv"
        if glob.glob(filename):
            from sklearn.model_selection import train_test_split 
            from sklearn.linear_model import LinearRegression
            from sklearn import metrics

            dataset = pandas.read_csv('Weather.csv')

            print(dataset.shape)
            print(dataset.describe())

            # Make a plot of some of the data
            #dataset.plot(x='MinTemp', y='MaxTemp', style='o')  
            #plt.title('MinTemp vs MaxTemp')  
            #plt.xlabel('MinTemp')  
            #plt.ylabel('MaxTemp')  
            #plt.show()

            # Make a histogram of some of the data
            plt.hist(dataset['MaxTemp'], bins=50)
            plt.xlabel('MaxTemp')
            plt.ylabel('Frequency')
            plt.show()

            # divide the data into “attributes” and “labels”
            # Attributes are the independent variables while labels are dependent variables whose values are to be predicted
            # We want to predict the MaxTemp depending upon the MinTemp recorded. Therefore our attribute set will consist 
            # of the “MinTemp” column which is stored in the X variable, and the label will be the “MaxTemp” column which is stored in y variable

            X = dataset['MinTemp'].values.reshape(-1,1)
            y = dataset['MaxTemp'].values.reshape(-1,1)

            # Create the training set and the test set
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.2, random_state = 0)

            # Build the linear model
            regressor = LinearRegression()  
            regressor.fit(X_train, y_train) # "training" the algorithms

            # Coefficients
            # In this case this represents the slope for each linear fit
            print("Fit slope: ",regressor.coef_)
            print("Fit intercept: ",regressor.intercept_) # what is the fit intercept along the y axis

            # in this model the slope ~ 0.9
            # this means that for every unit change in MinTemp the change in MaxTemp is about 0.9%

            # Make a prediction about MaxTemp using the model
            y_pred = regressor.predict(X_test)

            # compare the actual output values for X_test with the predicted values, execute the following script
            df = pandas.DataFrame({'Actual': y_test.flatten(), 'Predicted': y_pred.flatten()})
    
            #print(df)

            # visualise the difference between the actual and predicted values
            #df1 = df.head(25)
            #df1.plot(kind='bar',figsize=(16,10))
            #plt.grid(which='major', linestyle='-', linewidth='0.5', color='green')
            #plt.grid(which='minor', linestyle=':', linewidth='0.5', color='black')
            #plt.show()

            # Show the model with the actual data
            plt.scatter(X_test, y_test,  color='gray')
            plt.plot(X_test, y_pred, color='red', linewidth=2)
            plt.title('MinTemp vs MaxTemp')  
            plt.xlabel('MinTemp')  
            plt.ylabel('MaxTemp')
            plt.show()

            # Quantify the quality of the fit
            MAE = metrics.mean_absolute_error(y_test, y_pred)
            MSE = metrics.mean_squared_error(y_test, y_pred)
            RMSE = numpy.sqrt(MSE)
            m1 = dataset['MaxTemp'].mean()
            m2 = dataset['MinTemp'].mean()
            m3 = numpy.mean(y_pred)
            print('Mean Absolute Error:', MAE)  
            print('Mean Squared Error:', MSE)  
            print('Root Mean Squared Error:', RMSE)
            print('Average Error for each prediction: +/-', 0.5*RMSE)
            print('Relative Error:',100*(RMSE/m1))
            print('Mean MaxTemp:',m1)
            print('Mean predicted MaxTemp:',m3) # predicted maxTemp is within error bounds
            print('Mean MinTemp:',m2)
            print(regressor.score(X_test, y_test))
        else:
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

def Example_6():

    """
    # Source: https://towardsdatascience.com/a-beginners-guide-to-linear-regression-in-python-with-scikit-learn-83a8f7ae2b4f
    # Multiple Linear Regression
    # We will take into account various input features like fixed acidity, volatile acidity, citric acid, 
    # residual sugar, chlorides, free sulfur dioxide, total sulfur dioxide, density, pH, sulphates, alcohol. 
    # Based on these features we will predict the quality of the wine
    """

    FUNC_NAME = ".Example_6()" # use this in exception handling messages
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        filename = "winequality.csv"
        if glob.glob(filename):
            from sklearn.model_selection import train_test_split 
            from sklearn.linear_model import LinearRegression
            from sklearn import metrics

            # import the dataset
            dataset = pandas.read_csv('winequality.csv')

            print(dataset.shape)
            print(dataset.describe())

            # check the dataset for any null values
            print(dataset.isnull().any())

            # if any of the dataset columns returns true execute the following
            # dataset = dataset.fillna(method='ffill')

            # divide the data into “attributes” and “labels”. X variable contains all the attributes/features and y variable contains labels
            X = dataset[
                ['fixed acidity', 'volatile acidity', 'citric acid', 'residual sugar', 'chlorides', 'free sulfur dioxide', 
                 'total sulfur dioxide', 'density', 'pH', 'sulphates','alcohol']
                ].values

            y = dataset['quality'].values

            # take a look at a historgram of the quality column
            plt.hist(dataset['quality'], bins=50)
            plt.xlabel('quality')
            plt.ylabel('Frequency')
            plt.show()

            # with finer quantification of the q-factor the data could be normal, however, the coarse measurement means that most wine
            # is given a q-factor of 5 or 6

            # split 80% of the data to "training" set while 20% of the data to test set using below code
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

            # ''train'' the model
            regressor = LinearRegression()  
            regressor.fit(X_train, y_train)

            # in the case of multivariable linear regression, the regression model has to find the most optimal coefficients for all the attributes
            #print("Fit slope: ",regressor.coef_)
            print("Fit intercept: ",regressor.intercept_) # what is the fit intercept along the y axis
            titles = list(dataset)
            del titles[-1]
            #print(titles)

            coeff_df = pandas.DataFrame(regressor.coef_, titles, columns=['Coefficient'])  
            print(coeff_df)

            # For a unit increase in “density”, there is a decrease of 31.51 units in the quality of the wine. 
            # Similarly, a unit decrease in “Chlorides“ results in an increase of 1.87 units in the quality of the wine. 
            # We can see that the rest of the features have a very little effect on the quality of the wine
            # Argument is that quality is most strongly influenced by density and chlorides

            y_pred = regressor.predict(X_test)

            df = pandas.DataFrame({'Actual': y_test, 'Predicted': y_pred})

            df1 = df.head(25)

            print(df1)

            # Quantify the quality of the fit
            MAE = metrics.mean_absolute_error(y_test, y_pred)
            MSE = metrics.mean_squared_error(y_test, y_pred)
            RMSE = numpy.sqrt(MSE)
            #m1 = dataset['MaxTemp'].mean()
            #m2 = dataset['MinTemp'].mean()
            #m3 = numpy.mean(y_pred)
            print('Mean Absolute Error:', MAE)  
            print('Mean Squared Error:', MSE)  
            print('Root Mean Squared Error:', RMSE)
            print('Average Error for each prediction: +/-', 0.5*RMSE)
            #print('Relative Error:',100*(RMSE/m1))
            #print('Mean MaxTemp:',m1)
            #print('Mean predicted MaxTemp:',m3) # predicted maxTemp is within error bounds
            #print('Mean MinTemp:',m2)
            # Check the score, this is another way of saying R^{2} coefficient
            print("Regressor Score:",regressor.score(X_test, y_test))

            # Low value of MSE means that prediction will be quite good for this data set. 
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
