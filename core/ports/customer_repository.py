from abc import ABC, abstractmethod
from core.domain.customer import Customer


class CustomerRepository(ABC):
    @abstractmethod
    def save(self, customer: Customer):
        """Saves a customer record."""
        pass