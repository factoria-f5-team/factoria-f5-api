from datetime import date
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

AssetCategory = Literal["logo", "template", "photo", "guide"]


class AssetUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=120)
    category: AssetCategory | None = None
    file_url: str | None = Field(default=None, min_length=1)
    public_id: str | None = Field(default=None, min_length=1)


class AssetResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    category: AssetCategory
    file_url: str
    public_id: str | None = None
    created_at: date