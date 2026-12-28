# Student: Min Thu Kha | Student ID: 6705140031
import pytest

from discount import final_price


@pytest.mark.parametrize(
    "price, percent, expected",
    [(100, 10, 90), (250, 20, 200), (80, 50, 40)],
    ids=["ten-percent", "twenty-percent", "half-price"],
)
def test_discount_with_readable_ids(price, percent, expected):
    assert final_price(price, percent) == expected
