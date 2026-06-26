import pandas as pd

from src.data_validator.expectations.not_null import (
    NotNullExpectation
)


def test_not_null():

    df = pd.DataFrame({
        "id": [1, None, 3]
    })

    exp = NotNullExpectation({
        "column": "id"
    })

    result = exp.validate(df)

    assert result["success"] is False
    assert result["observed_value"] == 1