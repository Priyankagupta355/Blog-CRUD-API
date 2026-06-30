from datetime import datetime
from database.db import db

class Blog(db.Model):
    __tablename__ = "blogs"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100),nullable=False)
    description = db.Column(db.Text,nullable=False)
    author = db.Column(db.String(100),nullable=False)
    category = db.Column(db.String(50),nullable=False)
    status = db.Column(db.String(20),nullable=False,default="Draft")

    created_at = db.Column(db.DateTime,default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        default = datetime.utcnow,
        onupdate = datetime.utcnow
    )

    def __repr__(self):
        return f"<Blog {self.title}"