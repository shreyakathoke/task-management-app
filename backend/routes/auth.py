# routes/auth.py
from flask import Blueprint, request, jsonify
from extensions import db, bcrypt
from models import User
from flask_jwt_extended import create_access_token

# Create blueprint for auth routes
auth_bp = Blueprint("auth", __name__, url_prefix="/api/v1/auth")


# ----------------------------
# REGISTER USER
# ----------------------------
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if not data:
        return jsonify({"message": "No data sent"}), 400

    # Check all required fields
    required_fields = ["name", "email", "password", "role"]
    if not all(field in data for field in required_fields):
        return jsonify({"message": "Missing fields"}), 400

    # Check if email already exists
    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"message": "Email already exists"}), 400

    # Hash the password
    hashed_password = bcrypt.generate_password_hash(data["password"]).decode("utf-8")

    # Create new user
    user = User(
        name=data["name"],
        email=data["email"],
        password=hashed_password,
        role=data["role"]
    )

    try:
        db.session.add(user)
        db.session.commit()
        return jsonify({"message": "User registered successfully"}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"Registration failed: {str(e)}"}), 500


# ----------------------------
# LOGIN USER
# ----------------------------
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data or "email" not in data or "password" not in data:
        return jsonify({"message": "Email and password are required"}), 400

    # Find user by email
    user = User.query.filter_by(email=data["email"]).first()

    # Check password
    if not user or not bcrypt.check_password_hash(user.password, data["password"]):
        return jsonify({"message": "Invalid credentials"}), 401

    # Create JWT token
    token = create_access_token(identity=user.id)

    return jsonify({
        "token": token,
        "role": user.role,
        "name": user.name,
        "email": user.email
    }), 200
