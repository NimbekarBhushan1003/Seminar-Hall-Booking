from flask import Blueprint, request, jsonify
from app.db import get_db_connection

booking_bp = Blueprint("booking", __name__)

@booking_bp.route("/", methods=["GET"])
def health():
    return "API is working"

@booking_bp.route("/bookings", methods=["GET"])
def get_bookings():
    conn = get_db_connection()
    bookings = conn.execute("SELECT * FROM bookings").fetchall()
    conn.close()
    return jsonify([dict(row) for row in bookings])

@booking_bp.route("/book", methods=["POST"])
def book_hall():
    if not request.is_json:
        return jsonify({"error": "Request body must be JSON"}), 400

    data = request.get_json()

    if "people_count" not in data:
        return jsonify({"error": "People count is required"}), 400

    people_count = data["people_count"]

    if people_count <= 0:
        return jsonify({"error": "Invalid people count"}), 400

    if people_count > 1000:
        return jsonify({"error": "No hall can accommodate more than 1000"}), 400

    conn = get_db_connection()
    halls = conn.execute(
        "SELECT * FROM halls ORDER BY capacity"
    ).fetchall()

    selected_hall = None
    for hall in halls:
        if hall["capacity"] >= people_count:
            selected_hall = hall["hall_name"]
            break

    if not selected_hall:
        return jsonify({"error": "No hall available"}), 400

    cursor = conn.execute(
        "INSERT INTO bookings (hall_name, people_count) VALUES (?, ?)",
        (selected_hall, people_count)
    )
    booking_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return jsonify({
        "booking_id": booking_id,
        "hall": selected_hall
    }), 201
