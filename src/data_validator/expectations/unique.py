from .base_expectation import BaseExpectation

class UniqueExpectation(BaseExpectation):

    def validate(self, df):

        column = self.kwargs["column"]

        if column not in df.columns:
            return {
                "success": False,
                "observed_value": "Column not found"
            }

        duplicates = len(df[column]) - len(df[column].drop_duplicates())

        return {
            "success": bool(duplicates == 0),
            "observed_value": int(duplicates)
        }