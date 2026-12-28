# Student: Min Thu Kha | Student ID: 6705140031
import pytest


@pytest.mark.parametrize("currency", ["THB", "USD"])
@pytest.mark.parametrize("amount", [10, 20, 50])
def test_positive_amounts_have_supported_currency(amount, currency):
    assert amount > 0
    assert currency in {"THB", "USD"}
