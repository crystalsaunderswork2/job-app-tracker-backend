import jwt
from datetime import datetime, timedelta, timezone

from flask import Blueprint, current_app, request
from werkzeug.security import check_password_hash, generate_password_hash

from . import db
from .models import User

main_bp = Blueprint("main", __name__)


@main_bp.route("/health")
def health_check():
    return {"status": "ok"}, 200


@main_bp.route("/auth/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}
    username = data.get("username")
    password = data.get("password")

    if not username:
        return {
            "code": "validation_error",
            "message": "Username is required.",
            "field": "username",
        }, 400

    if not password:
        return {
            "code": "validation_error",
            "message": "Password is required.",
            "field": "password",
        }, 400

    if len(password) < 8:
        return {
            "code": "validation_error",
            "message": "Password must be at least 8 characters.",
            "field": "password",
        }, 400

    existing = User.query.filter_by(username=username).first()
    if existing:
        return {
            "code": "username_taken",
            "message": "Username is already taken.",
            "field": "username",
        }, 409

    user = User(
        username=username,
        password_hash=generate_password_hash(password, method="pbkdf2:sha256"),
    )
    db.session.add(user)
    db.session.commit()

    return {"id": user.id, "username": user.username}, 201


@main_bp.route("/auth/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    username = data.get("username")
    password = data.get("password")

    user = User.query.filter_by(username=username).first()
    if user is None or not password or not check_password_hash(user.password_hash, password):
        return {
            "code": "invalid_credentials",
            "message": "Invalid username or password.",
            "field": "username",
        }, 401

    minutes = current_app.config["JWT_ACCESS_TOKEN_EXPIRES_MINUTES"]
    exp = int((datetime.now(timezone.utc) + timedelta(minutes=minutes)).timestamp())

    payload = {
        "sub": str(user.id),
        "role": "user",
        "exp": exp,
    }
    token = jwt.encode(payload, current_app.config["JWT_SECRET_KEY"], algorithm="HS256")

    return {"access_token": token}, 200