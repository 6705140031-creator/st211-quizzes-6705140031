# Student: Min Thu Kha | Student ID: 6705140031
from unittest.mock import Mock


def test_return_value_repeats_one_static_response():
    service = Mock()
    service.fetch.return_value = "STATIC"
    assert [service.fetch(), service.fetch(), service.fetch()] == ["STATIC"] * 3


def test_function_side_effect_can_transform_argument():
    service = Mock()
    service.fetch.side_effect = lambda value: value.upper()
    assert service.fetch("hello") == "HELLO"
