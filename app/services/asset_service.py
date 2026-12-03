from datetime import datetime, timezone
from typing import List, Optional
from app.schemas import AssetCreate, AssetResponse, AssetUpdate


class AssetService:
    def __init__(self, db=None):
        self.db = db
        self._assets: dict[int, AssetResponse] = {}
        self._next_id = 1

    def create_asset(self, asset_in: AssetCreate) -> AssetResponse:
        clean_name = asset_in.name.strip()
        clean_type = asset_in.asset_type.strip().lower()

        asset = AssetResponse(
            id=self._next_id,
            name=clean_name,
            asset_type=clean_type,
            url=asset_in.url,
            value=asset_in.value,
            is_active=asset_in.is_active,
            created_at=datetime.now(timezone.utc),
        )
        self._assets[self._next_id] = asset
        self._next_id += 1
        return asset

    def get_assets(
        self,
        asset_type: Optional[str] = None,
        is_active: Optional[bool] = None,
    ) -> List[AssetResponse]:
        items = list(self._assets.values())

        if asset_type is not None:
            normalized_type = asset_type.strip().lower()
            items = [item for item in items if item.asset_type == normalized_type]

        if is_active is not None:
            items = [item for item in items if item.is_active == is_active]

        return items

    def get_asset_by_id(self, asset_id: int) -> Optional[AssetResponse]:
        return self._assets.get(asset_id)

    def update_asset(self, asset_id: int, asset_in: AssetUpdate) -> Optional[AssetResponse]:
        existing = self._assets.get(asset_id)
        if existing is None:
            return None

        updates = asset_in.model_dump(exclude_unset=True)

        if "name" in updates and updates["name"] is not None:
            updates["name"] = updates["name"].strip()
        if "asset_type" in updates and updates["asset_type"] is not None:
            updates["asset_type"] = updates["asset_type"].strip().lower()

        updated_asset = existing.model_copy(update=updates)
        self._assets[asset_id] = updated_asset
        return updated_asset

    def delete_asset(self, asset_id: int) -> bool:
        # Si usas SQLAlchemy/ORM, aquí buscarías el registro, harías db.delete(obj) y db.commit()
        removed = self._assets.pop(asset_id, None)
        return removed is not None