# utils/error_handler.py

from functools import wraps
from flask import jsonify
from exceptions.base import AppError
from utils.logger import logger


def handle_errors(func):
    """Функц доторх алдааг барьж авах декоратор"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except AppError as e:
            # Өөрийн алдаанууд
            if e.status_code >= 500:
                logger.exception(e.message)

            return jsonify(e.to_dict()), e.status_code

        except ValueError as e:
            # Утгын алдаа
            return jsonify({
                "error": "Буруу утга",
                "message": str(e),
                "status_code": 400
            }), 400

        except Exception as e:
            # Бусад бүх алдаанууд
            logger.exception("Дотоод серверийн алдаа")

            return jsonify({
                "error": "Дотоод серверийн алдаа",
                "message": "Алдаа гарлаа. Дараа дахин оролдоно уу.",
                "status_code": 500
            }), 500

    return wrapper

