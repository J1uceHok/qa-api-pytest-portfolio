import requests

def test_users_not_found():
    url = "https://jsonplaceholder.typicode.com/users/999"
    response = requests.get(url)
    assert response.status_code == 404