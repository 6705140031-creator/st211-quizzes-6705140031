# Student: Min Thu Kha | Student ID: 6705140031
import pytest

from discount import apply_discount


@pytest.mark.parametrize(
    "price, percent, expected",
    [(100, 0, 100), (100, 10, 90), (80, 25, 60), (50, 100, 0)],
)
def test_discount_scenarios(price, percent, expected):
    assert apply_discount(price, percent) == expected


@pytest.mark.parametrize("percent", [-1, 101])
def test_invalid_discount_percent_is_rejected(percent):
    with pytest.raises(ValueError, match="between 0 and 100"):
        apply_discount(100, percent)
