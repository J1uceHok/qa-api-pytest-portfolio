import pytest
import requests
@pytest.fixture 
def base_url():
    return "https://jsonplaceholder.typicode.com"
def test_get_first_post(base_url):
     response = requests.get(f"{base_url}/posts/1")
     assert response.status_code == 200
     data = response.json()
     assert data["userId"] == 1