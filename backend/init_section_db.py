from app import create_app, db
from models.section import Section, SectionItem
from models.product import Product

app = create_app()

with app.app_context():
    # Create tables
    db.create_all()
    print("Database tables updated.")
    
    # Initialize "Hot Recommendation" section
    section = Section.query.filter_by(code='hot_recommendation').first()
    if not section:
        print("Initializing 'hot_recommendation' section...")
        section = Section(
            code='hot_recommendation',
            title='热门推荐',
            is_active=True,
            display_limit=8,
            sort_by='sort_order',
            template_type='grid'
        )
        db.session.add(section)
        db.session.commit()
        
        # Add some initial products from Product table
        products = Product.query.limit(4).all()
        for idx, p in enumerate(products):
            item = SectionItem(
                section_id=section.id,
                product_id=p.id,
                sort_order=idx
            )
            db.session.add(item)
        db.session.commit()
        print("Default hot recommendation items added.")
    else:
        print("Section 'hot_recommendation' already exists.")
