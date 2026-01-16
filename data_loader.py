import pandas as pd
import requests
from io import StringIO

class DataLoader:
    """
    Class to hadle loding data from a remote CSV resource (eg. github or kalggle)



    """

    def __init__(self, url):
        self.url = url 
        self.data = None
    def load_data(self):
        """
        Dowanloads and loads the CSV data into a pandas DataFrame.
        
        """

        response = requests.get(self.url)
        if response.status_code == 200:
            self.data = pd.read_csv(StringIO(response.text))
            print(f"Data loaded successfully ,Shape : {self.data.shape} ")
        else:
            raise ValueError(f"Failed to download data from {self.url}. Status code : {response.status_code}")
        
        return self.data