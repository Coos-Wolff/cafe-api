from flasgger import Swagger
from flask import Flask

from .models import db
from .swagger_config import swagger_template

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cafes.db'

    db.init_app(app)
    Swagger(app, template=swagger_template)

    with app.app_context():
        db.create_all()

    from .routes import register_routes
    register_routes(app)

    return app