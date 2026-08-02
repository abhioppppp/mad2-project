from flask import Blueprint, jsonify, request
from flask_login import current_user, login_required, login_user, logout_user

from app.extensions import login_manager
from app.models.user import User
from app.services.auth_service import authenticate_user, register_user

auth_bp = Blueprint('auth', __name__)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@auth_bp.route('/login', methods=['POST'])
def login():
    payload = request.get_json() or {}
    email = payload.get('email')
    password = payload.get('password')

    # Check account status first to give a clearer error for non-active users
    user_obj = User.query.filter_by(email=email).first()
    if user_obj and user_obj.status != 'active':
        return jsonify({'error': f'Account {user_obj.status}'}), 403

    user = authenticate_user(email, password)
    if not user:
        return jsonify({'error': 'Invalid credentials'}), 401

    login_user(user)
    return jsonify({'message': 'Logged in successfully', 'user': user.to_dict()})


@auth_bp.route('/register', methods=['POST'])
def register():
    payload = request.get_json() or {}
    user = register_user(payload)
    if not user:
        return jsonify({'error': 'Email already in use or invalid data'}), 400

    return jsonify({'message': 'Registration successful', 'user': user.to_dict()}), 201


@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    return jsonify({'message': 'Logged out successfully'})


@auth_bp.route('/profile', methods=['GET'])
@login_required
def profile():
    return jsonify({'user': current_user.to_dict()})
