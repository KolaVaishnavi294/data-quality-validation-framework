# Data Quality Validation Framework

A reusable and extensible Data Quality Validation Framework built using Python and Pandas. This framework allows users to define data quality rules using declarative YAML configurations and validate datasets against those rules.

---

## Project Overview

This project is inspired by modern data quality frameworks such as Great Expectations and Deequ. It enables users to define data contracts using YAML files and automatically validate CSV datasets.

The framework generates machine-readable JSON reports that can be integrated with data pipelines, CI/CD workflows, and monitoring systems.

---

## Features

* Declarative YAML configuration
* CSV data connector
* In-memory Pandas DataFrame connector
* Validation engine with fault isolation
* JSON validation reports
* Command Line Interface (CLI)
* Pytest unit tests
* Docker support
* Docker Compose support

---

## Project Structure

```
data-quality-framework/
│
├── src/
│   └── data_validator/
│
├── tests/
│
├── examples/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Framework

```bash
python -m src.data_validator.cli \
--config examples/suite.yaml \
--data examples/users.csv \
--output examples/report.json
```

---

## Example Configuration

```yaml
dataset_name: users

expectations:
  - expectation_type: expect_column_to_not_be_null
    kwargs:
      column: id

  - expectation_type: expect_column_values_to_be_unique
    kwargs:
      column: id
```

---

## Supported Expectations

| Expectation                          | Description                  |
| ------------------------------------ | ---------------------------- |
| expect_column_to_not_be_null         | Checks for missing values    |
| expect_column_values_to_be_unique    | Checks duplicate values      |
| expect_column_values_to_be_of_type   | Validates data types         |
| expect_column_values_to_be_in_set    | Validates categorical values |
| expect_column_values_to_be_between   | Validates value ranges       |
| expect_column_mean_to_be_between     | Validates column mean        |
| expect_table_row_count_to_be_between | Validates row count          |

---

## JSON Report Example

```json
{
  "meta": {
    "timestamp": "2026-06-24T15:44:00",
    "dataset_name": "users",
    "overall_success": false
  },
  "results": []
}
```

---

## Running Tests

```bash
pytest -v
```

Example output:

```
tests/test_engine.py PASSED
tests/test_expectations.py PASSED
tests/test_row_count.py PASSED
tests/test_unique.py PASSED 
```

---

## Docker

Build and run the application:

```bash
docker-compose up
```

The generated report will be available inside:

```
examples/report.json
```

---

## Technologies Used

* Python 3.11
* Pandas
* PyYAML
* Pytest
* Docker
* Docker Compose

---

## Future Improvements

* Polars support
* Apache Spark connector
* Database connectors
* HTML reports
* Email alerts
* Logging support
* Parallel execution
* Custom expectation plugins

---

## Author

Developed as a Data Engineering project to demonstrate:

* Defensive Data Engineering
* Data Contracts
* Validation Framework Design
* Object-Oriented Programming
* Declarative Configuration
* Dockerized Data Pipelines
