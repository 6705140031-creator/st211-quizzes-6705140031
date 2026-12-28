# Student: Min Thu Kha | Student ID: 6705140031
import pytest

from validators import validate_age, validate_username


@pytest.mark.parametrize("username", ["min_kha", "student2026", "abc"])
def test_valid_usernames_are_accepted(username):
    assert validate_username(username) is True


@pytest.mark.parametrize("age", [18, 35, 120])
def test_valid_ages_are_accepted(age):
    assert validate_age(age) is True
