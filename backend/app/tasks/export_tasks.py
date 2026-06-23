import csv
import io

from app.celery_app import celery
from app.models.booking import Booking
from app.models.user import User
from app.utils.mail import send_mail


@celery.task(name='app.tasks.export_tasks.export_booking_history')
def export_booking_history(user_id):
    user = User.query.get(user_id)
    if not user:
        return {'error': 'User not found'}

    bookings = Booking.query.filter_by(user_id=user_id).all()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['User ID', 'Trek Name', 'Location', 'Booking Status', 'Payment Status', 'Booking Date'])

    for booking in bookings:
        trek = booking.trek
        writer.writerow([
            user.id,
            trek.name if trek else 'Unknown',
            trek.location if trek else 'Unknown',
            booking.status,
            booking.payment_status,
            booking.booking_date.isoformat() if booking.booking_date else '',
        ])

    attachment = output.getvalue()
    subject = 'Your Trekking Booking History Export'
    body = f'Hello {user.name},\n\nYour booking history export is attached.\n\nRegards,\nTMA Team'
    send_mail(user.email, subject, body, attachment=attachment)
    return {'exported_records': len(bookings)}
