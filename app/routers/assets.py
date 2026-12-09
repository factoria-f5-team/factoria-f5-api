from fastapi import APIRouter, status

from app.schemas.asset import AssetCreate, AssetResponse, AssetUpdate
from app.services import asset_service

router = APIRouter(prefix="/assets", tags=["assets"])


@router.get("", response_model=list[AssetResponse])
def list_assets():
    return asset_service.get_all_assets()


@router.get("/{asset_id}", response_model=AssetResponse)
def retrieve_asset(asset_id: int):
    return asset_service.get_asset_by_id(asset_id)


@router.post("", response_model=AssetResponse, status_code=status.HTTP_201_CREATED)
def create_asset(payload: AssetCreate):
    return asset_service.create_asset(payload)


@router.patch("/{asset_id}", response_model=AssetResponse)
def update_asset(asset_id: int, payload: AssetUpdate):
    return asset_service.update_asset(asset_id, payload)


@router.delete("/{asset_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_asset(asset_id: int):
    asset_service.delete_asset(asset_id)