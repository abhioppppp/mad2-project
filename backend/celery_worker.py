from celery.schedules import crontab

from app import create_app
from app.celery_app import celery, init_celery

flask_app = create_app()
init_celery(flask_app)

celery.conf.beat_schedule = {
    'daily-reminders': {
        'task': 'app.tasks.reminder_tasks.send_daily_reminders',
        'schedule': crontab(hour=9, minute=0),
    },
    'monthly-report': {
        'task': 'app.tasks.report_tasks.generate_monthly_report',
        'schedule': crontab(day_of_month='1', hour=8, minute=30),
    },
}

import app.tasks.reminder_tasks  # noqa: F401
import app.tasks.report_tasks  # noqa: F401
import app.tasks.export_tasks  # noqa: F401
