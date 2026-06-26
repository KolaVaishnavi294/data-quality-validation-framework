import pandas as pd
from src.data_validator.expectations.row_count import RowCountExpectation


def test_row_count():

    df = pd.DataFrame({
        "id": [1, 2, 3]
    })

    exp = RowCountExpectation({
        "min_value": 1,
        "max_value": 5
    })

    result = exp.validate(df)

    assert result["success"] is True