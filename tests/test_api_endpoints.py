import pytest
from app import create_app
from database.db import db


@pytest.fixture
def client():
    db.reset()

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_health_endpoint(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json["status"] == "UP"


def test_get_books(client):
    response = client.get("/api/books")

    assert response.status_code == 200
    assert response.json["count"] == 2


def test_get_users(client):
    response = client.get("/api/users")

    assert response.status_code == 200
    assert response.json["count"] == 2


def test_add_book(client):
    response = client.post(
        "/api/books",
        json={
            "book_id": "BTEST",
            "title": "Python",
            "author": "John",
            "isbn": "111",
            "total_copies": 5
        }
    )

    assert response.status_code == 201
    assert response.json["title"] == "Python"


def test_add_user(client):
    response = client.post(
        "/api/users",
        json={
            "user_id": "UTEST",
            "name": "Alice",
            "email": "alice@example.com"
        }
    )

    assert response.status_code == 201
    assert response.json["name"] == "Alice"
