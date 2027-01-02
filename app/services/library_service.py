
from datetime import datetime, timezone
from database.db import db


class LibraryService:

    @staticmethod
    def add_user(user_id, name, email, role="Student"):
        if not user_id or not name or not email:
            return None, "User details are required"

        if user_id in db.users:
            return None, "User already exists"

        user = {
            "user_id": user_id,
            "name": name,
            "email": email,
            "role": role,
            "active_loans": 0
        }

        db.users[user_id] = user
        db.save()
        return user, None

    @staticmethod
    def get_user(user_id):
        return db.users.get(user_id)

    @staticmethod
    def get_all_users():
        return list(db.users.values())

    @staticmethod
    def delete_user(user_id):
        user = db.users.get(user_id)

        if user is None:
            return False, "User not found"

        if user["active_loans"] > 0:
            return False, "Cannot delete user with active loans"

        del db.users[user_id]
        db.save()
        return True, "User deleted successfully"

    @staticmethod
    def add_book(
        book_id,
        title,
        author,
        isbn,
        total_copies=1
    ):
        if not all([book_id, title, author, isbn]):
            return None, "Book details are required"

        if book_id in db.books:
            return None, "Book already exists"

        if (
            not isinstance(total_copies, int)
            or isinstance(total_copies, bool)
            or total_copies < 1
        ):
            return None, "Total copies must be at least 1"

        book = {
            "book_id": book_id,
            "title": title,
            "author": author,
            "isbn": isbn,
            "total_copies": total_copies,
            "available_copies": total_copies
        }

        db.books[book_id] = book
        db.save()
        return book, None

    @staticmethod
    def get_book(book_id):
        return db.books.get(book_id)

    @staticmethod
    def search_books(query=""):
        query = query.lower()

        return [
            book for book in db.books.values()
            if query in book["title"].lower()
            or query in book["author"].lower()
            or query in book["isbn"].lower()
        ]

    @staticmethod
    def borrow_book(user_id, book_id):
        user = db.users.get(user_id)
        book = db.books.get(book_id)

        if user is None:
            return False, "User not found"

        if book is None:
            return False, "Book not found"

        limit = 5 if user["role"].lower() == "faculty" else 3

        if user["active_loans"] >= limit:
            return False, "Borrowing limit reached"

        if book["available_copies"] <= 0:
            return False, "Book is out of stock"

        book["available_copies"] -= 1
        user["active_loans"] += 1

        loan = {
            "loan_id": f"L-{len(db.loans) + 1:04d}",
            "user_id": user_id,
            "book_id": book_id,
            "borrowed_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "status": "ACTIVE"
        }

        db.loans.append(loan)
        db.save()

        return True, "Book checked out successfully"

    @staticmethod
    def return_book(user_id, book_id):
        user = db.users.get(user_id)
        book = db.books.get(book_id)

        if user is None:
            return False, "User not found"

        if book is None:
            return False, "Book not found"

        loan = next(
            (
                item for item in db.loans
                if item["user_id"] == user_id
                and item["book_id"] == book_id
                and item["status"] == "ACTIVE"
            ),
            None
        )

        if loan is None:
            return False, "No active loan found"

        loan["status"] = "RETURNED"
        loan["returned_at"] = datetime.now(
            timezone.utc
        ).isoformat()

        book["available_copies"] += 1
        user["active_loans"] -= 1
        db.save()

        return True, "Book returned successfully"
