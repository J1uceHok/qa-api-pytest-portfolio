import pytest
import requests
@pytest.fixture
def base_url ():
    return "https://jsonplaceholder.typicode.com"
@pytest.mark.parametrize("comment_id", [1,5,10])
def test_get_comment_by_if(base_url, comment_id):
    response = requests.get(f"{base_url}/comments/{comment_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == comment_id