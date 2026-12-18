from flask import jsonify, render_template, request
from exceptions.base import AppError, ValidationError, NotFoundError
from utils.logger import logger


def register_error_handlers(app):

    @app.errorhandler(ValidationError)
    def handle_validation_error(error):
        if request.path.startswith("/api/"):
            return jsonify(error.to_dict()), error.status_code
        else:
            return render_template(
                "errors/400.html", error=error
            ), 400

    @app.errorhandler(NotFoundError)
    def handle_not_found_error(error):
        if request.path.startswith("/api/"):
            return jsonify(error.to_dict()), error.status_code
        else:
            return render_template(
                "errors/404.html", error=error
            ), 404

    @app.errorhandler(AppError)
    def handle_app_error(error):
        if error.status_code >= 500:
            logger.error(error.message)

        if request.path.startswith("/api/"):
            return jsonify(error.to_dict()), error.status_code
        else:
            return render_template(
                "errors/500.html", error=error
            ), error.status_code

    @app.errorhandler(404)
    def handle_404(error):
        if request.path.startswith("/api/"):
            return jsonify({
                "error": "API endpoint олдсонгүй",
                "status_code": 404
            }), 404
        else:
            return render_template(
                "errors/404.html", error=error
            ), 404

    @app.errorhandler(500)
    def handle_500(error):
        logger.error(str(error))

        if app.config["DEBUG"]:
            message = str(error)
        else:
            message = "Дотоод серверийн алдаа"

        if request.path.startswith("/api/"):
            return jsonify({
                "error": "Дотоод серверийн алдаа",
                "message": message,
                "status_code": 500
            }), 500
        else:
            return render_template(
                "errors/500.html", error=message
            ), 500

