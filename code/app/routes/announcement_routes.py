
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.core.deps import get_current_user, require_role
from app.core.enums import UserRole
from app.models.user import User

from app.repositories.announcement_repository import (
    AnnouncementRepository
)

from app.schemas.announcements import (
    AnnouncementCreate,
    AnnouncementOut
)

from app.services.announcement_service import AnnouncementService


router = APIRouter(
    prefix="/announcements",
    tags=["announcements"]
)


def get_announcement_service(
    db: Session = Depends(get_db)
) -> AnnouncementService:

    return AnnouncementService(
        AnnouncementRepository(db)
    )


# ADMIN ONLY: CREATE ANNOUNCEMENT

@router.post(
    "",
    response_model=AnnouncementOut,
    status_code=status.HTTP_201_CREATED
)
def create_announcement(
    payload: AnnouncementCreate,

    current_admin: User = Depends(
        require_role(UserRole.ADMIN)
    ),

    announcement_service: AnnouncementService = Depends(
        get_announcement_service
    )
):

    return announcement_service.create_announcement(
        title=payload.title,
        content=payload.content,
        created_by_id=current_admin.id
    )


# ALL AUTHENTICATED USERS: VIEW ANNOUNCEMENTS

@router.get(
    "",
    response_model=list[AnnouncementOut]
)
def list_announcements(
    current_user: User = Depends(get_current_user),

    announcement_service: AnnouncementService = Depends(
        get_announcement_service
    )
):

    # All authenticated roles can see announcements.
    # No administrator exclusion is applied.

    return announcement_service.list_announcements()
