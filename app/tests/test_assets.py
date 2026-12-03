from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_assets_crud_status_and_responses():
    # 1. Crear -> 201
    create_res = client.post(
        "/assets/",
        json={
            "name": "Banner inicio",
            "asset_type": "image",
            "url": "https://example.com/banner.png",
            "value": 10.0,
            "is_active": True,
        },
    )
    assert create_res.status_code == 201
    created = create_res.json()
    asset_id = created["id"]
    assert created["name"] == "Banner inicio"
    assert "created_at" in created

    # 2. Listar -> 200
    list_res = client.get("/assets/")
    assert list_res.status_code == 200
    assert any(item["id"] == asset_id for item in list_res.json())

    # 3. Obtener por ID -> 200 y luego 404 inexistente
    get_res = client.get(f"/assets/{asset_id}")
    assert get_res.status_code == 200
    assert get_res.json()["id"] == asset_id

    missing_res = client.get("/assets/999999")
    assert missing_res.status_code == 404

    # 4. Actualizar -> 200
    patch_res = client.patch(f"/assets/{asset_id}", json={"value": 42.5})
    assert patch_res.status_code == 200
    assert patch_res.json()["value"] == 42.5

    # 5. Eliminar -> 204 y luego 404
    delete_res = client.delete(f"/assets/{asset_id}")
    assert delete_res.status_code == 204
    assert delete_res.content == b""

    after_delete_res = client.get(f"/assets/{asset_id}")
    assert after_delete_res.status_code == 404