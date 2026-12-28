# Student: Min Thu Kha | Student ID: 6705140031
import pytest

from validators import validate_age, validate_username


@pytest.mark.parametrize("username", ["", "ab", "name with spaces", "bad-name", None])
def test_invalid_usernames_are_rejected(username):
    with pytest.raises(ValueError):
        validate_username(username)


@pytest.mark.parametrize("age", [17, 121, -1, 18.5, True, "25"])
def test_invalid_ages_are_rejected(age):
    with pytest.raises(ValueError):
        validate_age(age)
