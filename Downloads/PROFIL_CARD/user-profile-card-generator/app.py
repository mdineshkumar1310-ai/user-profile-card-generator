from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024  # reject oversized requests

MAX_NAME = 100
MAX_BIO = 300
MAX_URL = 2048


def error(message, field=None):
    body = {"error": message}
    if field:
        body["field"] = field
    return jsonify(body), 400


@app.after_request
def security_headers(response):
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; img-src 'self' https: data:; "
        "style-src 'self'; script-src 'self'"
    )
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


@app.errorhandler(413)
def too_large(_):
    return error("Request is too large.")


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/profile")
def profile():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return error("Request body must be valid JSON.")

    values = {}
    for key in ("name", "bio", "image_url"):
        value = data.get(key)
        if not isinstance(value, str):
            return error(f"{key.replace('_', ' ').capitalize()} is required.", key)
        values[key] = value.strip()

    name, bio, image_url = values["name"], values["bio"], values["image_url"]

    if not name:
        return error("Name is required.", "name")
    if len(name) > MAX_NAME:
        return error(f"Name must be {MAX_NAME} characters or fewer.", "name")
    if not bio:
        return error("Bio is required.", "bio")
    if len(bio) > MAX_BIO:
        return error(f"Bio must be {MAX_BIO} characters or fewer.", "bio")
    if not image_url:
        return error("Image URL is required.", "image_url")
    if (
        not image_url.startswith("https://")
        or len(image_url) <= len("https://")
        or len(image_url) > MAX_URL
        or any(c.isspace() for c in image_url)
    ):
        return error("Image URL must be a valid link starting with https://", "image_url")

    return jsonify({"name": name, "bio": bio, "image_url": image_url}), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
