from flask import Blueprint, request
from werkzeug.security import generate_password_hash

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