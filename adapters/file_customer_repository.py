import os
import logging
from core.domain.customer import Customer
from core.ports.customer_repository import CustomerRepository


class FileCustomerRepository(CustomerRepository):
    DB_FOLDER = './database'
    DB_FILE = os.path.join(DB_FOLDER, 'customer-db.txt')

    def save(self, customer: Customer):
        """Saves the customer record to a text file."""
        os.makedirs(self.DB_FOLDER, exist_ok=True)

        with open(self.DB_FILE, "a") as f:
            f.write(customer.model_dump_json() + "\n")
        
        logging.info(f"Customer record saved for {customer.email}")