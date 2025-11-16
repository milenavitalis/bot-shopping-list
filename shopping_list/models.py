from database import db

class ShoppingListItem(db.Model):
    __tablename__ = "shopping_list"

    id = db.Column(db.Integer, primary_key=True)
    external_user_id = db.Column(db.Integer, nullable=False)  
    name = db.Column(db.String(120), nullable=False)
    quantity = db.Column(db.Integer, default=1)
    done = db.Column(db.Boolean, default=False)
    priority = db.Column(db.Integer, default=0)
