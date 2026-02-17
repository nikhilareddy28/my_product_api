from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_create_product():
    response = client.post("/products/", json={
        "name": "Test Product",
        "description": "Test Desc",
        "price": 100.5,
        "stock_quantity": 5
    })
    assert response.status_code == 200
    assert "id" in response.json()

def test_get_product():
    create = client.post("/products/", json={
        "name": "Test2",
        "description": "Test Desc",
        "price": 200.5,
        "stock_quantity": 10
    })

    product_id = create.json()["id"]

    response = client.get(f"/products/{product_id}")
    assert response.status_code == 200
