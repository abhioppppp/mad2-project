import logging
import smtplib
from email.message import EmailMessage

from flask import current_app


def send_mail(to_address, subject, body, html=None, attachment=None):
    sender = current_app.config.get('MAIL_DEFAULT_SENDER', 'no-reply@tma.local')
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = to_address
    msg.set_content(body)

    if html:
        msg.add_alternative(html, subtype='html')

    if attachment is not None:
        msg.add_attachment(attachment, maintype='text', subtype='csv', filename='booking_history.csv')

    try:
        with smtplib.SMTP('localhost') as smtp:
            smtp.send_message(msg)
            logging.info('Email sent to %s', to_address)
    except Exception as exc:
        logging.warning('Could not send email to %s: %s', to_address, exc)
        logging.info('Email content: %s', msg)
