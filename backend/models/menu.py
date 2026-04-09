from app import db
from datetime import datetime, timezone

class Menu(db.Model):
    __tablename__ = 'menus'

    id = db.Column(db.Integer, primary_key=True)
    parent_id = db.Column(db.Integer, db.ForeignKey('menus.id'), nullable=True)
    title = db.Column(db.String(50), nullable=False)
    url = db.Column(db.String(200), nullable=False)
    icon = db.Column(db.String(50))
    sort_order = db.Column(db.Integer, default=0)
    is_active = db.Column(db.Boolean, default=True)
    requires_auth = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))

    # Self-referential relationship for nested menus
    children = db.relationship('Menu', 
                             backref=db.backref('parent', remote_side=[id]),
                             lazy='joined',
                             order_by="Menu.sort_order")

    def to_dict(self):
        return {
            'id': self.id,
            'parent_id': self.parent_id,
            'title': self.title,
            'url': self.url,
            'icon': self.icon,
            'sort_order': self.sort_order,
            'is_active': self.is_active,
            'requires_auth': self.requires_auth,
            'children': [child.to_dict() for child in self.children] if self.children else [],
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
