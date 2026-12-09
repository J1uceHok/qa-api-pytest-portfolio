import pytest
import requests
@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"
def test_get_todos_1(base_url):
    response = requests.get(f"{base_url}/todos/1")
    assert response.status_code == 200
    data = response.json ()
    assert data["completed"] == False

def test_get_todos_9999(base_url):
    response1 = requests.get(f"{base_url}/todos/9999")
    assert response1.status_code == 404