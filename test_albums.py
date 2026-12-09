import requests
import pytest
@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"
def test_get_album(base_url):
    response = requests.get(f"{base_url}/albums/1")
    assert response.status_code == 200
    data = response.json ()
    assert data["id"] == 1
def test_album_not_found(base_url):
    response = requests.get(f"{base_url}/albums/9999")
    assert response.status_code == 404