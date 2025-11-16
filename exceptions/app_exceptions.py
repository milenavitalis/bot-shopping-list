from flask import jsonify
from .app_error import AppError

def register_error_handlers(app):

    @app.errorhandler(AppError)
    def handle_app_error(error: AppError):
        return jsonify({
            "error": error.message
        }), error.status_code

    @app.errorhandler(Exception)
    def handle_generic_error(error):
        return jsonify({
            "error": "Erro interno no servidor",
            "details": str(error)
        }), 500
