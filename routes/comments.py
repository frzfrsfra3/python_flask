from flask import Blueprint, jsonify, request
from models import db, Comment

comments_bp = Blueprint("comments", __name__, url_prefix="/api/comments")

@comments_bp.get("/")
def get_comments():
    comments = Comment.query.all()
    return jsonify([c.to_dict() for c in comments])

@comments_bp.post("/")
def create_comment():
    data = request.get_json()
    comment = Comment(
        user_id=data["user_id"],
        article_id=data["article_id"],
        text=data["text"]
    )
    db.session.add(comment)
    db.session.commit()
    return jsonify(comment.to_dict()), 201
