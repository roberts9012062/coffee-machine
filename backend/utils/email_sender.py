import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from models.system_config import SystemConfig
from utils.crypto import decrypt_value
from app import db
from flask import current_app
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_email_config():
    configs = SystemConfig.query.all()
    config_dict = {c.key: c for c in configs}
    
    return {
        'host': config_dict.get('smtp_host').value if config_dict.get('smtp_host') else None,
        'port': int(config_dict.get('smtp_port').value) if config_dict.get('smtp_port') else 587,
        'user': config_dict.get('smtp_user').value if config_dict.get('smtp_user') else None,
        'password': decrypt_value(config_dict.get('smtp_password').value) if config_dict.get('smtp_password') else None,
        'from_name': config_dict.get('smtp_from_name').value if config_dict.get('smtp_from_name') else 'Admin'
    }

def send_email(to_email, subject, body_html, body_text=None):
    config = get_email_config()
    
    if not config['host']:
        logger.error("SMTP Host not configured")
        return False, "SMTP服务器未配置，请先保存配置"
        
    msg = MIMEMultipart('alternative')
    msg['Subject'] = subject
    msg['From'] = f"{config['from_name']} <{config['user']}>"
    msg['To'] = to_email

    if body_text:
        part1 = MIMEText(body_text, 'plain')
        msg.attach(part1)
    
    if body_html:
        part2 = MIMEText(body_html, 'html')
        msg.attach(part2)
    else:
        # Fallback if no HTML provided but we need something
        part2 = MIMEText(body_text if body_text else "", 'plain')
        msg.attach(part2)

    try:
        logger.info(f"Attempting to connect to SMTP server: {config['host']}:{config['port']}")
        
        if config['port'] == 465:
            # Use SMTP_SSL for port 465
            server = smtplib.SMTP_SSL(config['host'], config['port'])
        else:
            # Use SMTP + STARTTLS for other ports (like 587)
            server = smtplib.SMTP(config['host'], config['port'])
            server.starttls()
            
        logger.info("SMTP connection established, logging in...")
        server.login(config['user'], config['password'])
        
        logger.info(f"Sending email to {to_email}")
        server.sendmail(config['user'], to_email, msg.as_string())
        server.quit()
        
        logger.info("Email sent successfully")
        return True, "Email sent successfully"
    except Exception as e:
        logger.error(f"Failed to send email: {e}")
        return False, str(e)
