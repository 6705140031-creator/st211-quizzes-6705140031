# Student: Min Thu Kha | Student ID: 6705140031
import smtplib


def send_notification(recipient: str, message: str) -> bool:
    if not recipient or not message:
        raise ValueError("Recipient and message are required")
    with smtplib.SMTP("mail.example.test", 25) as server:
        server.sendmail("noreply@example.test", recipient, message)
    return True
