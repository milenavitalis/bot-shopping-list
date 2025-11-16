from flask import Blueprint, request, jsonify
from .repository import UserRepository
from .services import UserService

user_bp = Blueprint('user_bp', __name__)

repository = UserRepository()
service = UserService(repository)

@user_bp.route('/<external_id>', methods=['GET'])
def get_user(external_id):
    print('External ID:', external_id)
    if not external_id:
        return jsonify({"message": "ID não fornecido"}), 400

    result = service.get_user(external_id)

    return jsonify({
        "message": result["message"],
        "user_id": result["id"]
    }), 200

@user_bp.route('/', methods=['POST'])
def create_user():
    data = request.get_json()
    external_id = data.get("external_id")
    username = data.get("username")

    if not external_id:
        return jsonify({"message": "ID não fornecido"}), 400

    result = service.create_user(external_id, username)

    status_code = 201 if result["created"] else 200

    return jsonify({
        "message": result["message"],
        "user_id": result["id"]
    }), status_code

