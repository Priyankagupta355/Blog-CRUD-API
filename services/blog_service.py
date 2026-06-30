from database.db import db
from models.blog_model import Blog

def create_blog(data):

    blog = Blog(
        title = data["title"],
        description = data["description"],
        author = data["author"],
        category = data["category"]
    )

    db.session.add(blog)
    db.session.commit()

    return {
        "success": True,
        "message": "Blog deleted successfully"
    }, 200