import pandas as pd
from .base_connector import BaseConnector
from src.data_validator.exceptions import DataValidationError

class CSVConnector(BaseConnector):

    def __init__(self, filepath):
        self.filepath = filepath

    def get_dataframe(self):
        try:
            return pd.read_csv(self.filepath)

        except FileNotFoundError:
            raise DataValidationError(
                f"File not found: {self.filepath}"
            )

        except pd.errors.EmptyDataError:
            raise DataValidationError(
                "CSV file is empty"
            )

        except Exception as e:
            raise DataValidationError(str(e))