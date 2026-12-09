from fastapi import HTTPException, UploadFile, status

from app.database.connection import get_connection
from app.repositories import asset_repository
from app.schemas.asset import AssetCategory, AssetUpdate
from app.services.cloudinary_service import delete_file, upload_file


def get_all_assets() -> list[dict]:
    with get_connection() as conn:
        return asset_repository.get_all_assets(conn)


def get_asset_by_id(asset_id: int) -> dict:
    with get_connection() as conn:
        asset = asset_repository.get_asset_by_id(conn, asset_id)
        if not asset:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Asset not found",
            )
        return asset


def create_asset(title: str, category: AssetCategory, file: UploadFile) -> dict:
    uploaded = upload_file(file, folder="factoria-f5/assets")
    data = {
        "title": title.strip(),
        "category": category,
        "file_url": uploaded["url"],
        "public_id": uploaded["public_id"],
    }
    try:
        with get_connection() as conn:
            created = asset_repository.create_asset(conn, data)
            conn.commit()
            return created
    except Exception:
        delete_file(uploaded["public_id"])
        raise


def update_asset(asset_id: int, payload: AssetUpdate) -> dict:
    updates = payload.model_dump(exclude_unset=True)
    with get_connection() as conn:
        existing = asset_repository.get_asset_by_id(conn, asset_id)
        if not existing:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Asset not found",
            )
        updated = asset_repository.update_asset(conn, asset_id, updates)
        conn.commit()
        return updated


def delete_asset(asset_id: int) -> None:
    with get_connection() as conn:
        existing = asset_repository.get_asset_by_id(conn, asset_id)
        if not existing:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Asset not found",
            )
        delete_file(existing.get("public_id"))
        asset_repository.delete_asset(conn, asset_id)
        conn.commit()