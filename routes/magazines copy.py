from flask import Blueprint, jsonify, request
from models import db, Magazine

magazines_bp = Blueprint("magazines", __name__, url_prefix="/api/magazines")

@magazines_bp.get("/")
def get_all():
    mags = Magazine.query.all()
    return jsonify([m.to_dict() for m in mags])

@magazines_bp.post("/")
def create():
    data = request.get_json()
    mag = Magazine(title=data["title"], description=data.get("description", ""))
    db.session.add(mag)
    db.session.commit()
    return jsonify(mag.to_dict()), 201
