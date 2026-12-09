from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

RequestType = Literal["poster", "post", "newsletter"]
RequestStatus = Literal["pending", "accepted", "not_completed", "completed"]


class RequestCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=150)
    type: RequestType
    briefing: str = Field(..., min_length=1)
    due_date: date
    requester_name: str = Field(..., min_length=1, max_length=120)
    requester_email: str = Field(..., min_length=5, max_length=160)


class RequestUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str | None = Field(default=None, min_length=1, max_length=150)
    type: RequestType | None = None
    briefing: str | None = Field(default=None, min_length=1)
    due_date: date | None = None
    requester_name: str | None = Field(
        default=None, min_length=1, max_length=120
    )
    requester_email: str | None = Field(
        default=None, min_length=5, max_length=160
    )
    image_url: str | None = None
    image_public_id: str | None = None
    status: RequestStatus | None = None
    assignee_id: int | None = None
