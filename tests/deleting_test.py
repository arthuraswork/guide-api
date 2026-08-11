import requests
import os
from dotenv import load_dotenv
load_dotenv()

token = os.getenv('TOKENS').split(',')[0]

response = requests.get('http://localhost:8000/list')
objs = [o['title'] for o in response.json()]

for o in objs:
    code = requests.delete('http://localhost:8000/delete/', headers={"X-CSRF-Token": token}, params={'field':'title','value':o}).status_code
    assert code == 200, 'delete unsuccess'