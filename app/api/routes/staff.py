from uuid import UUID

from fastapi import APIRouter

router = APIRouter(prefix="/staff", tags=["staff"])


@router.get("")
async def get_staff():
    """
    Retrieves list of all staff.

    :return:
    """
    pass


@router.get("/{staff_id}")
async def get_staff_member(staff_id: UUID):
    """
    Retrieves details of a staff member.

    :param staff_id:
    :return:
    """
    pass


@router.post("")
async def create_staff(staff_id: UUID):
    """
    Creates a new staff member.

    :param staff_id:
    :return:
    """
    pass


@router.put("/{staff_id}")
async def update_staff(staff_id: UUID):
    """
    Updates a staff member.

    :param staff_id:
    :return:
    """
    pass


@router.delete("/{staff_id}")
async def delete_staff_member(staff_id: UUID):
    """
    Deletes a staff member.

    :param staff_id:
    :return:
    """
    pass
