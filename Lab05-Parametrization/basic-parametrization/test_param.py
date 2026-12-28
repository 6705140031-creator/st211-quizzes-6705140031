# Student: Min Thu Kha | Student ID: 6705140031
import pytest

from mathutils import is_even


@pytest.mark.parametrize("number", [2, 4, 6, 100])
def test_even_values(number):
    assert is_even(number) is True


@pytest.mark.parametrize("number", [1, 3, 5, 99])
def test_odd_values(number):
    assert is_even(number) is False
