from abc import ABC, abstractmethod

class IUserRepository(ABC):
    @abstractmethod
    def get_user_by_id(self, external_id: int):
        pass

    @abstractmethod
    def create_user(self, external_id: int, username: str | None = None):
        pass

    # @abstractmethod
    # def update_user(self, user_id: int, user_data: dict):
    #     pass

    # @abstractmethod
    # def delete_user(self, user_id: int):
    #     pass
    
class IUserService(ABC):
    @abstractmethod
    def get_user(self, external_id: int):
        pass

    @abstractmethod
    def create_user(self, external_id: int, username: str | None = None):
        pass