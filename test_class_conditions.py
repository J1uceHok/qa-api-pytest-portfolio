import requests
import pytest
class TestCommentsAPI:
    def test_verify_comment(self):
        url = "https://jsonplaceholder.typicode.com/comments/1"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json ()
            assert data["id"] == 1
        elif response.status_code == 404:
            pytest.fall("Коментарий не найден")
        else:
            pytest.fall(f"Неожиданный статус код ответа:{response.status_code}")