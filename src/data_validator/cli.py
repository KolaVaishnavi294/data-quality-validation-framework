import argparse
import json
import sys

from src.data_validator.config_loader import load_config
from src.data_validator.engine import ValidationEngine
from src.data_validator.report import generate_report
from src.data_validator.connectors.csv_connector import CSVConnector

def main():

    parser = argparse.ArgumentParser()

    parser.add_argument("--config", required=True)

    parser.add_argument("--data", required=True)

    parser.add_argument("--output")

    args = parser.parse_args()

    config = load_config(args.config)

    connector = CSVConnector(args.data)

    engine = ValidationEngine(config, connector)

    results = engine.run()

    report = generate_report(
        config["dataset_name"],
        results
    )

    # print(report)
    # for result in report["results"]:
     #   print(type(result["success"]))
      #  print(type(result["observed_value"]))

    output = json.dumps(
            report,
            indent=2,
            default=str
        )

    if args.output:

        with open(args.output, "w") as file:
            file.write(output)

    else:
        print(output)

    if report["meta"]["overall_success"]:
        sys.exit(0)

    sys.exit(1)

if __name__ == "__main__":
    main()