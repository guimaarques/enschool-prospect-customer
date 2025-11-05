import smtplib
import logging
from email.mime.text import MIMEText
from core.ports.notification_service import NotificationService


class SmtpNotificationService(NotificationService):
    def send_notification(self, customer_email: str, subject: str, message: str):
        """Sends a welcome email to the customer via SMTP."""
        msg = MIMEText(message)
        msg["From"] = "school@test.com"
        msg["To"] = customer_email
        msg["Subject"] = subject

        with smtplib.SMTP("mailhog", 1025) as server:
            server.sendmail("school@test.com", [customer_email], msg.as_string())
        
        logging.info(f"Email sent to {customer_email}")