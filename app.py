from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity, get_jwt
from models import db, User, Restaurant, MenuItem, Order, OrderItem
from werkzeug.security import generate_password_hash, check_password_hash
from flask_socketio import SocketIO, emit

app = Flask(__name__)
# Enable CORS for the Vite frontend domain
CORS(app)

# App Config
app.config['SECRET_KEY'] = 'super-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///foodsystem.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'jwt-super-secret-key'

# Initialize Extensions
db.init_app(app)
jwt = JWTManager(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Ensure tables exist (on first run, use seed.py to populate)
with app.app_context():
    db.create_all()

# --- UI ROUTES (JINJA TEMPLATES) ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login')
def login_page():
    return render_template('login.html')

@app.route('/checkout')
def checkout_page():
    return render_template('checkout.html')

@app.route('/restaurant/dashboard')
def restaurant_dashboard():
    return render_template('restaurant.html')

@app.route('/driver/dashboard')
def driver_dashboard():
    return render_template('driver.html')

@app.route('/tracking/<int:order_id>')
def tracking_page(order_id):
    return render_template('tracking.html', order_id=order_id)

# --- API ROUTES ---

@app.route('/api/restaurants', methods=['GET'])
def get_restaurants():
    rests = Restaurant.query.filter_by(is_active=True).all()
    results = []
    for r in rests:
        results.append({
            "id": r.id,
            "title": r.title,
            "category": r.category,
            "image": r.image,
            "rating": r.rating,
            "price": r.price_level,
            "deliveryTime": r.delivery_time,
            "phone": r.phone,
            "address": r.address
        })
    return jsonify({"restaurants": results})

@app.route('/api/menu', methods=['GET'])
def get_menu():
    category = request.args.get('category', 'All')
    query = MenuItem.query
    if category != 'All':
        query = query.filter(MenuItem.category.ilike(f'%{category}%'))
    
    items = query.all()
    results = []
    for i in items:
        results.append({
            "id": i.id,
            "restaurant_id": i.restaurant_id,
            "title": i.title,
            "category": i.category,
            "image": i.image,
            "price": i.price,
            "rating": 4.5, # mock rating since it's not on the model
            "deliveryTime": "20-30 min" # mock delivery time
        })
    return jsonify({"items": results})

@app.route('/api/checkout', methods=['POST'])
def handle_checkout():
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    customer_info = data.get('customer', {})
    items = data.get('items', [])
    total = data.get('total', 0)

    # Simple checkout log for now
    print(f"\n--- NEW ORDER RECEIVED ---")
    print(f"Customer: {customer_info.get('name', 'Guest')}")
    print(f"Total Amount: ₹{total}")
    print("--------------------------\n")
    
    order_data = {
        "id": 999,
        "customer": customer_info.get('name', 'Guest'),
        "total": total,
        "items": items,
        "status": "Pending"
    }
    
    # Broadcast to all connected socket clients (e.g. Restaurants)
    socketio.emit('new_order', order_data)
    
    return jsonify({"message": "Order placed successfully", "order_id": 999}), 201

# --- AUTH ROUTES ---

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    role = data.get('role', 'Customer') # Allowed via input for testing

    if not name or not email or not password:
        return jsonify({"error": "Missing fields"}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({"error": "User already exists"}), 409

    new_user = User(
        name=name,
        email=email,
        password_hash=generate_password_hash(password),
        role=role
    )
    db.session.add(new_user)
    db.session.commit()

    access_token = create_access_token(identity=str(new_user.id), additional_claims={"role": new_user.role})

    return jsonify({
        "message": "User registered successfully", 
        "user": {"id": new_user.id, "name": new_user.name, "email": new_user.email, "role": new_user.role},
        "token": access_token
    }), 201


@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    user = User.query.filter_by(email=email).first()
    
    if not user or not check_password_hash(user.password_hash, password):
        return jsonify({"error": "Invalid email or password"}), 401

    access_token = create_access_token(identity=str(user.id), additional_claims={"role": user.role})
    
    return jsonify({
        "message": "Login successful",
        "user": {"id": user.id, "name": user.name, "email": user.email, "role": user.role},
        "token": access_token
    }), 200

# --- SOCKET ROUTES ---
@socketio.on('connect')
def handle_connect():
    print('Client connected to Socket.IO')

@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected from Socket.IO')

@socketio.on('update_order_status')
def handle_update_order(data):
    # data: { orderId: 206, status: 'Preparing' }
    # Broadcast to customers and drivers tracking this order
    emit('order_status_update', data, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)
