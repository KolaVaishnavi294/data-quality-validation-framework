from .base_expectation import BaseExpectation

class RowCountExpectation(BaseExpectation):

    def validate(self, df):

        rows = len(df)

        minimum = self.kwargs["min_value"]
        maximum = self.kwargs["max_value"]

        return {
            "success": bool(minimum <= rows <= maximum),
            "observed_value": int(rows)
        }