
"""
AnnouncementService:
Contains the business logic for announcements.
"""

import uuid

from app.models.announcements import Announcement
from app.repositories.announcement_repository import AnnouncementRepository


class AnnouncementService:

    def __init__(
        self,
        announcement_repository: AnnouncementRepository
    ):
        self.announcements = announcement_repository

    def create_announcement(
        self,
        *,
        title: str,
        content: str,
        created_by_id: uuid.UUID
    ) -> Announcement:

        return self.announcements.create(
            title=title,
            content=content,
            created_by_id=created_by_id
        )

    def list_announcements(self) -> list[Announcement]:

        return self.announcements.list_all()
