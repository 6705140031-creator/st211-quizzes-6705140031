# Student: Min Thu Kha | Student ID: 6705140031
import pytest


@pytest.mark.smoke
def test_application_name_is_not_empty():
    app_name = "Wardrobe Planner"
    assert app_name


@pytest.mark.smoke
@pytest.mark.regression
def test_price_total_remains_correct():
    prices = [25, 30, 45]
    assert sum(prices) == 100


@pytest.mark.slow
def test_large_collection_can_be_counted():
    records = list(range(10_000))
    assert len(records) == 10_000
