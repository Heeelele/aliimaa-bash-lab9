# exceptions/base.py

class AppError(Exception):
    """Үндсэн аппликейшн алдааны класс"""

    def __init__(self, message, status_code=500, details=None):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.details = details or {}

    def to_dict(self):
        return {
            "error": self.message,
            "status_code": self.status_code,
            "details": self.details
        }


class ValidationError(AppError):
    """Баталгаажуулалтын алдаа"""

    def __init__(self, message="Баталгаажуулалтын алдаа", details=None):
        super().__init__(message, 400, details)


class NotFoundError(AppError):
    """Олдсонгүй алдаа"""

    def __init__(self, resource_name, resource_id):
        message = f"{resource_name} олдсонгүй: {resource_id}"
        super().__init__(message, 404)


class DatabaseError(AppError):
    """Өгөгдлийн сангийн алдаа"""

    def __init__(self, message="Өгөгдлийн сангийн алдаа", details=None):
        super().__init__(message, 500, details)

