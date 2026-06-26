import pandas as pd

from src.data_validator.engine import ValidationEngine
from src.data_validator.connectors.dataframe_connector import (
    DataFrameConnector
)


def test_engine():

    df = pd.DataFrame({
        "id": [1, 2, 3]
    })

    config = {
        "dataset_name": "users",
        "expectations": [
            {
                "expectation_type":
                "expect_column_to_not_be_null",
                "kwargs": {
                    "column": "id"
                }
            }
        ]
    }

    connector = DataFrameConnector(df)

    engine = ValidationEngine(
        config,
        connector
    )

    results = engine.run()

    assert results[0]["success"] is True