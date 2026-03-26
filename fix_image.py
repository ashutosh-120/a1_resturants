from app import app
from models import db, MenuItem

with app.app_context():
    # The image URL 1594212202810-b971a815a519 appears to be returning a 404 from Unsplash
    # We will query and patch it with a known working premium burger URL
    bad_url_pattern = "%1594212202810%"
    items = MenuItem.query.filter(MenuItem.image.like(bad_url_pattern)).all()
    
    count = 0
    for item in items:
        # Known working premium burger image from Unsplash
        item.image = "https://images.unsplash.com/photo-1550547660-d9450f859349?w=800&q=80"
        count += 1
        
    db.session.commit()
    print(f"Successfully patched {count} broken image links in the database.")
