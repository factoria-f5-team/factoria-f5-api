from fastapi import APIRouter, File, Form, UploadFile, status

from app.schemas.asset import AssetCategory, AssetResponse, AssetUpdate
from app.services import asset_service

router = APIRouter(prefix="/assets", tags=["assets"])


@router.get("", response_model=list[AssetResponse])
def list_assets():
    return asset_service.get_all_assets()


@router.get("/{asset_id}", response_model=AssetResponse)
def retrieve_asset(asset_id: int):
    return asset_service.get_asset_by_id(asset_id)


@router.post("", response_model=AssetResponse, status_code=status.HTTP_201_CREATED)
def create_asset(
    title: str = Form(..., min_length=1, max_length=120),
    category: AssetCategory = Form(...),
    file: UploadFile = File(...),
):
    return asset_service.create_asset(title=title, category=category, file=file)


@router.patch("/{asset_id}", response_model=AssetResponse)
def update_asset(asset_id: int, payload: AssetUpdate):
    return asset_service.update_asset(asset_id, payload)


@router.delete("/{asset_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_asset(asset_id: int):
    asset_service.delete_asset(asset_id)