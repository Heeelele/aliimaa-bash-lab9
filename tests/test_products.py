
import pytest
from unittest.mock import patch

from app import create_app
from database import db
from models import Product


@pytest.fixture
def client():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
    })

    with app.test_client() as client:
        yield client


# TEST 1: Бүтээгдэхүүн бүртгэх
def test_create_product(client):
    response = client.post("/api/products", json={
        "name": "Laptop",
        "price": 2500000,
        "description": "Dell Laptop"
    })

    assert response.status_code == 201
    assert response.get_json()["product"]["name"] == "Laptop"


# TEST 2: Бүтээгдэхүүн авах
def test_get_product(client):
    created = client.post("/api/products", json={
        "name": "Laptop",
        "price": 2500000
    })

    product_id = created.get_json()["product"]["id"]
    response = client.get(f"/api/products/{product_id}")

    assert response.status_code == 200
    assert response.get_json()["product"]["name"] == "Laptop"


# TEST 3: Бүтээгдэхүүн шинэчлэх
def test_update_product(client):
    created = client.post("/api/products", json={
        "name": "Laptop",
        "price": 2500000
    })

    product_id = created.get_json()["product"]["id"]

    response = client.put(
        f"/api/products/{product_id}",
        json={"price": 2800000}
    )

    assert response.status_code == 200
    assert response.get_json()["product"]["price"] == 2800000


# TEST 4: Хоосон нэр
def test_empty_name(client):
    response = client.post("/api/products", json={
        "name": "",
        "price": 1000
    })

    assert response.status_code == 400


# TEST 5: Сөрөг үнэ
def test_negative_price(client):
    response = client.post("/api/products", json={
        "name": "Laptop",
        "price": -5000
    })

    assert response.status_code == 400


# TEST 6: Хоосон JSON
def test_empty_json(client):
    response = client.post("/api/products", json={})

    assert response.status_code == 400


# TEST 7: Байхгүй бүтээгдэхүүн
def test_product_not_found(client):
    response = client.get("/api/products/999")

    assert response.status_code == 404


# TEST 8: Байхгүй API endpoint
def test_endpoint_not_found(client):
    response = client.get("/api/unknown")

    assert response.status_code == 404


# TEST 9: Байхгүй бүтээгдэхүүн шинэчлэх
def test_update_not_found(client):
    response = client.put(
        "/api/products/999",
        json={"price": 5000}
    )

    assert response.status_code == 404


# TEST 10: Өгөгдлийн сангийн алдаа
def test_database_error(client):
    with patch(
        "services.product_service.db.session.commit",
        side_effect=RuntimeError("Test database error")
    ):
        response = client.post("/api/products", json={
            "name": "Laptop",
            "price": 1000
        })

    assert response.status_code == 500
    assert response.get_json()["status_code"] == 500

    with client.application.app_context():
        assert Product.query.count() == 0


# TEST 11: HTML 404 хуудас
def test_html_404(client):
    response = client.get("/unknown")

    assert response.status_code == 404
    assert "text/html" in response.content_type


# TEST 12: Буруу үнээр шинэчлэх
def test_update_invalid_price(client):
    created = client.post("/api/products", json={
        "name": "Laptop",
        "price": 2500000
    })

    product_id = created.get_json()["product"]["id"]

    response = client.put(
        f"/api/products/{product_id}",
        json={"price": -1000}
    )

    assert response.status_code == 400

    response = client.get(f"/api/products/{product_id}")
    assert response.get_json()["product"]["price"] == 2500000
