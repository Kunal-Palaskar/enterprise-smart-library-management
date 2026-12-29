from app.models.book import Book
from app.models.user import User
from app.services.library_service import LibraryService


def setup_library():
    library = LibraryService()

    book = Book(1, "Python", "John", "111", 5)
    user = User(1, "Alice", "alice@example.com")

    library.add_book(book)
    library.add_user(user)

    return library, book, user


def test_borrow_book():
    library, book, user = setup_library()

    result = library.borrow_book(1, 1)

    assert result is True
    assert book.available == 4
    assert 1 in user.borrowed_books


def test_return_book():
    library, book, user = setup_library()

    library.borrow_book(1, 1)
    result = library.return_book(1, 1)

    assert result is True
    assert book.available == 5
    assert 1 not in user.borrowed_books


def test_borrow_unavailable_book():
    library, book, user = setup_library()

    book.available = 0

    result = library.borrow_book(1, 1)

    assert result is False
    assert book.available == 0


def test_return_not_borrowed_book():
    library, book, user = setup_library()

    result = library.return_book(1, 1)

    assert result is False
    assert book.available == 5
