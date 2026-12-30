
import pytest
from app.services.library_service import LibraryService
from database.db import db


@pytest.fixture(autouse=True)
def reset_database():
    db.reset()


def test_add_book():
    book, error = LibraryService.add_book(
        "B101", "Python Programming", "John Smith",
        "9780130000001", 5
    )

    assert error is None
    assert book["title"] == "Python Programming"
    assert book["total_copies"] == 5


def test_get_book():
    LibraryService.add_book(
        "B101", "Python Programming", "John Smith",
        "9780130000001", 5
    )

    result = LibraryService.get_book("B101")

    assert result is not None
    assert result["title"] == "Python Programming"


def test_get_all_books():
    LibraryService.add_book("B101", "Python", "John", "111", 5)
    LibraryService.add_book("B102", "Java", "Smith", "222", 3)

    assert len(db.books) == 4


def test_add_book_missing_details():
    book, error = LibraryService.add_book(
        "", "Python", "John", "111", 5
    )

    assert book is None
    assert error == "Book details are required"


def test_add_duplicate_book():
    LibraryService.add_book("B101", "Python", "John", "111", 5)

    book, error = LibraryService.add_book(
        "B101", "Java", "Smith", "222", 3
    )

    assert book is None
    assert error == "Book already exists"


@pytest.mark.parametrize("copies", [0, -1, 1.5, True])
def test_invalid_book_copies(copies):
    book, error = LibraryService.add_book(
        "B101", "Python", "John", "111", copies
    )

    assert book is None
    assert error == "Total copies must be at least 1"


def test_search_books_by_title():
    results = LibraryService.search_books("Cloud")

    assert len(results) == 1
    assert results[0]["book_id"] == "B001"


def test_search_books_by_author():
    results = LibraryService.search_books("Linus")

    assert len(results) == 1


def test_search_books_by_isbn():
    results = LibraryService.search_books("978-0134685991")

    assert len(results) == 1


def test_search_books_no_match():
    results = LibraryService.search_books("Unknown Book")

    assert results == []

