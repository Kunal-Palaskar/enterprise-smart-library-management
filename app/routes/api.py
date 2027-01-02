from flask import Blueprint, request, jsonify
from app.services.library_service import LibraryService

api = Blueprint("api", __name__)

library = LibraryService()


@api.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "UP",
        "service": "Enterprise Smart Library Management Platform",
        "version": "1.0.0"
    })


@api.route("/api/books", methods=["GET"])
def get_books():
    query = request.args.get("q", "")

    books = library.search_books(query)

    return jsonify({
        "count": len(books),
        "books": books
    })


@api.route("/api/users", methods=["GET"])
def get_users():
    return jsonify({
        "count": len(library.get_all_users()),
        "users": list(library.get_all_users())
    })


@api.route("/api/books", methods=["POST"])
def add_book():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    required_fields = ["book_id", "title", "author", "isbn"]

    if not all(data.get(field) for field in required_fields):
        return jsonify({"error": "Missing required book fields"}), 400

    book, error = library.add_book(
        data["book_id"],
        data["title"],
        data["author"],
        data["isbn"],
        data.get("total_copies", 1)
    )

    if error:
        return jsonify({"error": error}), 400

    return jsonify(book), 201


@api.route("/api/users", methods=["POST"])
def add_user():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    required_fields = ["user_id", "name", "email"]

    if not all(data.get(field) for field in required_fields):
        return jsonify({"error": "Missing required user fields"}), 400

    user, error = library.add_user(
        data["user_id"],
        data["name"],
        data["email"],
        data.get("role", "Student")
    )

    if error:
        return jsonify({"error": error}), 400

    return jsonify(user), 201


@api.route("/api/users/<user_id>", methods=["GET"])
def get_user(user_id):
    user = library.get_user(user_id)

    if user is None:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user)


@api.route("/api/borrow", methods=["POST"])
def borrow_book():
    data = request.get_json(silent=True)

    if not data or not data.get("user_id") or not data.get("book_id"):
        return jsonify({"error": "user_id and book_id are required"}), 400

    success, message = library.borrow_book(
        data["user_id"],
        data["book_id"]
    )

    if not success:
        return jsonify({"error": message}), 400

    return jsonify({"message": message}), 200


@api.route("/api/return", methods=["POST"])
def return_book():
    data = request.get_json(silent=True)

    if not data or not data.get("user_id") or not data.get("book_id"):
        return jsonify({"error": "user_id and book_id are required"}), 400

    success, message = library.return_book(
        data["user_id"],
        data["book_id"]
    )

    if not success:
        return jsonify({"error": message}), 400

    return jsonify({"message": message}), 200


@api.route("/api/loans", methods=["GET"])
def get_loans():
    from database.db import db

    status = request.args.get("status", "").upper()
    loans = db.loans

    if status:
        loans = [loan for loan in loans if loan.get("status") == status]

    return jsonify({
        "count": len(loans),
        "loans": loans
    })
