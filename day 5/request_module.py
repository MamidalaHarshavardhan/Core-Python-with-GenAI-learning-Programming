URL = 'https://api.github.com/users/hadley/orgs'
import requests

response = requests.get(URL)
if response.status_code == 200:
    data = response.json()
    print(data)
else:
    print(f"Failed to retrieve data: {response.status_code}")

print(response.status_code)
print(response.headers['Content-Type'])