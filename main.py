import logging
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

from core.domain.customer import Customer
from core.services.customer_service import CustomerService
from adapters.file_customer_repository import FileCustomerRepository
from adapters.smtp_notification_service import SmtpNotificationService

logging.basicConfig(level=logging.INFO)

customer_repository = FileCustomerRepository()
notification_service = SmtpNotificationService()
customer_service = CustomerService(customer_repository, notification_service)

app = FastAPI(
    title="Customer API",
    description="An API to manage customers and send notifications.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/customers", status_code=status.HTTP_201_CREATED)
def create_customer(customer: Customer):
    try:
        logging.info(f"Received request to create customer: {customer.full_name}")
        customer_service.create_customer(customer)
        return {"message": f"Customer '{customer.full_name}' created successfully!"}
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An internal error occurred while processing the request."
        )

@app.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    return {"status": "ok"}