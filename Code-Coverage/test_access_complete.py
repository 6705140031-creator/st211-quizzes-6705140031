# Student: Min Thu Kha | Student ID: 6705140031
import pytest

from access import check_access


@pytest.mark.parametrize(
    "role, active, expected",
    [
        ("admin", True, "granted"),
        ("admin", False, "denied"),
        ("editor", True, "limited"),
        ("editor", False, "denied"),
        ("customer", True, "denied"),
        ("customer", False, "denied"),
    ],
)
def test_access_decision_table(role, active, expected):
    assert check_access(role, active) == expected
