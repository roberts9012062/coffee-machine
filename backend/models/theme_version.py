from app import db
from datetime import datetime, timezone
import json

class ThemeVersion(db.Model):
    __tablename__ = 'theme_versions'

    id = db.Column(db.Integer, primary_key=True)
    theme_id = db.Column(db.Integer, db.ForeignKey('themes.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(255), nullable=True)
    variables = db.Column(db.Text, nullable=False)
    scope = db.Column(db.String(50), default='global')
    version = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'id': self.id,
            'theme_id': self.theme_id,
            'name': self.name,
            'description': self.description,
            'variables': json.loads(self.variables),
            'scope': self.scope,
            'version': self.version,
            'created_at': self.created_at.isoformat()
        }
