from typing import List, Optional
from fastapi import APIRouter, HTTPException, Path, Response, status
from app.schemas import AssetCreate, AssetResponse, AssetUpdate
from app.services import AssetService

router = APIRouter(prefix="/assets", tags=["Assets"])
asset_service = AssetService()


@router.post("/", response_model=AssetResponse, status_code=status.HTTP_201_CREATED)
def create_asset(asset_in: AssetCreate):
    return asset_service.create_asset(asset_in)


@router.get("/", response_model=List[AssetResponse])
def list_assets(
    asset_type: Optional[str] = None,
    is_active: Optional[bool] = None,
):
    return asset_service.get_assets(asset_type=asset_type, is_active=is_active)


@router.get("/{asset_id}", response_model=AssetResponse)
def retrieve_asset(asset_id: int = Path(..., ge=1, description="ID del asset")):
    asset = asset_service.get_asset_by_id(asset_id)
    if asset is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Asset con id {asset_id} no encontrado",
        )
    return asset


@router.patch("/{asset_id}", response_model=AssetResponse)
def patch_asset(
    asset_in: AssetUpdate,
    asset_id: int = Path(..., ge=1, description="ID del asset"),
):
    updated = asset_service.update_asset(asset_id, asset_in)
    if updated is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Asset con id {asset_id} no encontrado",
        )
    return updated


@router.delete("/{asset_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_asset(asset_id: int = Path(..., ge=1, description="ID del asset")):
    deleted = asset_service.delete_asset(asset_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Asset con id {asset_id} no encontrado",
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)