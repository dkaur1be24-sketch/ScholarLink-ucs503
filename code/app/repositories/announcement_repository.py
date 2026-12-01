
"""
AnnouncementRepository:
Handles all database operations related to announcements.
"""


import uuid

from sqlalchemy.orm import Session

from app.models.announcements import Announcement


class AnnouncementRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        *,
        title: str,
        content: str,
        created_by_id: uuid.UUID
    ) -> Announcement:

        announcement = Announcement(
            title=title,
            content=content,
            created_by_id=created_by_id
        )

        self.db.add(announcement)
        self.db.commit()
        self.db.refresh(announcement)

        return announcement

    def list_all(self) -> list[Announcement]:

        return (
            self.db.query(Announcement)
            .order_by(
                Announcement.created_at.desc(),
                Announcement.id.desc()
            )
            .all()
        )
