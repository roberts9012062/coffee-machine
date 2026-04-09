from app import create_app, db
from models.review import Review
from models.user import User

app = create_app()

with app.app_context():
    reviews = Review.query.all()
    print(f"Total reviews: {len(reviews)}")
    for r in reviews:
        print(f"Review ID: {r.id}, User ID: {r.user_id}, User object: {r.user}")
        if r.user:
            print(f"  Username: {r.user.username}")
        else:
            # 尝试直接查询用户
            if r.user_id:
                u = User.query.get(r.user_id)
                print(f"  Manual fetch User {r.user_id}: {u}")
