# Student: Min Thu Kha | Student ID: 6705140031
import csv
from pathlib import Path

from validate import is_valid_login

DATA_FILE = Path(__file__).with_name("logins.csv")


def load_cases():
    with DATA_FILE.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def test_login_results_from_csv():
    for row in load_cases():
        expected = row["valid"] == "True"
        assert is_valid_login(row["username"], row["password"]) is expected
