from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from .models import User

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    user = User.query.filter_by(
        username=data.get("username"),
        password=data.get("password")
    ).first()

    if not user:
        return jsonify({"msg": "Invalid username or password"}), 401

    token = create_access_token(identity=user.id)

    return jsonify({
        "access_token": token,
        "token_type": "bearer"
    })