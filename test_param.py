import pytest
import requests
@pytest.mark.parametrize("post_id", [1,2,3])
def test_get_multiple_posts(post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url)
    assert response.status_code == 200