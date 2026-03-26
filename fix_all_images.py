from app import app
from models import db, MenuItem, Restaurant

WORKING_IMAGES = {
    "Burger": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=800&q=80",
    "Pizza": "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&w=800&q=80",
    "Sushi": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?auto=format&fit=crop&w=800&q=80",
    "Vegan": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=800&q=80",
    "Italian": "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&w=800&q=80",
    "Japanese": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?auto=format&fit=crop&w=800&q=80",
    "American": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=800&q=80",
    "Healthy": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=800&q=80",
    "Dessert": "https://images.unsplash.com/photo-1551024601-bec78aea704b?auto=format&fit=crop&w=800&q=80",
    "Default": "https://images.unsplash.com/photo-1414235077428-338989a2e8c0?auto=format&fit=crop&w=800&q=80"
}

def fix():
    with app.app_context():
        menus = MenuItem.query.all()
        for m in menus:
            matched = False
            for k, v in WORKING_IMAGES.items():
                if k in m.category:
                    m.image = v
                    matched = True
                    break
            if not matched:
                m.image = WORKING_IMAGES["Default"]

        rests = Restaurant.query.all()
        for r in rests:
            matched = False
            for k, v in WORKING_IMAGES.items():
                if k in r.category:
                    r.image = v
                    matched = True
                    break
            if not matched:
                r.image = WORKING_IMAGES["Default"]

        db.session.commit()
        print(f"Fixed {len(menus)} menus and {len(rests)} restaurants.")

if __name__ == '__main__':
    fix()
