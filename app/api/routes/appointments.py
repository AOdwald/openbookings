import uuid
from datetime import date, datetime, UTC
from uuid import UUID

from fastapi import APIRouter

# TODO: Remove this later
from app.models.appointment_models import (
    AppointmentSlotResponse,
    AppointmentCreateRequest,
    AppointmentResponse,
    CustomerData,
)

router = APIRouter(prefix="/appointments", tags=["appointments"])


@router.get("")
async def get_appointments(service_id: UUID, date: date, staff_id: UUID | None = None):
    """
    Looks up all service appointments for a given date. Optionally, filters based on staff_id.

    :param service_id: Which service to retrieve appointments for.
    :param date: Which date to retrieve appointments for.
    :param staff_id: Optional staff member filter to filter appointments for.
    :return: List of appointments for a given date
    """

    return [
        AppointmentSlotResponse(
            staff_id=uuid.uuid4(),
            starts_at=datetime(2026, 11, 20, 9, 0, tzinfo=UTC),
            ends_at=datetime(2026, 11, 20, 9, 30, tzinfo=UTC),
        ),
        AppointmentSlotResponse(
            staff_id=uuid.uuid4(),
            starts_at=datetime(2026, 11, 20, 9, 0, tzinfo=UTC),
            ends_at=datetime(2026, 11, 20, 9, 30, tzinfo=UTC),
        ),
        AppointmentSlotResponse(
            staff_id=uuid.uuid4(),
            starts_at=datetime(2026, 11, 20, 9, 0, tzinfo=UTC),
            ends_at=datetime(2026, 11, 20, 9, 30, tzinfo=UTC),
        ),
    ]


# TODO: Auth
@router.get("/{appointment_id}")
async def get_appointment(appointment_id: UUID):
    """
    Looks up a specific appointment ID details.

    :param appointment_id: Appointment to look up.
    :return:
    """

    return AppointmentResponse(
        id=uuid.uuid4(),
        service_id=uuid.uuid4(),
        staff_id=uuid.uuid4(),
        starts_at=datetime(2026, 11, 20, 9, 0, tzinfo=UTC),
        ends_at=datetime(2026, 11, 20, 9, 30, tzinfo=UTC),
        customer_data=CustomerData(
            first_name="John",
            last_name="Doe",
            email="john.doe@fake.com",
            phone_number=123456789,
        ),
    )


@router.post("", status_code=201)
async def create_appointment(request: AppointmentCreateRequest):
    return uuid.uuid4()


# TODO: Auth
@router.delete("/{appointment_id}")
async def delete_appointment(appointment_id: int):
    pass
