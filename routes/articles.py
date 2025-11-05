from flask import Blueprint, jsonify, request
from models import db, Article

articles_bp = Blueprint("articles", __name__, url_prefix="/api/articles")

@articles_bp.get("/")
def get_articles():
    articles = Article.query.all()
    return jsonify([a.to_dict() for a in articles])

@articles_bp.post("/")
def create_article():
    data = request.get_json()
    article = Article(
        title=data["title"],
        content=data.get("content", ""),
        magazine_id=data["magazine_id"]
    )
    db.session.add(article)
    db.session.commit()
    return jsonify(article.to_dict()), 201
