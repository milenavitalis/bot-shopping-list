from exceptions.app_error import AppError

class ShoppingListService:
    def __init__(self, repository):
        self.repository = repository

    def list_items(self, external_user_id: int):
        items = self.repository.get_all(external_user_id)
        return [self._serialize(i) for i in items]

    def get_item(self, item_id: int):
        item = self.repository.get_by_id(item_id)
        if not item:
            raise AppError("Item não encontrado", 404)

        return self._serialize(item)

    def create_item(self, external_user_id: int, name: str, quantity: int, priority: int):
        item = self.repository.create(external_user_id, name, quantity, priority)
        return self._serialize(item)

    def update_item(self, item_id: int, data: dict):
        updated = self.repository.update(item_id, data)
        if not updated:
            raise AppError("Item não encontrado", 404)

        return self._serialize(updated)

    def delete_item(self, item_id: int):
        deleted = self.repository.delete(item_id)
        if not deleted:
            raise AppError("Item não encontrado", 404)

        return {"message": "Item removido com sucesso"}

    def _serialize(self, item):
        return {
            "id": item.id,
            "external_user_id": item.external_user_id,
            "name": item.name,
            "quantity": item.quantity,
            "priority": item.priority,
            "done": item.done
        }
