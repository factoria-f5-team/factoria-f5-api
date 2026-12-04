from datetime import date
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

AssetCategory = Literal["logo", "template", "photo", "guide"]


class AssetBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    category: AssetCategory
    file_url: str = Field(..., min_length=1)
    public_id: str = Field(..., min_length=1)


class AssetCreate(AssetBase):
    pass


class AssetUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=120)
    category: AssetCategory | None = None
    file_url: str | None = Field(default=None, min_length=1)
    public_id: str | None = Field(default=None, min_length=1)


class AssetResponse(AssetBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: date