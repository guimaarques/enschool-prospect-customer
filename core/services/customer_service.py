from core.domain.customer import Customer
from core.ports.customer_repository import CustomerRepository
from core.ports.notification_service import NotificationService


class CustomerService:
    def __init__(
        self,
        customer_repository: CustomerRepository,
        notification_service: NotificationService,
    ):
        self.customer_repository = customer_repository
        self.notification_service = notification_service

    def create_customer(self, customer: Customer):
        """Orchestrates the customer creation process."""
        self.notification_service.send_notification(
            customer_email=customer.email,
            subject="Welcome from FastAPI!",
            message="Hello World!"
        )
        self.customer_repository.save(customer)