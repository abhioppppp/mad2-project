from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash
from app.extensions import db
class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    role = db.Column(db.String(32), nullable=False, default='user')
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    phone = db.Column(db.String(40), nullable=True)
    status = db.Column(db.String(32), nullable=False, default='active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    bookings = db.relationship('Booking', back_populates='user', lazy=True)
    assigned_treks = db.relationship(
        'Trek', back_populates='staff', lazy=True, foreign_keys='Trek.assigned_staff_id'
    )
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    @property
    def is_active(self):
        return self.status == 'active'
    @classmethod
    def create_admin(cls, email, password):
        admin = cls(name='Administrator', email=email, role='admin')
        admin.set_password(password)
        return admin
    @classmethod
    def create_staff(cls, name, email, password, phone=None):
        staff = cls(name=name, email=email, role='staff', phone=phone)
        staff.set_password(password)
        return staff
    @classmethod
    def create_user(cls, name, email, password, phone=None):
        user = cls(name=name, email=email, role='user', phone=phone)
        user.set_password(password)
        return user
    def to_dict(self):
        return {
            'id': self.id,
            'role': self.role,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }
