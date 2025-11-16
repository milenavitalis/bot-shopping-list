from .interfaces import IUserRepository
from .models import UserEntity
from database import db

class UserRepository(IUserRepository):
    def get_user_by_id(self, external_id: int):
        return UserEntity.query.filter_by(external_id=external_id).first()

    def create_user(self, external_id: int, username: str | None = None):
        user = UserEntity(external_id=external_id, username=username)
        db.session.add(user)
        db.session.commit()
        return user
