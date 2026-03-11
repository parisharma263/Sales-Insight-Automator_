import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.core.config import settings
import logging

# Set up logging
logger = logging.getLogger(__name__)

def send_sales_summary_email(recipient_email: str, summary: str) -> bool:
    """
    Sends the AI-generated sales summary to the specified recipient via SMTP.
    """
    if not settings.EMAIL_USER or not settings.EMAIL_PASSWORD:
        logger.warning("Email service not configured: EMAIL_USER or EMAIL_PASSWORD missing.")
        return False

    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = settings.EMAIL_USER
        msg['To'] = recipient_email
        msg['Subject'] = "Sales Insight Report"

        # Attach the summary as plain text
        msg.attach(MIMEText(summary, 'plain'))

        # Connect to SMTP server and send
        with smtplib.SMTP(settings.SMTP_SERVER, settings.SMTP_PORT) as server:
            server.starttls()  # Secure the connection
            server.login(settings.EMAIL_USER, settings.EMAIL_PASSWORD)
            server.send_message(msg)
        
        logger.info(f"Email successfully sent to {recipient_email}")
        return True

    except Exception as e:
        logger.error(f"Failed to send email to {recipient_email}: {str(e)}")
        return False
