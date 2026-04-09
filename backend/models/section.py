from app import db
from datetime import datetime, timezone

class Section(db.Model):
    __tablename__ = 'sections'

    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(50), unique=True, nullable=False) # e.g. 'hot_recommendation'
    title = db.Column(db.String(100), nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    display_limit = db.Column(db.Integer, default=8)
    sort_by = db.Column(db.String(20), default='sort_order') # sort_order, newest, click_count
    template_type = db.Column(db.String(20), default='grid') # grid, carousel
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))

    # Relationship
    items = db.relationship('SectionItem', backref='section', lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            'id': self.id,
            'code': self.code,
            'title': self.title,
            'is_active': self.is_active,
            'display_limit': self.display_limit,
            'sort_by': self.sort_by,
            'template_type': self.template_type,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'items': [item.to_dict() for item in self.items]
        }

class SectionItem(db.Model):
    __tablename__ = 'section_items'

    id = db.Column(db.Integer, primary_key=True)
    section_id = db.Column(db.Integer, db.ForeignKey('sections.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=True)
    title = db.Column(db.String(100), nullable=True) # Override or custom title
    image_url = db.Column(db.String(255), nullable=True) # Override or custom image
    link_url = db.Column(db.String(255), nullable=True) # Custom link if no product
    sort_order = db.Column(db.Integer, default=0)
    extra_data = db.Column(db.Text, nullable=True) # JSON for extra attributes
    
    # New fields for advanced control
    is_active = db.Column(db.Boolean, default=True)
    start_time = db.Column(db.DateTime, nullable=True)
    end_time = db.Column(db.DateTime, nullable=True)
    
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))

    product = db.relationship('Product', lazy=True)

    def to_dict(self):
        data = {
            'id': self.id,
            'section_id': self.section_id,
            'product_id': self.product_id,
            'title': self.title,
            'image_url': self.image_url,
            'link_url': self.link_url,
            'sort_order': self.sort_order,
            'is_active': self.is_active,
            'start_time': self.start_time.isoformat() if self.start_time else None,
            'end_time': self.end_time.isoformat() if self.end_time else None,
            'created_at': self.created_at.isoformat()
        }
        if self.product:
            data['product'] = self.product.to_dict()
            # Fallback to product data if not overridden
            if not data['title']:
                data['title'] = self.product.name
            if not data['image_url'] and self.product.images:
                data['image_url'] = self.product.images[0]
            if not data['link_url']:
                data['link_url'] = f'/product/{self.product.id}'
                
        return data
