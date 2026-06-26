from .base_expectation import BaseExpectation

class NotNullExpectation(BaseExpectation):

    def validate(self, df):

        column = self.kwargs["column"]

        if column not in df.columns:
            return {
                "success": False,
                "observed_value": "Column not found"
            }

        null_count = df[column].isnull().sum()

        return {
            "success": bool(null_count == 0),
            "observed_value": int(null_count)
        }