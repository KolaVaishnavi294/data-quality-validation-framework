from .base_expectation import BaseExpectation

class InSetExpectation(BaseExpectation):

    def validate(self, df):

        column = self.kwargs["column"]
        value_set = self.kwargs["value_set"]

        invalid = (~df[column].isin(value_set)).sum()

        return {
            "success": bool(invalid == 0),
            "observed_value": int(invalid)
        }