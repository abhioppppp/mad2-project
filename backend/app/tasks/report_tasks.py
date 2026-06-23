from datetime import date, datetime
from collections import Counter

from app.celery_app import celery
from app.models.booking import Booking
from app.models.trek import Trek
from app.models.user import User
from app.utils.mail import send_mail


@celery.task(name='app.tasks.report_tasks.generate_monthly_report')
def generate_monthly_report():
    today = date.today()
    first_day_of_last_month = date(today.year, today.month - 1 or 12, 1)
    if today.month == 1:
        first_day_of_last_month = date(today.year - 1, 12, 1)

    bookings = Booking.query.filter(Booking.booking_date >= first_day_of_last_month).all()
    treks = Trek.query.all()

    user_ids = {booking.user_id for booking in bookings}
    trek_counts = Counter([booking.trek.name for booking in bookings if booking.trek])
    popular = trek_counts.most_common(5)

    html = f"""
    <h1>Monthly Trekking Activity Report</h1>
    <p>Report generated on {datetime.utcnow().isoformat()}</p>
    <ul>
      <li>Total treks: {len(treks)}</li>
      <li>Total participating users: {len(user_ids)}</li>
      <li>Total bookings: {len(bookings)}</li>
    </ul>
    <h2>Popular Treks</h2>
    <ol>
    """
    for name, count in popular:
        html += f'<li>{name}: {count} bookings</li>'
    html += '</ol>'

    admin_email = User.query.filter_by(role='admin').first().email if User.query.filter_by(role='admin').first() else 'admin@tma.local'
    send_mail(admin_email, 'Monthly Trekking Activity Report', 'Please review the attached monthly report.', html=html)
    return {'report_sent': True, 'recipients': [admin_email]}
