import pytest
import requests
@pytest.fixture
def base_url ():
    return "https://jsonplaceholder.typicode.com"
@pytest.mark.parametrize("user_id", [1,2,3])
def test_valid_user(base_url, user_id):
    response = requests.get(f"{base_url}/users/{user_id}")
    assert response.status_code == 200
    data = response.json ()
    assert data["id"] == user_id
def test_get_unknow_user(base_url):
    response = requests.get(f"{base_url}/users/7777777")
    assert response.status_code == 404