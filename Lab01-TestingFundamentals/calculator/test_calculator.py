# Student: Min Thu Kha | Student ID: 6705140031
import pytest

from calculator import add, divide, multiply, subtract


def test_add_with_positive_and_negative_values():
    # Arrange
    first, second = 14, -4
    # Act
    result = add(first, second)
    # Assert
    assert result == 10


def test_subtract_returns_difference():
    assert subtract(18, 7) == 11


def test_multiply_handles_zero():
    assert multiply(9, 0) == 0


def test_divide_returns_quotient():
    assert divide(21, 3) == 7


def test_divide_by_zero_raises_value_error():
    with pytest.raises(ValueError, match="must not be zero"):
        divide(10, 0)
