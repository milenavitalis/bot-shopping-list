from database import db 

class UserEntity(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    external_id = db.Column(db.Integer, unique=True, nullable=False)
    username = db.Column(db.String(80), nullable=True)