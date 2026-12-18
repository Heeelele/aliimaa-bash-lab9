
import pytest
from unittest.mock import patch
from flask import abort

from app import create_app
from exceptions.base import (
    AppError,
    ValidationError,
    NotFoundError,
    DatabaseError
)
from utils.error_handler import handle_errors


@pytest.fixture
def client():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
    })

    errors = {
        "validation": ValidationError("Invalid data"),
        "not-found": NotFoundError("Product", 999),
        "database": DatabaseError("Database error"),
        "app": AppError("Application error")
    }

    @app.route("/api/test/<kind>")
    @app.route("/test/<kind>")
    def test_error(kind):
        if kind == "500":
            abort(500)
        raise errors[kind]

    @app.route("/api/test/value-error")
    @handle_errors
    def value_error():
        raise ValueError("Invalid value")

    @app.route("/api/test/unexpected-error")
    @handle_errors
    def unexpected_error():
        raise RuntimeError("Unexpected error")

    with app.test_client() as client:
        yield client


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200


@pytest.mark.parametrize("prefix", ["/api/test", "/test"])
@pytest.mark.parametrize("kind,status", [
    ("validation", 400),
    ("not-found", 404),
    ("database", 500),
    ("app", 500),
    ("500", 500)
])
def test_global_errors(client, prefix, kind, status):
    response = client.get(f"{prefix}/{kind}")
    assert response.status_code == status

    if prefix == "/api/test":
        assert response.is_json
    else:
        assert "text/html" in response.content_type


def test_value_error(client):
    response = client.get("/api/test/value-error")
    assert response.status_code == 400


def test_unexpected_error(client):
    response = client.get("/api/test/unexpected-error")
    assert response.status_code == 500


def test_invalid_description(client):
    response = client.post("/api/products", json={
        "name": "Laptop",
        "price": 1000,
        "description": 123
    })
    assert response.status_code == 400


def create_product(client):
    response = client.post("/api/products", json={
        "name": "Laptop",
        "price": 1000
    })
    assert response.status_code == 201
    return response.get_json()["product"]["id"]


@pytest.mark.parametrize("data", [
    {},
    {"id": 100},
    {"name": ""},
    {"description": 123}
])
def test_invalid_update(client, data):
    product_id = create_product(client)

    response = client.put(
        f"/api/products/{product_id}",
        json=data
    )

    assert response.status_code == 400


def test_update_name_description(client):
    product_id = create_product(client)

    response = client.put(
        f"/api/products/{product_id}",
        json={
            "name": "New Laptop",
            "description": "Updated"
        }
    )

    assert response.status_code == 200
    assert response.get_json()["product"]["name"] == "New Laptop"


def test_get_database_error(client):
    with patch(
        "services.product_service.db.session.get",
        side_effect=RuntimeError("Database error")
    ):
        response = client.get("/api/products/1")

    assert response.status_code == 500


def test_update_database_error(client):
    product_id = create_product(client)

    with patch(
        "services.product_service.db.session.commit",
        side_effect=RuntimeError("Database error")
    ):
        response = client.put(
            f"/api/products/{product_id}",
            json={"price": 2000}
        )

    assert response.status_code == 500
