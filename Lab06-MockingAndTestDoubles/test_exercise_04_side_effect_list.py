# Student: Min Thu Kha | Student ID: 6705140031
from unittest.mock import Mock
import pytest


def test_side_effect_list_returns_values_in_sequence():
    service = Mock()
    service.fetch.side_effect = ["A", "B", "C"]
    assert [service.fetch(), service.fetch(), service.fetch()] == ["A", "B", "C"]


def test_side_effect_list_raises_stop_iteration_when_exhausted():
    service = Mock()
    service.fetch.side_effect = ["only-one"]
    assert service.fetch() == "only-one"
    with pytest.raises(StopIteration):
        service.fetch()
