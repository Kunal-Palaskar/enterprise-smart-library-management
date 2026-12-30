
import pytest
from app.services.library_service import LibraryService
from database.db import db


@pytest.fixture(autouse=True)
def reset_database():
    db.reset()


def setup_library():
    LibraryService.add_book("B101", "Python", "John", "111", 5)
    LibraryService.add_user("U201", "Alice", "alice@example.com")

    return db.books["B101"], db.users["U201"]


def test_borrow_book():
    book, user = setup_library()

    success, message = LibraryService.borrow_book("U201", "B101")

    assert success is True
    assert book["available_copies"] == 4
    assert user["active_loans"] == 1


def test_return_book():
    book, user = setup_library()

    LibraryService.borrow_book("U201", "B101")
    success, message = LibraryService.return_book("U201", "B101")

    assert success is True
    assert book["available_copies"] == 5
    assert user["active_loans"] == 0


def test_borrow_unavailable_book():
    book, user = setup_library()

    book["available_copies"] = 0

    success, message = LibraryService.borrow_book("U201", "B101")

    assert success is False
    assert book["available_copies"] == 0


def test_return_not_borrowed_book():
    book, user = setup_library()

    success, message = LibraryService.return_book("U201", "B101")

    assert success is False
    assert book["available_copies"] == 5
