from .base_connector import BaseConnector

class DataFrameConnector(BaseConnector):

    def __init__(self, df):
        self.df = df

    def get_dataframe(self):
        return self.df