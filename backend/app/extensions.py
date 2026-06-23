from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_cors import CORS


db = SQLAlchemy()
login_manager = LoginManager()
cors = CORS()


def init_extensions(app):
    db.init_app(app)
    login_manager.init_app(app)
    cors.init_app(app, resources={r'/api/*': {'origins': '*'}}, supports_credentials=True)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to continue.'
