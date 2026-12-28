# Student: Min Thu Kha | Student ID: 6705140031
from unittest.mock import Mock, call


def test_mock_tracks_call_count_arguments_and_order():
    audit = Mock()
    audit.record("login", "min")
    audit.record("logout", "min")
    assert audit.record.call_count == 2
    assert audit.record.call_args_list == [
        call("login", "min"),
        call("logout", "min"),
    ]
