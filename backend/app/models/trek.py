from datetime import datetime
from app.extensions import db
class Trek(db.Model):
    __tablename__ = 'treks'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(160), nullable=False)
    location = db.Column(db.String(160), nullable=False)
    difficulty = db.Column(db.String(32), nullable=False, default='Easy')
    duration_days = db.Column(db.Integer, nullable=False, default=1)
    available_slots = db.Column(db.Integer, nullable=False, default=0)
    assigned_staff_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    status = db.Column(db.String(32), nullable=False, default='Pending')
    start_date = db.Column(db.Date, nullable=True)
    end_date = db.Column(db.Date, nullable=True)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    bookings = db.relationship('Booking', back_populates='trek', lazy=True)
    staff = db.relationship('User', back_populates='assigned_treks', foreign_keys=[assigned_staff_id])
    def to_dict(self, include_participant_count=False):
        data = {
            'id': self.id,
            'name': self.name,
            'location': self.location,
            'difficulty': self.difficulty,
            'duration_days': self.duration_days,
            'available_slots': self.available_slots,
            'assigned_staff_id': self.assigned_staff_id,
            'status': self.status,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'description': self.description,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }
        if include_participant_count:
            data['participant_count'] = sum(
                1 for booking in self.bookings if booking.status == 'Booked'
            )
        return data
