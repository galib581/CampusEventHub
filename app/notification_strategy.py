from abc import ABC, abstractmethod


class NotificationStrategy(ABC):
    """Behavioral Strategy Interface for pluggable notification channels."""

    @abstractmethod
    def send(self, recipient: str, message: str) -> bool:
        pass


class EmailNotification(NotificationStrategy):
    def __init__(self, smtp_gateway=None):
        self.smtp_gateway = smtp_gateway

    def send(self, recipient: str, message: str) -> bool:
        if self.smtp_gateway:
            return self.smtp_gateway.send_email(recipient, message)
        print(f"[EMAIL] To: {recipient} | {message}")
        return True


class SMSNotification(NotificationStrategy):
    def __init__(self, sms_client=None):
        self.sms_client = sms_client

    def send(self, recipient: str, message: str) -> bool:
        if self.sms_client:
            return self.sms_client.send_sms(recipient, message)
        print(f"[SMS] To: {recipient} | {message}")
        return True