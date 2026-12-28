# Student: Min Thu Kha | Student ID: 6705140031
import pytest

from mathutils import factorial


@pytest.mark.parametrize(
    "number, expected",
    [(0, 1), (1, 1), (2, 2), (3, 6), (4, 24), (5, 120)],
)
def test_factorial_values(number, expected):
    assert factorial(number) == expected


def test_negative_factorial_raises_value_error():
    with pytest.raises(ValueError, match="negative"):
        factorial(-1)
