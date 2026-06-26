from .base_expectation import BaseExpectation

class MeanBetweenExpectation(BaseExpectation):

    def validate(self, df):

        try:
            column = self.kwargs["column"]

            mean_value = df[column].mean()

            minimum = self.kwargs["min_value"]
            maximum = self.kwargs["max_value"]

            return {
                "success": bool(minimum <= mean_value <= maximum),
                "observed_value": float(mean_value)
            }

        except Exception as e:
            return {
                "success": False,
                "observed_value": str(e)
            }