import requests
import pytest
@pytest.fixture
def base_url ():
    return "https://jsonplaceholder.typicode.com"
def test_get_user(base_url):
    response = requests.get(f"{base_url}/users/1")
    assert response.status_code == 200
    data = response.json ()
    assert data["id"] == 1
def test_create_user(base_url):
    payload = {
        "name":"Stas", "username":"stas_qa"
    }
    response = requests.post(f"{base_url}/users", json = payload)
    assert response.status_code == 201
    data = response.json ()
    assert data["name"] == "Stas"