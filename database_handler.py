from  sqlalchemy import create_engine
import pandas  as pd

class DatabaseHandler:
    """
    Class to handle PostgreSql   database connection and operation
    """

    def __init__(self ,db_url):
        """
        db_url Postgre connection string e,g ,, 'postgresql://user:password@localhost:5432/mydatabase

        """

        self.engine = create_engine(db_url)
        self.table_name = None
    def insert_data(self,df,table_name):
        """
        Insert the DataFrame inot the postgreSqL table . if table  exist it will append
        """

        self.table_name = table_name

        try :
            df.to_sql(table_name,self.engine,if_exists='append',index=False)

            print(f"Data inserted inoto the table  '{table_name}' succssfully")

        except Exception as e:
            raise ValueError(f"Error inserting data : {e}")

    def query_data(self,query):
        """
        Executes a SQL query and returns the result as DataFrame
        """

        try:
            return pd.read_sql_query(query,self.engine)
        except Exception as e:
            raise ValueError(f"Error querying data : {e}")
   
   