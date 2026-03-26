from app import app
from models import db, User, Restaurant, MenuItem
from werkzeug.security import generate_password_hash

def seed_data():
    with app.app_context():
        db.create_all()
        
        # Check if already seeded
        if User.query.first():
            print("Database already seeded.")
            return

        # 1. Create Users
        admin = User(name="Admin User", email="admin@test.com", password_hash=generate_password_hash("password"), role="Admin")
        customer = User(name="Test Customer", email="customer@test.com", password_hash=generate_password_hash("password"), role="Customer")
        owner = User(name="Restaurant Owner", email="owner@test.com", password_hash=generate_password_hash("password"), role="RestaurantOwner")
        driver = User(name="Test Driver", email="driver@test.com", password_hash=generate_password_hash("password"), role="Driver")
        db.session.add_all([admin, customer, owner, driver])
        db.session.commit()

        # 2. Create Restaurants
        r1 = Restaurant(owner_id=owner.id, title="Burger King", category="American • Burgers", image="https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&q=80&w=800", rating=4.8, price_level=299.0, delivery_time="15-25 min", phone="+91 98765 43210", address="123 Food Street, Mumbai")
        r2 = Restaurant(owner_id=owner.id, title="Pizza Hut", category="Italian • Pizza", image="https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&q=80&w=800", rating=4.5, price_level=499.0, delivery_time="25-35 min", phone="+91 87654 32109", address="45 Pizza Avenue, Delhi")
        r3 = Restaurant(owner_id=owner.id, title="Sushi Time", category="Japanese • Sushi", image="https://images.unsplash.com/photo-1579871494447-9811cf80d66c?auto=format&fit=crop&q=80&w=800", rating=4.9, price_level=699.0, delivery_time="30-45 min", phone="+91 76543 21098", address="78 Sakura Lane, Bangalore")
        r4 = Restaurant(owner_id=owner.id, title="Vegan Haven", category="Healthy • Vegan", image="https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&q=80&w=800", rating=4.7, price_level=349.0, delivery_time="20-30 min", phone="+91 65432 10987", address="12 Green Road, Pune")
        db.session.add_all([r1, r2, r3, r4])
        db.session.commit()

        # 3. Create Menu Items
        m1 = MenuItem(restaurant_id=r1.id, title="Classic Cheeseburger", category="Burger", image="https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&q=80&w=800", price=199.00)
        m2 = MenuItem(restaurant_id=r1.id, title="Double Bacon Burger", category="Burger", image="https://images.unsplash.com/photo-1594212202810-b971a815a519?auto=format&fit=crop&q=80&w=800", price=349.00)
        m3 = MenuItem(restaurant_id=r2.id, title="Margherita Pizza", category="Pizza", image="https://images.unsplash.com/photo-1574071318508-1cdbab80d002?auto=format&fit=crop&q=80&w=800", price=399.00)
        m4 = MenuItem(restaurant_id=r2.id, title="Pepperoni Paradise", category="Pizza", image="https://images.unsplash.com/photo-1628840042765-356cda07504e?auto=format&fit=crop&q=80&w=800", price=449.00)
        m5 = MenuItem(restaurant_id=r3.id, title="Spicy Tuna Roll", category="Sushi", image="https://images.unsplash.com/photo-1579871494447-9811cf80d66c?auto=format&fit=crop&q=80&w=800", price=299.00)
        m6 = MenuItem(restaurant_id=r3.id, title="Dragon Roll Menu", category="Sushi", image="https://images.unsplash.com/photo-1553621042-f6e147245754?auto=format&fit=crop&q=80&w=800", price=399.00)
        m7 = MenuItem(restaurant_id=r4.id, title="Chocolate Lava Cake", category="Desserts", image="https://images.unsplash.com/photo-1624353365286-3f8d62daad51?auto=format&fit=crop&q=80&w=800", price=149.00)
        db.session.add_all([m1, m2, m3, m4, m5, m6, m7])
        db.session.commit()

        print("Database seeded successfully.")

if __name__ == '__main__':
    seed_data()
