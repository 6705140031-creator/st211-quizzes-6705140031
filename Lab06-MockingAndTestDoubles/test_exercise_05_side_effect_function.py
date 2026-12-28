# Student: Min Thu Kha | Student ID: 6705140031
from unittest.mock import Mock


def double(value):
    return value * 2


def test_side_effect_function_uses_call_argument():
    service = Mock()
    service.calculate.side_effect = double
    assert service.calculate(5) == 10
    assert service.calculate(12) == 24
