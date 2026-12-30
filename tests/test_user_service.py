
import pytest
from app.services.library_service import LibraryService
from database.db import db


@pytest.fixture(autouse=True)
def reset_database():
    db.reset()


def test_add_user():
    user, error = LibraryService.add_user(
        "U201", "Alice", "alice@example.com"
    )

    assert error is None
    assert user["name"] == "Alice"


def test_get_user():
    LibraryService.add_user(
        "U201", "Alice", "alice@example.com"
    )

    result = LibraryService.get_user("U201")

    assert result is not None
    assert result["name"] == "Alice"


def test_get_all_users():
    LibraryService.add_user("U201", "Alice", "alice@example.com")
    LibraryService.add_user("U202", "Bob", "bob@example.com")

    assert len(LibraryService.get_all_users()) == 4


def test_add_user_missing_details():
    user, error = LibraryService.add_user("", "Alice", "alice@example.com")

    assert user is None
    assert error == "User details are required"


def test_add_duplicate_user():
    LibraryService.add_user("U201", "Alice", "alice@example.com")

    user, error = LibraryService.add_user(
        "U201", "Bob", "bob@example.com"
    )

    assert user is None
    assert error == "User already exists"


def test_delete_user():
    LibraryService.add_user("U201", "Alice", "alice@example.com")

    success, message = LibraryService.delete_user("U201")

    assert success is True
    assert LibraryService.get_user("U201") is None


def test_delete_missing_user():
    success, message = LibraryService.delete_user("U999")

    assert success is False
    assert message == "User not found"


def test_delete_user_with_active_loans():
    LibraryService.add_user("U201", "Alice", "alice@example.com")
    db.users["U201"]["active_loans"] = 1

    success, message = LibraryService.delete_user("U201")

    assert success is False
    assert message == "Cannot delete user with active loans"
