import requests
import os
from dotenv import load_dotenv
import json
load_dotenv()
import pytest

@pytest.mark.order(3)
def deleting_test():
    token = os.getenv('TOKENS').split(',')[0]
    with open('./tests/example.jsonl') as f:
        for line in f:
            o = json.loads(line)
            code = requests.delete('http://localhost:8000/delete/', headers={"X-CSRF-Token": token}, params={'field':'title','value':o.get('title')}).status_code
            assert code == 200, 'delete unsuccess'