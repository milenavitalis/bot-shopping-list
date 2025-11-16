from abc import ABC, abstractmethod

class IShoppingListRepository(ABC):
    
    @abstractmethod
    def get_all(self, user_id: int):
        pass

    @abstractmethod
    def get_by_id(self, item_id: int):
        pass

    @abstractmethod
    def create(self, user_id: int, name: str, quantity: int):
        pass

    @abstractmethod
    def update(self, item_id: int, data: dict):
        pass

    @abstractmethod
    def delete(self, item_id: int):
        pass
