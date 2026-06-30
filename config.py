import os 

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = "ef57ab6d2b927cebfbef10cd2af083f7f37596dc389aeecd"

    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR,'blog.db')}"

    SQLALCHEMY_TRACK_MODIFICATIONS = False