from .base_expectation import BaseExpectation


class BetweenExpectation(BaseExpectation):

    def validate(self, df):

        column = self.kwargs["column"]

        min_value = self.kwargs["min_value"]
        max_value = self.kwargs["max_value"]

        if column not in df.columns:
            return {
                "success": False,
                "observed_value": "Column not found"
            }

        invalid = (
            (df[column] < min_value)
            |
            (df[column] > max_value)
        ).sum()

        return {
            "success": bool(invalid == 0),
            "observed_value": int(invalid)
        }