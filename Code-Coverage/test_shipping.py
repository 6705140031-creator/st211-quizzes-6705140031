# Student: Min Thu Kha | Student ID: 6705140031
from shipping import calculate_shipping


def test_standard_shipping_example():
    assert calculate_shipping(5) == 10


def test_express_shipping_example():
    assert calculate_shipping(5, express=True) == 15
