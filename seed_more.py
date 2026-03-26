from app import app
from models import db, Restaurant, MenuItem

def add_items():
    with app.app_context():
        # Get existing restaurants
        r1 = Restaurant.query.filter_by(title="Burger King").first()
        r2 = Restaurant.query.filter_by(title="Pizza Hut").first()
        r3 = Restaurant.query.filter_by(title="Sushi Time").first()
        r4 = Restaurant.query.filter_by(title="Vegan Haven").first()
        
        if not r1:
            print("Base restaurants not found. Run seed.py first.")
            return

        items = [
            # American
            MenuItem(restaurant_id=r1.id, title="Wagyu Truffle Burger", category="Burger", image="https://images.unsplash.com/photo-1586190848861-99aa4a171e90?w=800&q=80", price=899.00),
            MenuItem(restaurant_id=r1.id, title="Crispy Fried Chicken Sandwich", category="Burger", image="https://images.unsplash.com/photo-1625813506062-0aeb1d7a094b?w=800&q=80", price=450.00),
            MenuItem(restaurant_id=r1.id, title="Smoked BBQ Ribs", category="American", image="https://images.unsplash.com/photo-1544025162-d76694265947?w=800&q=80", price=1250.00),
            MenuItem(restaurant_id=r1.id, title="Loaded Cheese Fries", category="Sides", image="https://images.unsplash.com/photo-1576107232684-1279f390859f?w=800&q=80", price=299.00),
            
            # Italian
            MenuItem(restaurant_id=r2.id, title="Truffle Mushroom Risotto", category="Italian", image="https://images.unsplash.com/photo-1633337474564-9d0451a56bc3?w=800&q=80", price=750.00),
            MenuItem(restaurant_id=r2.id, title="Handcrafted Neapolitan Pizza", category="Pizza", image="https://images.unsplash.com/photo-1595854341625-f33ee10dbf94?w=800&q=80", price=699.00),
            MenuItem(restaurant_id=r2.id, title="Spaghetti Carbonara", category="Pasta", image="https://images.unsplash.com/photo-1612874742237-6526221588e3?w=800&q=80", price=550.00),
            MenuItem(restaurant_id=r2.id, title="Tiramisu Classico", category="Desserts", image="https://images.unsplash.com/photo-1571115177098-24ec42ed204d?w=800&q=80", price=399.00),
            
            # Japanese
            MenuItem(restaurant_id=r3.id, title="Omakase Sushi Platter", category="Sushi", image="https://images.unsplash.com/photo-1553621042-f6e147245754?w=800&q=80", price=2499.00),
            MenuItem(restaurant_id=r3.id, title="Rich Tonkotsu Ramen", category="Japanese", image="https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=800&q=80", price=650.00),
            MenuItem(restaurant_id=r3.id, title="Chicken Teriyaki Bento", category="Japanese", image="https://images.unsplash.com/photo-1580959086438-e698889aa7c8?w=800&q=80", price=599.00),
            MenuItem(restaurant_id=r3.id, title="Matcha Mochi Ice Cream", category="Desserts", image="https://images.unsplash.com/photo-1563805042-7684c8a9e9ce?w=800&q=80", price=250.00),
            
            # Vegan/Healthy
            MenuItem(restaurant_id=r4.id, title="Avocado Quinoa Bowl", category="Healthy", image="https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=800&q=80", price=450.00),
            MenuItem(restaurant_id=r4.id, title="Grilled Beyond Burger", category="Vegan", image="https://images.unsplash.com/photo-1594212202810-b971a815a519?w=800&q=80", price=599.00),
            MenuItem(restaurant_id=r4.id, title="Roasted Sweet Potato Salad", category="Salad", image="https://images.unsplash.com/photo-1505253716362-afaea1d3d1af?w=800&q=80", price=399.00),
            MenuItem(restaurant_id=r4.id, title="Organic Acai Smoothie", category="Beverages", image="https://images.unsplash.com/photo-1556881286-fc6915169721?w=800&q=80", price=299.00),
            
            # Mixed Premium
            MenuItem(restaurant_id=r1.id, title="Lobster Mac & Cheese", category="Premium", image="https://images.unsplash.com/photo-1608897013039-887f214b9830?w=800&q=80", price=1499.00),
            MenuItem(restaurant_id=r2.id, title="Prosciutto & Arugula Flatbread", category="Pizza", image="https://images.unsplash.com/photo-1513104890138-7c749659a591?w=800&q=80", price=799.00),
            MenuItem(restaurant_id=r3.id, title="Spicy Salmon Poke Bowl", category="Japanese", image="https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=800&q=80", price=699.00),
            MenuItem(restaurant_id=r4.id, title="Oat Milk Cappuccino", category="Beverages", image="https://images.unsplash.com/photo-1534040385115-33dcb3acbd5b?w=800&q=80", price=199.00),
        ]
        
        db.session.add_all(items)
        db.session.commit()
        print(f"Added {len(items)} premium items to the database.")

if __name__ == '__main__':
    add_items()
