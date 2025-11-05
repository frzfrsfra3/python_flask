from flask import Blueprint, jsonify, request
from models import db, Magazine
from auth_required import token_required

magazines_bp = Blueprint("magazines", __name__, url_prefix="/api/magazines")

@magazines_bp.get("/")

def get_all():
    mags = Magazine.query.all()
    return jsonify([m.to_dict() for m in mags])

@magazines_bp.post("/")
@token_required
def create(current_user):
    data = request.get_json()
    mag = Magazine(title=data["title"], description=data.get("description", ""))
    db.session.add(mag)
    db.session.commit()
    return jsonify(mag.to_dict()), 201
