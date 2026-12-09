import pytest
import requests
@pytest.fixture
def base_url ():
    return "https://jsonplaceholder.typicode.com"
@pytest.mark.parametrize("post_id", [1,2,3])
def test_get_post_by_id(base_url, post_id):
    response = requests.get(f"{base_url}/posts/{post_id}")
    assert response.status_code == 200
    data = response.json ()
    data["id"] == post_id