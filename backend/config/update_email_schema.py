from app import create_app, db
from models.system_config import SystemConfig
from models.email_verification import EmailVerification
from models.email_template import EmailTemplate

app = create_app()

with app.app_context():
    print("Creating email related tables...")
    db.create_all()
    print("Tables created.")
    
    # Initialize default email template
    if not EmailTemplate.query.filter_by(template_key='register_verification').first():
        print("Initializing default email template...")
        template = EmailTemplate(
            template_key='register_verification',
            name='Registration Verification',
            subject='Your Verification Code',
            body_html='<p>Your verification code is: <b>${verification_code}</b></p><p>It expires in 5 minutes.</p>',
            body_text='Your verification code is: ${verification_code}. It expires in 5 minutes.'
        )
        db.session.add(template)
        db.session.commit()
        print("Default template created.")
