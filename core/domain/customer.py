from pydantic import BaseModel, EmailStr


class Customer(BaseModel):
    full_name: str
    telephone: str
    email: EmailStr