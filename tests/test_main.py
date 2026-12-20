import os

os.environ["DATABASE_URL"] = "sqlite://"
os.environ["SECRET_KEY"] = "test_secret_key"

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from database import Base, get_db

test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
Base.metadata.create_all(bind=test_engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


def get_token():
    client.post(
        "/auth/register",
        json={"username": "tanvir", "email": "tanvir@example.com", "password": "pass1234"},
    )
    response = client.post(
        "/auth/login",
        data={"username": "tanvir", "password": "pass1234"},
    )
    return response.json()["access_token"]


token = get_token()
headers = {"Authorization": f"Bearer {token}"}


def test_create_transaction():
    response = client.post(
        "/transactions",
        json={"title": "Lunch", "amount": 150, "type": "expense", "category": "Food", "date": "2026-01-01"},
        headers=headers,
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Lunch"


def test_get_transactions():
    response = client.get("/transactions", headers=headers)
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_single_transaction():
    created = client.post(
        "/transactions",
        json={"title": "Bus", "amount": 20, "type": "expense", "category": "Travel", "date": "2026-01-02"},
        headers=headers,
    )
    transaction_id = created.json()["id"]
    response = client.get(f"/transactions/{transaction_id}", headers=headers)
    assert response.status_code == 200
    assert response.json()["id"] == transaction_id


def test_update_transaction():
    created = client.post(
        "/transactions",
        json={"title": "Book", "amount": 300, "type": "expense", "category": "Study", "date": "2026-01-03"},
        headers=headers,
    )
    transaction_id = created.json()["id"]
    response = client.put(
        f"/transactions/{transaction_id}",
        json={"title": "Book Updated", "amount": 350, "type": "expense", "category": "Study", "date": "2026-01-03"},
        headers=headers,
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Book Updated"


def test_delete_transaction():
    created = client.post(
        "/transactions",
        json={"title": "Snack", "amount": 50, "type": "expense", "category": "Food", "date": "2026-01-04"},
        headers=headers,
    )
    transaction_id = created.json()["id"]
    response = client.delete(f"/transactions/{transaction_id}", headers=headers)
    assert response.status_code == 200
