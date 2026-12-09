from fastapi import APIRouter

from app.api.routes import appointments, services, staff

api_router = APIRouter(prefix="/api")

api_router.include_router(appointments.router)
api_router.include_router(services.router)
api_router.include_router(staff.router)
