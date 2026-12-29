import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_health_endpoint(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_get_books(client):
    response = client.get("/api/books")

    assert response.status_code == 200
    assert response.json == []


def test_get_users(client):
    response = client.get("/api/users")

    assert response.status_code == 200
    assert response.json == []


def test_add_book(client):
    response = client.post(
        "/api/books",
        json={
            "book_id": 1,
            "title": "Python",
            "author": "John",
            "isbn": "111",
            "quantity": 5
        }
    )

    assert response.status_code == 201
    assert response.json["title"] == "Python"


def test_add_user(client):
    response = client.post(
        "/api/users",
        json={
            "user_id": 1,
            "name": "Alice",
            "email": "alice@example.com"
        }
    )

    assert response.status_code == 201
    assert response.json["name"] == "Alice"
