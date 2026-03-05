from pymongo import MongoClient
import os
from bson import ObjectId
from werkzeug.security import generate_password_hash, check_password_hash

def init_db():
    uri = os.environ.get('MONGO_URI')
    client = MongoClient(uri)
    return client["FullStack"]

# --- ITEM FUNCTIONS ---
def get_items(db):
    items = []
    for item in db.items.find():
        items.append({"_id": str(item["_id"]), "name": item.get("name")})
    return items

def add_item(db, item_data):
    result = db.items.insert_one(item_data)
    return {"inserted_id": str(result.inserted_id)}

def delete_item(db, item_id):
    db.items.delete_one({"_id": ObjectId(item_id)})
    return {"status": "deleted"}

# --- NEW: USER AUTHENTICATION FUNCTIONS ---
def create_user(db, username, password):
    # Check if user already exists to prevent duplicates
    if db.users.find_one({"username": username}):
        return {"error": "User already exists!"}
    
    # Hash the password so it looks like gibberish in the database
    hashed_password = generate_password_hash(password)
    db.users.insert_one({"username": username, "password": hashed_password})
    return {"message": "User registered successfully!"}

def verify_user(db, username, password):
    # Find the user by their username
    user = db.users.find_one({"username": username})
    
    # Check if the user exists AND if the password matches the hash
    if user and check_password_hash(user['password'], password):
        return {"message": "Login successful!"}
    
    return {"error": "Invalid username or password"}