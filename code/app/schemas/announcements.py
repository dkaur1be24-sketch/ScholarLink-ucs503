
import uuid
from datetime import datetime

from pydantic import BaseModel, Field, field_validator


class AnnouncementCreate(BaseModel):

    title: str = Field(
        min_length=1,
        max_length=255
    )

    content: str = Field(
        min_length=1
    )

    @field_validator("title", "content")
    @classmethod
    def reject_blank_text(cls, value: str) -> str:

        value = value.strip()

        if not value:
            raise ValueError("This field must not be blank")

        return value


class AnnouncementOut(BaseModel):

    id: uuid.UUID
    title: str
    content: str
    created_by_id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
