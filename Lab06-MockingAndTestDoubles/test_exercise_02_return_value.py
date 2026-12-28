# Student: Min Thu Kha | Student ID: 6705140031
from unittest.mock import Mock


def test_return_value_is_fixed_for_each_call():
    service = Mock()
    service.get_status.return_value = "READY"
    assert service.get_status() == "READY"
    assert service.get_status() == "READY"


def test_return_value_can_be_a_different_data_type():
    service = Mock()
    service.get_count.return_value = 7
    assert service.get_count() == 7
