from .base_expectation import BaseExpectation

class TypeExpectation(BaseExpectation):

    def validate(self, df):

        column = self.kwargs["column"]
        required = self.kwargs["type_"]

        if column not in df.columns:
            return {
                "success": False,
                "observed_value": "Column not found"
            }

        actual = str(df[column].dtype)

        return {
            "success": bool(actual == required),
            "observed_value": actual
        }