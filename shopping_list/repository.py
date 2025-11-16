from .interfaces import IShoppingListRepository
from .models import ShoppingListItem
from database import db

class ShoppingListRepository(IShoppingListRepository):

    def get_all(self, external_user_id: int):
        return ShoppingListItem.query.filter_by(external_user_id=external_user_id).all()

    def get_by_id(self, item_id: int):
        return ShoppingListItem.query.get(item_id)

    def create(self, external_user_id: int, name: str, quantity: int, priority: int = 0):
        item = ShoppingListItem(
            external_user_id=external_user_id,
            name=name,
            quantity=quantity,
            priority=priority
        )
        db.session.add(item)
        db.session.commit()
        return item

    def update(self, item_id: int, data: dict):
        item = self.get_by_id(item_id)
        if not item:
            return None

        for key, value in data.items():
            setattr(item, key, value)

        db.session.commit()
        return item

    def delete(self, item_id: int):
        item = self.get_by_id(item_id)
        if item:
            db.session.delete(item)
            db.session.commit()
            return True
        return False
