from flask import Blueprint

from controllers.blog_controller import create_blog_controller
from services.blog_service import delete_blog


blog_bp = Blueprint("blog",__name__)

blog_bp.route("/blogs",methods = ["POST"])(create_blog_controller)
