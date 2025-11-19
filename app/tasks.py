from .celery_app import celery
from datetime import datetime
from email.message import EmailMessage
from dotenv import load_dotenv
import os
import smtplib

# Load environment variables
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

LOG_FILE = os.getenv('APP_LOG_FILE', './logs/app.log')


# -----------------------------
# 1. EMAIL SENDING TASK
# -----------------------------
@celery.task(bind=True)
def send_email_task(self, recipient_email, subject="Hello from Celery", body="This is a test email"):
    smtp_host = os.getenv("SMTP_HOST")
    smtp_port = int(os.getenv("SMTP_PORT"))
    smtp_user = os.getenv("SMTP_USER")
    smtp_pass = os.getenv("SMTP_PASS")

    msg = EmailMessage()
    msg["From"] = smtp_user
    msg["To"] = recipient_email
    msg["Subject"] = subject
    msg.set_content(body)

    try:
        server = smtplib.SMTP(smtp_host, smtp_port)
        server.starttls()
        server.login(smtp_user, smtp_pass)
        server.send_message(msg)
        server.quit()
        return {"status": "sent", "to": recipient_email}

    except Exception as e:
        raise self.retry(exc=e, countdown=10, max_retries=3)


# -----------------------------
# 2. LOG TIME (SYNC)
# -----------------------------
def log_time_sync():
    now = datetime.utcnow().isoformat() + "Z"
    with open(LOG_FILE, "a") as f:
        f.write(now + "\n")
    return now
