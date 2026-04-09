from app import db
from datetime import datetime, timezone
import json

class Theme(db.Model):
    __tablename__ = 'themes'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.String(255), nullable=True)
    variables = db.Column(db.Text, nullable=False)  # JSON string of CSS variables
    scope = db.Column(db.String(50), default='global')  # global, admin, frontend
    is_active = db.Column(db.Boolean, default=False)
    version = db.Column(db.String(20), default='1.0.0')
    is_default = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'variables': json.loads(self.variables),
            'scope': self.scope,
            'is_active': self.is_active,
            'version': self.version,
            'is_default': self.is_default,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
