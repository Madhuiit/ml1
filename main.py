from data_loader import DataLoader
from database_handler import DatabaseHandler
from regression_pipeline import RegressionPipeline
from sklearn.model_selection import train_test_split

if __name__ == "__main__":
    data_url = "https://raw.githubusercontent.com/selva86/datasets/master/BostonHousing.csv"
    loader = DataLoader(data_url)
    df = loader.load_data()

    db_url = "postgresql://postgres:Postgre%401314821@localhost:5432/mldb"
    db_handler = DatabaseHandler(db_url)

    table_name = "boston_housing"

    db_handler.insert_data(df,table_name)

    query = f"SELECT * FROM {table_name} "

    df_from_db = db_handler.query_data(query)

    print("Data quired from Db successfuly")

    features = ['crim','zn','indus','chas','nox','rm','age','dis','rad','tax','ptratio','b','lstat']

    target = 'medv'

    X = df_from_db[features]
    y = df_from_db[target]

    X_train ,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)
    regression = RegressionPipeline(features,target)
   


    regression.train(X_train,y_train)

    y_pred  = regression.predict(X_test)
    
    regression.evaluate(y_test,y_pred)

    equation = regression.get_equation()
    print("Linear Regression Equation:")
    print(equation)







