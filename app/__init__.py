# app/__init__.py

from pathlib import Path
from flask import Flask
from database import db
from models import Product
from routes.products import products_bp
from app.error_handlers import register_error_handlers
from utils.logger import logger


def create_app(test_config=None):

    base_dir = Path(__file__).resolve().parent.parent

    app = Flask(
        __name__,
        template_folder=str(base_dir / "templates")
    )

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///lab09.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["DEBUG"] = False

    if test_config:
        app.config.update(test_config)

    db.init_app(app)

    app.register_blueprint(products_bp)

    register_error_handlers(app)

    @app.route("/")
    def index():
        return """
        <html lang="mn">
        <head>
            <meta charset="UTF-8">
            <title>Lab09</title>
        </head>
        <body style="font-family:Arial; text-align:center; padding:50px;">
            <h1>Lab09 - Error Handling</h1>
            <h2>Систем амжилттай ажиллаж байна</h2>
            <p>Flask + SQLite + SQLAlchemy</p>
            <p>Product Management API</p>
            <a href="/api/products/1">Бүтээгдэхүүн харах</a>
            <br><br>
            <a href="/unknown">404 алдаа шалгах</a>
        </body>
        </html>
        """

    with app.app_context():
        db.create_all()

    logger.info("Lab09 application started")

    return app
