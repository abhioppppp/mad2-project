from datetime import date, timedelta

from app.celery_app import celery
from app.models.booking import Booking
from app.models.trek import Trek
from app.utils.mail import send_mail


@celery.task(name='app.tasks.reminder_tasks.send_daily_reminders')
def send_daily_reminders():
    tomorrow = date.today() + timedelta(days=1)
    upcoming = Booking.query.join(Trek).filter(
        Trek.start_date == tomorrow,
        Booking.status == 'Booked'
    ).all()

    for booking in upcoming:
        user = booking.user
        trek = booking.trek
        if not user or not trek:
            continue
        subject = f'Reminder: {trek.name} starts tomorrow'
        body = (
            f'Hello {user.name},\n\n'
            f'Your trek "{trek.name}" begins on {trek.start_date}.\n'
            f'Location: {trek.location}\n'
            f'Difficulty: {trek.difficulty}\n'
            'Please arrive on time and review the trek instructions.\n\n'
            'Happy trekking!\n'
            'TMA Team'
        )
        send_mail(user.email, subject, body)
    return {'sent_reminders': len(upcoming)}
