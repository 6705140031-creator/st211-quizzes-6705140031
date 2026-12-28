# Student: Min Thu Kha | Student ID: 6705140031
import pytest


@pytest.mark.xfail(reason="Demonstration of a documented unfinished behavior")
def test_legacy_rounding_behavior():
    actual = round(2.675, 2)
    assert actual == 2.68
