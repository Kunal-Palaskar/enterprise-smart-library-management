from flask import Blueprint, request, jsonify
from app.models.book import Book
from app.models.user import User
from app.services.library_service import LibraryService

api = Blueprint("api", __name__)

library = LibraryService()


@api.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "message": "Library API is running"
    })


@api.route("/api/books", methods=["GET"])
def get_books():
    books = library.get_all_books()
    return jsonify([book.to_dict() for book in books])


@api.route("/api/books", methods=["POST"])
def add_book():
    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    required_fields = ["book_id", "title", "author", "isbn", "quantity"]

    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required book fields"}), 400

    book = Book(
        data["book_id"],
        data["title"],
        data["author"],
        data["isbn"],
        data["quantity"]
    )

    library.add_book(book)

    return jsonify(book.to_dict()), 201


@api.route("/api/users", methods=["GET"])
def get_users():
    users = library.get_all_users()
    return jsonify([user.to_dict() for user in users])


@api.route("/api/users", methods=["POST"])
def add_user():
    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    required_fields = ["user_id", "name", "email"]

    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required user fields"}), 400

    user = User(
        data["user_id"],
        data["name"],
        data["email"],
        data.get("role", "member")
    )

    library.add_user(user)

    return jsonify(user.to_dict()), 201
