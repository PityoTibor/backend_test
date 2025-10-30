from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def get_auth_headers(client, email="tester@example.com", password="StrongPass1"):
    client.post("/users/", json={"email": email, "password": password, "birth_year": 1990})
    login = client.post("/auth/login", data={"username": email, "password": password})
    token = login.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

