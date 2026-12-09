import requests
import pytest
@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"
def test_create_new_post(base_url):
    payload = {
        "title":"Automation","body":"Pytest test", "userId":10
    }
    response = requests.post(f"{base_url}/posts", json = payload)
    assert response.status_code == 201
    data = response.json ()
    assert data["title"] == "Automation"
    assert data["userId"] == 10

def test_delete_post(base_url):
    response = requests.delete(f"{base_url}/posts/1")
    assert response.status_code == 200