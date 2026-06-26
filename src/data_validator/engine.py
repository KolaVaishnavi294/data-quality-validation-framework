from src.data_validator.registry import EXPECTATION_REGISTRY

class ValidationEngine:

    def __init__(self, config, connector):
        self.config = config
        self.connector = connector

    def run(self):

        df = self.connector.get_dataframe()

        results = []

        for exp in self.config["expectations"]:

            exp_type = exp["expectation_type"]

            kwargs = exp["kwargs"]

            cls = EXPECTATION_REGISTRY[exp_type]

            expectation = cls(kwargs)

            try:

                result = expectation.validate(df)

            except Exception as e:

                result = {
                    "success": False,
                    "observed_value": str(e)
                }

            results.append({
                "expectation_type": exp_type,
                "kwargs": kwargs,
                **result
            })

        return results