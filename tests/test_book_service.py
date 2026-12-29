from app.models.book import Book
from app.services.library_service import LibraryService


def test_add_book():
    library = LibraryService()

    book = Book(
        1,
        "Python Programming",
        "John Smith",
        "9780130000001",
        5
    )

    result = library.add_book(book)

    assert result.title == "Python Programming"
    assert result.quantity == 5


def test_get_book():
    library = LibraryService()

    book = Book(
        1,
        "Python Programming",
        "John Smith",
        "9780130000001",
        5
    )

    library.add_book(book)

    result = library.get_book(1)

    assert result is not None
    assert result.title == "Python Programming"


def test_get_all_books():
    library = LibraryService()

    book1 = Book(1, "Python", "John", "111", 5)
    book2 = Book(2, "Java", "Smith", "222", 3)

    library.add_book(book1)
    library.add_book(book2)

    assert len(library.get_all_books()) == 2
