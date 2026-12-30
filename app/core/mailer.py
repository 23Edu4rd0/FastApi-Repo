import logging
from email.message import EmailMessage
from smtplib import SMTP, SMTP_SSL, SMTPException

from app.core.settings import get_settings

settings = get_settings()
logger = logging.getLogger('mailer')

SMTP_TIMEOUT_SECONDS = 15


def send_mail(to: str, subject: str, message: str) -> bool:
    email = EmailMessage()
    email['From'] = settings.EMAIL_FROM
    email['To'] = to
    email['Subject'] = subject
    email.set_content(f'<p>{message}</p>', subtype='html')

    try:
        with SMTP(
            settings.SMTP_HOST,
            settings.SMTP_PORT,
            timeout=SMTP_TIMEOUT_SECONDS,
        ) as server:
            server.starttls()
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.send_message(email)
    except SMTPException, OSError:
        logger.exception(
            'Failed to send email to %s (subject=%s)', to, subject
        )
        return False

    return True
