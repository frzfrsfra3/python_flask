from flask import Blueprint, jsonify, request
from models import db, Subscription

subs_bp = Blueprint("subscriptions", __name__, url_prefix="/api/subscriptions")

@subs_bp.get("/")
def get_subs():
    subs = Subscription.query.all()
    return jsonify([s.to_dict() for s in subs])

@subs_bp.post("/")
def create_sub():
    data = request.get_json()
    sub = Subscription(user_id=data["user_id"], magazine_id=data["magazine_id"])
    db.session.add(sub)
    db.session.commit()
    return jsonify(sub.to_dict()), 201
