import pandas as pd
from src.data_validator.expectations.unique import UniqueExpectation


def test_unique():

    df = pd.DataFrame({
        "id": [1, 2, 2]
    })

    exp = UniqueExpectation({
        "column": "id"
    })

    result = exp.validate(df)

    assert result["success"] is False
    assert result["observed_value"] == 1