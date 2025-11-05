from flask import Flask, jsonify
from models import db, User
from flask_cors import CORS
from routes.magazines import magazines_bp
from routes.articles import articles_bp
from routes.subscriptions import subs_bp
from routes.comments import comments_bp
from routes.auth_routes import auth_bp

import os

app = Flask(__name__)
# app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI', 'sqlite:///db.sqlite')
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/flask_test'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
CORS(app)

# 🟢 نُنشئ الجداول هنا عند بدء التطبيق
with app.app_context():
    db.create_all()
    if not User.query.filter_by(username='admin').first():
        from auth import hash_password
        u = User(username='admin', password_hash=hash_password('admin123'), role='admin')
        db.session.add(u)
        db.session.commit()

app.register_blueprint(auth_bp)
app.register_blueprint(magazines_bp)
app.register_blueprint(articles_bp)
app.register_blueprint(subs_bp)
app.register_blueprint(comments_bp)

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
