# Student: Min Thu Kha | Student ID: 6705140031
import json
from pathlib import Path

import pytest

from validate import is_valid_login

JSON_FILE = Path(__file__).with_name("test_cases.json")
CASES = json.loads(JSON_FILE.read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", CASES, ids=["valid", "empty-user", "short-password"])
def test_login_with_json_scenarios(case):
    assert is_valid_login(case["username"], case["password"]) is case["expected"]


def test_json_data_file_contains_three_scenarios():
    assert len(CASES) == 3
