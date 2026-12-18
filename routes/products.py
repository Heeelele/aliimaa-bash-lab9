# routes/products.py

from flask import Blueprint, request, jsonify
from services.product_service import ProductService
from utils.error_handler import handle_errors
from exceptions.base import ValidationError


products_bp = Blueprint("products", __name__)


@products_bp.route("/api/products", methods=["POST"])
@handle_errors
def create_product():
    """Шинэ бүтээгдэхүүн үүсгэх"""

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        raise ValidationError("JSON өгөгдөл шаардлагатай")

    product = ProductService.create_product(
        name=data.get("name"),
        price=data.get("price"),
        description=data.get("description")
    )

    return jsonify({
        "message": "Бүтээгдэхүүн амжилттай үүслээ",
        "product": product.to_dict()
    }), 201


@products_bp.route("/api/products/<int:product_id>", methods=["GET"])
@handle_errors
def get_product(product_id):
    """Бүтээгдэхүүн авах"""

    product = ProductService.get_product(product_id)

    return jsonify({
        "product": product.to_dict()
    }), 200


@products_bp.route("/api/products/<int:product_id>", methods=["PUT"])
@handle_errors
def update_product(product_id):
    """Бүтээгдэхүүн шинэчлэх"""

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        raise ValidationError("JSON өгөгдөл шаардлагатай")

    if set(data) - {"name", "price", "description"}:
        raise ValidationError("Зөвшөөрөгдөөгүй талбар байна")

    product = ProductService.update_product(
        product_id, **data
    )

    return jsonify({
        "message": "Бүтээгдэхүүн амжилттай шинэчлэгдлээ",
        "product": product.to_dict()
    }), 200
