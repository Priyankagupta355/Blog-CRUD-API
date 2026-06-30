from flask import Flask

from config import Config
from database.db import db, migrate
from models.blog_model import Blog
from routes.blog_routes import blog_bp

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)
migrate.init_app(app,db)

# Register Blueprint
app.register_blueprint(blog_bp)

@app.route("/")
def home():
    return {
        "message": "Blog Backend API Running Successfully"
    }

if __name__ == "__main__":
    print(app.url_map)
    with app.app_context():
        db.create_all()
    app.run(debug=True)