import requests

host = "jsonplaceholder" + ".typicode.com"

def test_get_user():
    url = f"https://{host}/users/1"
    response = requests.get(url)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Leanne Graham"

def test_create_post():
    url = f"https://{host}/posts"
    payload = {
        "title": "QA Test",
        "body": "Autotest via pytest",
        "userId": 1
    }
    response = requests.post(url, json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "QA Test"
