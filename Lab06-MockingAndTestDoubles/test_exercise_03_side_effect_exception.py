# Student: Min Thu Kha | Student ID: 6705140031
from unittest.mock import Mock
import pytest


def test_side_effect_can_raise_an_exception():
    service = Mock()
    service.login.side_effect = ValueError("Invalid credentials")
    with pytest.raises(ValueError, match="Invalid credentials"):
        service.login()


def test_wrong_expected_exception_does_not_match():
    service = Mock()
    service.login.side_effect = RuntimeError("Service unavailable")
    with pytest.raises(RuntimeError, match="unavailable"):
        service.login()
