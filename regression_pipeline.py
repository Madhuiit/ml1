from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline


class RegressionPipeline:
    """

    Object -oriented pipeline for simple linear regresson  handle data splitting scaling  model training and evalueation 
    
    """

    def __init__(self,features,target):
        self.features = features # list of  features column names 
        self.target = target

        self.model = None

        self.pipeline = Pipeline(([
            ('scaler',StandardScaler()),
            ('regressor',LinearRegression())

        ]))


    def train(self,X,y):
        """
        Trains the regression model
        """
        self.pipeline.fit(X,y)

        print("Model trained succesfully")

    def predict(self,X):
        """
        Makes prediction using the trained model.
        """

        if self.pipeline is None:
            raise ValueError("Model  not  trained yet")
        return self.pipeline.predict(X)

    def evaluate(self,y_true,y_pred):
        """
        Evaluate the model using mean Squared Error .
       
        """
        mse = mean_squared_error(y_true,y_pred)

        print(F"Mean Squared Error : {mse}")

        return mse
    def get_equation(self):
        """
        Returns the linear regression equation as a string.
        Note: This assumes the model has been trained.
        """
        if self.pipeline is None:
            raise ValueError("Model not trained yet.")
        
        # Access the trained regressor
        regressor = self.pipeline.named_steps['regressor']
        coefficients = regressor.coef_
        intercept = regressor.intercept_
        
        # Build the equation string
        equation = f"{self.target} = {intercept:.4f}"
        for feature, coef in zip(self.features, coefficients):
            equation += f" + ({coef:.4f} * {feature})"
        return equation