def validate_blog(data):

    errors = {}

    title = data.get("title", "").strip()
    description = data.get("description","").strip()
    author = data.get("author","").strip()
    category = data.get("category","").strip()

    if not title:
        errors["title"] = "Title is required."

    elif len(title) < 5:
        errors["title"] = "Title must be at least 5 characters." 

    if not description:
        errors["description"] = "Description is required."

    elif len(description) < 20:
        errors["description"] = "Description must be at least 20 charcters."

    if not author:
        errors["author"] = "Author is required."

    if not category:
        errors["category"] = "Category is required." 

    return errors                     