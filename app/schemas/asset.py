from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict

# 1. Campos compartidos
class AssetBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="Nombre del activo")
    asset_type: str = Field(..., examples=["image", "video", "document", "hardware"])
    url: Optional[str] = Field(None, description="Ruta o enlace al recurso")
    value: float = Field(default=0.0, ge=0, description="Valor o tamaño numérico")
    is_active: bool = True

# 2. Esquema para crear un asset (POST)
class AssetCreate(AssetBase):
    pass

# 3. Esquema para actualizar un asset (PATCH/PUT)
class AssetUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    asset_type: Optional[str] = None
    url: Optional[str] = None
    value: Optional[float] = Field(None, ge=0)
    is_active: Optional[bool] = None

# 4. Esquema de salida / lectura (GET)
class AssetResponse(AssetBase):
    id: int
    created_at: datetime

    # Permite leer datos directamente desde objetos de base de datos (SQLAlchemy, etc.)
    model_config = ConfigDict(from_attributes=True)