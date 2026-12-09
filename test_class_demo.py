import pytest
import requests
class TestPostAPI:
    def test_check_post_status(self):
        url="https://jsonplaceholder.typicode.com/posts/1"
        response = requests.get(url)
        if response.status_code == 200:
            assert response.json()["id"] == 1
        elif response.status_code == 404:
            pytest.fail("Пост не найден")
        else:
            pytest.fail(f"Ошибка сервера:{response.status_code}")