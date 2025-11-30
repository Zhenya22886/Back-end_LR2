from datetime import datetime, timezone
from flask import jsonify, request

from app import app


@app.get("/healthcheck")
def healthcheck():
    return jsonify({
        "status": "ok",
        "date": datetime.now(timezone.utc).isoformat()
    }), 200

users = {}

categories = {}

records = {}

next_user_id = 1
next_category_id = 1
next_record_id = 1


def error_response(message: str, status_code: int = 400):
    
    return jsonify({"error": message}), status_code

@app.get("/user/<int:user_id>")
def get_user(user_id: int):
    user = users.get(user_id)
    if not user:
        return error_response("User not found", 404)
    return jsonify(user), 200


@app.delete("/user/<int:user_id>")
def delete_user(user_id: int):
    
    if user_id not in users:
        return error_response("User not found", 404)

    del users[user_id]

    to_delete = [rid for rid, rec in records.items() if rec["user_id"] == user_id]
    for rid in to_delete:
        del records[rid]

    return jsonify({"status": "deleted"}), 200


@app.post("/user")
def create_user():
    global next_user_id
    data = request.get_json(silent=True) or {}

    name = data.get("name")
    if not name:
        return error_response("Field 'name' is required")

    user = {
        "id": next_user_id,
        "name": name,
    }
    users[next_user_id] = user
    next_user_id += 1

    return jsonify(user), 201


@app.get("/users")
def list_users():
    return jsonify(list(users.values())), 200