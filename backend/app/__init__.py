import os

from flask import Flask, jsonify

from app.config import get_config
from app.extensions import db, init_extensions
from app.models import User
from app.routes.admin import admin_bp
from app.routes.auth import auth_bp
from app.routes.staff import staff_bp
from app.routes.user import user_bp


def create_app(config_name='development'):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(get_config(config_name))
    app.config.from_pyfile('config.py', silent=True)

    init_extensions(app)
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
    app.register_blueprint(staff_bp, url_prefix='/api/staff')
    app.register_blueprint(user_bp, url_prefix='/api/user')

    @app.route('/api/health')
    def health_check():
        return jsonify(status='ok')

    with app.app_context():
        os.makedirs(app.instance_path, exist_ok=True)
        db.create_all()
        _create_default_admin(app)

    return app


def _create_default_admin(app):
    admin_email = app.config['ADMIN_EMAIL']
    existing = User.query.filter_by(email=admin_email).first()
    if existing:
        return

    admin = User.create_admin(email=admin_email, password=app.config['ADMIN_PASSWORD'])
    db.session.add(admin)
    db.session.commit()
