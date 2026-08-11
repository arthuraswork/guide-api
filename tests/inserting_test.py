import requests
import json
import dotenv
import os
dotenv.load_dotenv()

token = os.getenv('TOKENS').split(',')[0]

with open('./tests/example.jsonl') as f:
    for line in f:
        params = json.loads(line)
        response = requests.post(f'http://{os.getenv('HOST')}:{os.getenv('PORT')}/add/', headers={'X-CSRF-Token':token}, json=params)
        assert response.status_code == 200, "post failed"