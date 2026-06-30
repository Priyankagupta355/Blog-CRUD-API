from flask import request, jsonify

from validators.blog_validator import validate_blog
from services.blog_service import create_blog


def create_blog_controller():
    data = request.get_json()

    errors = validate_blog(data)

    if errors:
        return jsonify({
            "success": False,
            "errors": errors
        }), 400

    blog = create_blog(data)

    return jsonify({
        "success": True,
        "message": "Blog created successfully"
    }), 201