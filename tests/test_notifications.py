from unittest.mock import MagicMock
from app.notification_strategy import NotificationStrategy, EmailNotification, SMSNotification


def test_email_notification_default_returns_true():
    notifier = EmailNotification()
    assert notifier.send("student@ruet.ac.bd", "Welcome!") is True


def test_email_notification_calls_mock_gateway():
    mock_smtp = MagicMock()
    mock_smtp.send_email.return_value = True
    notifier = EmailNotification(smtp_gateway=mock_smtp)

    assert notifier.send("student@ruet.ac.bd", "Ticket Issued") is True
    mock_smtp.send_email.assert_called_once_with("student@ruet.ac.bd", "Ticket Issued")


def test_sms_notification_default_returns_true():
    notifier = SMSNotification()
    assert notifier.send("+8801700000000", "Reminder!") is True


def test_sms_notification_calls_mock_client():
    mock_sms = MagicMock()
    mock_sms.send_sms.return_value = True
    notifier = SMSNotification(sms_client=mock_sms)

    assert notifier.send("+8801700000000", "Cancelled") is True
    mock_sms.send_sms.assert_called_once_with("+8801700000000", "Cancelled")


def test_strategy_polymorphism_interface():
    assert issubclass(EmailNotification, NotificationStrategy)
    assert issubclass(SMSNotification, NotificationStrategy)