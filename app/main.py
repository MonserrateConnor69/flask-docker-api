from flask import Flask, request, jsonify
from flask_cors import CORS
from crud import init_db, get_items, add_item, delete_item, create_user, verify_user

app = Flask(__name__)
CORS(app)

db = init_db()

@app.route('/')
def home():
    return jsonify({"message": "Flask App is running!"})

# --- ITEM ROUTES ---
@app.route('/items', methods=['GET'])
def read_items():
    return jsonify(get_items(db))

@app.route('/items', methods=['POST'])
def create_item():
    data = request.get_json()
    return jsonify(add_item(db, data))

@app.route('/items/<item_id>', methods=['DELETE'])
def delete_item_route(item_id):
    return jsonify(delete_item(db, item_id))

# --- NEW: AUTHENTICATION ROUTES ---
@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    # Require both username and password
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({"error": "Missing username or password"}), 400
    return jsonify(create_user(db, data.get('username'), data.get('password')))

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({"error": "Missing username or password"}), 400
    return jsonify(verify_user(db, data.get('username'), data.get('password')))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)