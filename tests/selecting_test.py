import requests
import pytest

@pytest.mark.order(2)
def selecting_test():
    response = requests.get('http://localhost:8000/list')
    assert response.status_code == 200, 'get list failed'
    assert response.json(), 'list is empty'

    response = requests.get('http://localhost:8000/list')
    assert response.status_code == 200, 'get stat failed'
    assert response.json(), 'stat is empty'

    response = requests.get('http://localhost:8000/filter')
    assert response.status_code == 200, 'get filter failed'
    assert response.json(), 'filter is empty'

    response = requests.get('http://localhost:8000/semantic?prompt=random place')
    assert response.status_code == 200, 'get semantic failed'
    assert response.json(), 'semantic is empty'
