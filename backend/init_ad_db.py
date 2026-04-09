from app import create_app, db
from models.ad import Ad

app = create_app()

with app.app_context():
    # Create tables
    db.create_all()
    print("Database tables updated.")
    
    # Initialize default ads if empty
    if Ad.query.count() == 0:
        print("Initializing default ads...")
        ads = [
            Ad(
                title='开启咖啡之旅',
                image_url='https://images.unsplash.com/photo-1497935586351-b67a49e012bf?ixlib=rb-1.2.1&auto=format&fit=crop&w=1351&q=80',
                link_url='/products',
                sort_order=1
            ),
            Ad(
                title='新品上市',
                image_url='https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80',
                link_url='/products?sort=newest',
                sort_order=2
            )
        ]
        db.session.add_all(ads)
        db.session.commit()
        print("Default ads added.")
