from abc import ABC, abstractmethod


class NotificationService(ABC):
    @abstractmethod
    def send_notification(self, customer_email: str, subject: str, message: str):
        """Sends a notification."""
        pass