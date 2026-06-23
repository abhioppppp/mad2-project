from app.extensions import db
from app.models.booking import Booking
from app.models.trek import Trek


def create_booking(user, trek_id):
    trek = Trek.query.get(trek_id)
    if not trek:
        return None, 'Trek not found.'
    if trek.status != 'Open':
        return None, 'Booking is allowed only for open treks.'
    if trek.available_slots <= 0:
        return None, 'No slots available for this trek.'
    existing = Booking.query.filter_by(user_id=user.id, trek_id=trek.id).first()
    if existing:
        return None, 'You already have a booking for this trek.'

    booking = Booking(user_id=user.id, trek_id=trek.id, status='Booked', payment_status='Pending')
    trek.available_slots = max(trek.available_slots - 1, 0)
    db.session.add(booking)
    db.session.commit()
    return booking, None


def list_user_bookings(user_id):
    return Booking.query.filter_by(user_id=user_id).order_by(Booking.booking_date.desc()).all()


def list_all_bookings():
    return Booking.query.order_by(Booking.booking_date.desc()).all()
