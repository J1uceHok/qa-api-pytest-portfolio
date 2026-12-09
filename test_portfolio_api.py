import pytest
import requests
@pytest.fixture
def base_url ():
    return "https://jsonplaceholder.typicode.com"
class TestTodosAPI:
    @pytest.mark.parametrize("todo_id", [1,2,3])
    def test_get_todo_by_id(self,base_url, todo_id):
        response = requests.get(f"{base_url}/todos/{todo_id}")
        assert response.status_code == 200
        data = response.json ()
        assert data["id"] == todo_id