import pytest
from app import create_app
from models import db
from flask_jwt_extended import create_access_token

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    app.config["JWT_SECRET_KEY"] = "test-secret"
    with app.test_client() as client:
        yield client

def test_health_check(client):
    rv = client.get("/health")
    assert rv.status_code == 200

def test_signup(client):
    db.users().delete_many({"email": "test@example.com"})
    rv = client.post("/auth/signup", json={
        "name": "Test User",
        "email": "test@example.com",
        "password": "password123"
    })
    assert rv.status_code == 201
    assert "access_token" in rv.get_json()

def test_login(client):
    rv = client.post("/auth/login", json={
        "email": "test@example.com",
        "password": "password123"
    })
    assert rv.status_code == 200
    assert "access_token" in rv.get_json()

def test_dashboard_requires_auth(client):
    rv = client.get("/dashboard")
    assert rv.status_code == 401

def test_dashboard_with_auth(client):
    with client.application.app_context():
        token = create_access_token(identity="test_user_id")
    rv = client.get("/dashboard", headers={"Authorization": f"Bearer {token}"})
    assert rv.status_code == 200
