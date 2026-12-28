# Student: Min Thu Kha | Student ID: 6705140031
import pytest


def test_float_sum_uses_approximate_comparison():
    assert 0.1 + 0.2 == pytest.approx(0.3)


def test_measurement_with_relative_tolerance():
    measured = 9.999
    assert measured == pytest.approx(10.0, abs=0.002)
