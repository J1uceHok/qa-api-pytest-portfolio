import requests
def test_get_existing_comment():
    response = requests.get(f"https://jsonplaceholder.typicode.com/comments/1")
    assert response.status_code == 200
    data = response.json ()
    assert data["id"] == 1
def test_get_not_existent_comment ():
    response = requests.get(f"https://jsonplaceholder.typicode.com/comments/888888")
    assert response.status_code == 404