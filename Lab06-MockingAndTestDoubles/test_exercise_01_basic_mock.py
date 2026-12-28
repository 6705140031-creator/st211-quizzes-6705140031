# Student: Min Thu Kha | Student ID: 6705140031
from unittest.mock import Mock


def test_basic_mock_creates_child_mock_for_unknown_method():
    collaborator = Mock()
    result = collaborator.some_method()
    assert isinstance(result, Mock)


def test_basic_mock_accepts_arguments():
    collaborator = Mock()
    result = collaborator.process(1, 2, mode="safe")
    assert isinstance(result, Mock)
