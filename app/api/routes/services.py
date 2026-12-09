from uuid import UUID

from fastapi import APIRouter

router = APIRouter(prefix="/services", tags=["services"])


@router.get("")
async def get_services():
    """
    Gets all services offered by the shop.

    :return:
    """

    pass


# TODO: Auth
@router.put("")
async def create_service():
    """
    Creates a new service.

    :return:
    """


# TODO: Auth
@router.post("/{service_id}")
async def update_service(service_id: UUID):
    """
    Updates a service.

    :param service_id:
    :return:
    """

    pass


# TODO: Auth
@router.delete("/{service_id}")
async def delete_service(service_id: UUID):
    """
    Deletes a service.
    :param service_id:
    :return:
    """
    pass
