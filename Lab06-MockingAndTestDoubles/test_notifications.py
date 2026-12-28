# Student: Min Thu Kha | Student ID: 6705140031
from unittest.mock import MagicMock, patch
import pytest

from notifications import send_notification


def test_notification_sends_message_through_smtp_mock():
    with patch("notifications.smtplib.SMTP") as smtp_class:
        server = MagicMock()
        smtp_class.return_value.__enter__.return_value = server
        result = send_notification("student@example.test", "Lab submitted")
    assert result is True
    server.sendmail.assert_called_once_with(
        "noreply@example.test", "student@example.test", "Lab submitted"
    )


def test_notification_rejects_missing_recipient_before_smtp_call():
    with patch("notifications.smtplib.SMTP") as smtp_class:
        with pytest.raises(ValueError, match="required"):
            send_notification("", "hello")
        smtp_class.assert_not_called()
