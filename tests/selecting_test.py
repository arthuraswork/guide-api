import requests

response = requests.get('http://localhost:8000/list')
assert response.status_code == 200, 'get list failed'

response = requests.get('http://localhost:8000/filter')
assert response.status_code == 200, 'get filter failed'

response = requests.get('http://localhost:8000/semantic?prompt=random place')
assert response.status_code == 200, 'get semantic failed'