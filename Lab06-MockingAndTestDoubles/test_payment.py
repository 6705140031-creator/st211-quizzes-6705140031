# Student: Min Thu Kha | Student ID: 6705140031
from unittest.mock import Mock
import pytest

from payment import OrderProcessor


def test_order_processor_uses_injected_gateway():
    gateway = Mock()
    gateway.charge.return_value = "TX-100"
    processor = OrderProcessor(gateway)
    assert processor.process(250) == "Processed:TX-100"
    gateway.charge.assert_called_once_with(250)


def test_invalid_payment_does_not_call_gateway():
    gateway = Mock()
    processor = OrderProcessor(gateway)
    with pytest.raises(ValueError, match="positive"):
        processor.process(0)
    gateway.charge.assert_not_called()
