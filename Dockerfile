FROM python:3.11

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "-m", "src.data_validator.cli", "--config", "examples/suite.yaml", "--data", "examples/good_users.csv", "--output", "examples/report.json"]
# CMD ["python", "-m", "src.data_validator.cli", "--config", "examples/suite.yaml", "--data", "examples/users.csv", "--output", "examples/report.json"]