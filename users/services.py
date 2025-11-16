from .interfaces import IUserService, IUserRepository
from exceptions.app_error import AppError

class UserService(IUserService):
    def __init__(self, repository: IUserRepository):
        self.repository = repository

    def get_user(self, external_id: int,):
        user = self.repository.get_user_by_id(external_id)

        if user:
            return {
                "id": user.id,
                "message": "Usuário encontrado"
            }
        raise AppError("Usuário não encontrado", status_code=404)
    
    def create_user(self, external_id: int, username: str | None = None):
        try:
            new_user = self.repository.create_user(external_id, username)
        except Exception as e:
            raise AppError(f"Erro ao criar usuário", status_code=500)

        return {
            "created": True,
            "id": new_user.id,
            "message": "Usuário criado"
        }