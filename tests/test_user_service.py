from app.models.user import User
from app.services.library_service import LibraryService


def test_add_user():
    library = LibraryService()

    user = User(1, "Alice", "alice@example.com")

    result = library.add_user(user)

    assert result.name == "Alice"
    assert result.email == "alice@example.com"


def test_get_user():
    library = LibraryService()

    user = User(1, "Alice", "alice@example.com")
    library.add_user(user)

    result = library.get_user(1)

    assert result is not None
    assert result.name == "Alice"


def test_get_all_users():
    library = LibraryService()

    user1 = User(1, "Alice", "alice@example.com")
    user2 = User(2, "Bob", "bob@example.com")

    library.add_user(user1)
    library.add_user(user2)

    assert len(library.get_all_users()) == 2
