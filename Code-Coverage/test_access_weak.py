# Student: Min Thu Kha | Student ID: 6705140031
from access import check_access


def test_admin_active_is_granted():
    assert check_access("admin", True) == "granted"


def test_regular_user_is_denied():
    # This small suite demonstrates incomplete decision coverage.
    assert check_access("customer", False) == "denied"
