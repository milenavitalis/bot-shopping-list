from flask import Flask
from database import db
from users.routes import user_bp
from exceptions.app_exceptions import register_error_handlers
from shopping_list.routes import shopping_bp

app = Flask(__name__)
app.config["SECRET_KEY"] = "your_secret_key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"

db.init_app(app)

app.register_blueprint(user_bp, url_prefix="/users")
app.register_blueprint(shopping_bp, url_prefix="/shopping")

register_error_handlers(app) 

with app.app_context():
    db.create_all() 

if __name__ == "__main__":
    app.run(debug=True)
