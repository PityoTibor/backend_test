import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.core.database import Base, engine
from app.tests.utils import get_auth_headers

client = TestClient(app)


@pytest.fixture(scope="function", autouse=True)
def setup_and_teardown():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_create_user_success():
    response = client.post(
        "/users/",
        json={
            "email": "user1@example.com",
            "password": "StrongPass1",
            "birth_year": 1995,
            "birth_place": "Budapest",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "user1@example.com"
    assert "uuid" in data


def test_create_user_invalid_email():
    response = client.post(
        "/users/",
        json={
            "email": "invalidemail",
            "password": "StrongPass1",
            "birth_year": 1995,
        },
    )
    assert response.status_code == 422


def test_get_all_users():
    headers = get_auth_headers(client)
    client.post(
        "/users/",
        json={
            "email": "user2@example.com",
            "password": "StrongPass1",
            "birth_year": 1990,
        },
    )
    response = client.get("/users", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


def test_get_user_by_id():
    headers = get_auth_headers(client)
    create = client.post(
        "/users/",
        json={
            "email": "user3@example.com",
            "password": "StrongPass1",
            "birth_year": 1991,
        },
    )
    user_id = create.json()["uuid"]

    response = client.get(f"/users/{user_id}", headers=headers)
    assert response.status_code == 200
    assert response.json()["email"] == "user3@example.com"


def test_get_user_not_found():
    headers = get_auth_headers(client)
    response = client.get(
        "/users/00000000-0000-0000-0000-000000000000", headers=headers
    )
    assert response.status_code == 404


def test_update_user_success():
    headers = get_auth_headers(client)
    create = client.post(
        "/users/",
        json={
            "email": "user4@example.com",
            "password": "StrongPass1",
            "birth_year": 1992,
        },
    )
    user_id = create.json()["uuid"]

    response = client.put(
        f"/users/{user_id}",
        json={"birth_place": "Debrecen"},
        headers=headers,
    )
    assert response.status_code == 200
    assert response.json()["birth_place"] == "Debrecen"


def test_update_user_not_found():
    headers = get_auth_headers(client)
    response = client.put(
        "/users/00000000-0000-0000-0000-000000000000",
        json={"birth_place": "Nowhere"},
        headers=headers,
    )
    assert response.status_code == 404


def test_delete_user_success():
    headers = get_auth_headers(client)
    create = client.post(
        "/users/",
        json={
            "email": "user5@example.com",
            "password": "StrongPass1",
            "birth_year": 1993,
        },
    )
    user_id = create.json()["uuid"]

    response = client.delete(f"/users/{user_id}", headers=headers)
    assert response.status_code == 200
    assert "deleted" in response.json()["detail"].lower()


def test_delete_user_not_found():
    headers = get_auth_headers(client)
    response = client.delete(
        "/users/00000000-0000-0000-0000-000000000000", headers=headers
    )
    assert response.status_code == 404
