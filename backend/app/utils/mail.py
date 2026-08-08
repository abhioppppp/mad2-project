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
        attachment_content = attachment
        if isinstance(attachment_content, str):
            attachment_content = attachment_content.encode('utf-8')
        # EmailMessage.add_attachment requires a maintype when bytes are provided.
        if isinstance(attachment_content, (bytes, bytearray)):
            msg.add_attachment(attachment_content, maintype='text', subtype='csv', filename='booking_history.csv')
        else:
            msg.add_attachment(attachment_content, subtype='csv', filename='booking_history.csv')

    smtp_host = current_app.config.get('MAIL_SERVER', 'localhost')
    smtp_port = current_app.config.get('MAIL_PORT', 1025)
    smtp_use_ssl = current_app.config.get('MAIL_USE_SSL', False)
    smtp_use_tls = current_app.config.get('MAIL_USE_TLS', False)
    smtp_username = current_app.config.get('MAIL_USERNAME')
    smtp_password = current_app.config.get('MAIL_PASSWORD')

    try:
        if smtp_use_ssl:
            smtp = smtplib.SMTP_SSL(smtp_host, smtp_port, timeout=10)
        else:
            smtp = smtplib.SMTP(smtp_host, smtp_port, timeout=10)

        with smtp:
            if smtp_use_tls:
                smtp.starttls()
            if smtp_username and smtp_password:
                smtp.login(smtp_username, smtp_password)

            smtp.send_message(msg)
            logging.info('Email sent to %s via %s:%s', to_address, smtp_host, smtp_port)
    except Exception as exc:
        logging.warning('Could not send email to %s via %s:%s - %s', to_address, smtp_host, smtp_port, exc)
        logging.info('Email content: %s', msg)
