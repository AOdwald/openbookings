from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class AppointmentSlotResponse(BaseModel):
    staff_id: UUID
    starts_at: datetime
    ends_at: datetime


class AppointmentResponse(BaseModel):
    id: UUID
    staff_id: UUID
    service_id: UUID
    starts_at: datetime
    ends_at: datetime
    customer_data: CustomerData


class AppointmentCreateRequest(BaseModel):
    staff_id: UUID
    service_id: UUID
    starts_at: datetime
    ends_at: datetime
    customer_data: CustomerData


class CustomerData(BaseModel):
    first_name: str
    last_name: str
    phone_number: int
    email: str
