from flask import Blueprint, request, jsonify
from .repository import ShoppingListRepository
from .services import ShoppingListService

shopping_bp = Blueprint("shopping_bp", __name__)

repo = ShoppingListRepository()
service = ShoppingListService(repo)

@shopping_bp.route("/<external_user_id>", methods=["GET"])
def list_items(external_user_id):
    items = service.list_items(external_user_id)
    return jsonify(items), 200

@shopping_bp.route("/", methods=["POST"])
def create_item():
    data = request.get_json()
    external_user_id = data.get("external_user_id")
    name = data.get("name")
    quantity = data.get("quantity", 1)
    priority = data.get("priority", 0)

    if not external_user_id or not name:
        return jsonify({"message": "Dados incompletos"}), 400

    item = service.create_item(external_user_id, name, quantity, priority)
    return jsonify(item), 201

@shopping_bp.route("/item/<item_id>", methods=["PUT"])
def update_item(item_id):
    data = request.get_json()
    updated = service.update_item(item_id, data)
    return jsonify(updated), 200

@shopping_bp.route("/item/<item_id>", methods=["DELETE"])
def delete_item(item_id):
    result = service.delete_item(item_id)
    return jsonify(result), 200
