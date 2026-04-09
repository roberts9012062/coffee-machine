from app import create_app
from models.email_template import EmailTemplate

app = create_app()

with app.app_context():
    count = EmailTemplate.query.count()
    print(f"Email Template count: {count}")
    if count > 0:
        templates = EmailTemplate.query.all()
        for t in templates:
            print(f" - {t.name} ({t.template_key})")
