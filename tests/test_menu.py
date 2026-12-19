import pytest
from app.main import app
import app.main as main
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert(response.json() == {"message":"hello world!"})
    

def test_add_menu(monkeypatch):
    monkeypatch.setattr(main, "menu", [])
    menu_to_add = {
        "id": "5",
        "name": "Soto Buntut",
        "price": "30000",
        "stock": "5"
    }
    response = client.post("/menu", json=menu_to_add)
    assert(response.json() == {"message": "Menu successfully added!"})

def test_get_menu(monkeypatch):
    monkeypatch.setattr(main, "menu", [])
    menu_to_add = {
        "id": 5,
        "name": "Soto Buntut",
        "price": 30000,
        "stock": 5
    }
    client.post("/menu", json=menu_to_add)
    response = client.get("/menu")
    assert(response.json()[-1] == menu_to_add)