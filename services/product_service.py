# services/product_service.py

from exceptions.base import ValidationError, NotFoundError, DatabaseError
from models import Product
from database import db
from math import isfinite


class ProductService:

    @staticmethod
    def get_product(product_id):
        """Бүтээгдэхүүнийг ID-аар авах"""

        try:
            product = db.session.get(Product, product_id)

            if product is None:
                raise NotFoundError("Бүтээгдэхүүн", product_id)

            return product

        except NotFoundError:
            raise

        except Exception as e:
            db.session.rollback()
            raise DatabaseError(
                "Бүтээгдэхүүн авахад алдаа гарлаа"
            ) from e

    @staticmethod
    def create_product(name, price, description=None):
        """Шинэ бүтээгдэхүүн үүсгэх"""

        # Баталгаажуулалт
        if not isinstance(name, str) or not name.strip():
            raise ValidationError(
                "Бүтээгдэхүүний нэр хоосон байж болохгүй"
            )

        if (type(price) not in (int, float)
                or not isfinite(price) or price <= 0):
            raise ValidationError(
                "Үнэ 0-ээс их тоо байх ёстой"
            )

        if description is not None and not isinstance(description, str):
            raise ValidationError("Тайлбар текст байх ёстой")

        try:
            product = Product(
                name=name.strip(),
                price=price,
                description=description.strip() if description else None
            )

            db.session.add(product)
            db.session.commit()

            return product

        except Exception as e:
            db.session.rollback()

            raise DatabaseError(
                "Бүтээгдэхүүн үүсгэхэд алдаа гарлаа"
            ) from e

    @staticmethod
    def update_product(product_id, **kwargs):
        """Бүтээгдэхүүн шинэчлэх"""

        product = ProductService.get_product(product_id)

        if "name" in kwargs:
            name = kwargs["name"]

            if not isinstance(name, str) or not name.strip():
                raise ValidationError(
                    "Бүтээгдэхүүний нэр хоосон байж болохгүй"
                )

            kwargs["name"] = name.strip()

        if "price" in kwargs:
            price = kwargs["price"]

            if (type(price) not in (int, float)
                    or not isfinite(price) or price <= 0):
                raise ValidationError(
                    "Үнэ 0-ээс их тоо байх ёстой"
                )

        if "description" in kwargs:
            description = kwargs["description"]

            if description is not None and not isinstance(description, str):
                raise ValidationError("Тайлбар текст байх ёстой")

        try:
            for key, value in kwargs.items():
                if key in ("name", "price", "description"):
                    setattr(product, key, value)

            db.session.commit()

            return product

        except Exception as e:
            db.session.rollback()

            raise DatabaseError(
                "Бүтээгдэхүүн шинэчлэхэд алдаа гарлаа"
            ) from e
