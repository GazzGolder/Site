from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

# Простая "база данных" в памяти
items = [
    {"id": 1, "name": "Item One", "description": "First item"},
    {"id": 2, "name": "Item Two", "description": "Second item"},
]

# Фронтенд
@app.route("/")
def index():
    return render_template("index.html")

# REST API
@app.route("/api/items", methods=["GET"])
def get_items():
    return jsonify(items)

@app.route("/api/items/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = next((i for i in items if i["id"] == item_id), None)
    if item is None:
        return jsonify({"error": "Not found"}), 404
    return jsonify(item)

@app.route("/api/items", methods=["POST"])
def create_item():
    data = request.get_json()
    if not data or "name" not in data:
        return jsonify({"error": "name is required"}), 400
    new_item = {
        "id": max(i["id"] for i in items) + 1 if items else 1,
        "name": data["name"],
        "description": data.get("description", ""),
    }
    items.append(new_item)
    return jsonify(new_item), 201

@app.route("/api/items/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    global items
    items = [i for i in items if i["id"] != item_id]
    return jsonify({"message": "Deleted"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
