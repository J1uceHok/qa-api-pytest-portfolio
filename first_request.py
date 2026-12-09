import requests

host = "jsonplaceholder.typicode.com"
path = "/users/1"
url = f"https://{host}{path}"

response = requests.get(url)

print("Статус-код:", response.status_code)
data = response.json()
print("Имя пользователя:", data["name"])
