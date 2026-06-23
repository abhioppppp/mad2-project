from app.extensions import db
from app.models.user import User


def authenticate_user(email, password):
    if not email or not password:
        return None
    user = User.query.filter_by(email=email, status='active').first()
    if user and user.check_password(password):
        return user
    return None


def register_user(payload):
    email = payload.get('email')
    password = payload.get('password')
    name = payload.get('name')
    phone = payload.get('phone')

    if not email or not password or not name:
        return None

    if User.query.filter_by(email=email).first():
        return None

    user = User.create_user(name=name, email=email, password=password, phone=phone)
    db.session.add(user)
    db.session.commit()
    return user


def create_staff(payload):
    email = payload.get('email')
    password = payload.get('password')
    name = payload.get('name')
    phone = payload.get('phone')

    if not email or not password or not name:
        return None

    if User.query.filter_by(email=email).first():
        return None

    staff = User.create_staff(name=name, email=email, password=password, phone=phone)
    db.session.add(staff)
    db.session.commit()
    return staff
