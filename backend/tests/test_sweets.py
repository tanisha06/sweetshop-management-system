from fastapi.testclient import TestClient
from main import app
client = TestClient(app)

def get_token():
    client.post('/api/auth/register', json={'username':'bob','password':'pw','is_admin':False})
    r = client.post('/api/auth/login', data={'username':'bob','password':'pw'})
    return r.json()['access_token']

def test_add_list_search_purchase():
    token = get_token()
    headers = {'Authorization': f'Bearer {token}'}
    r = client.post('/api/sweets', json={'name':'Ladoo','category':'Traditional','price':10.5,'quantity':5}, headers=headers)
    assert r.status_code == 200
    r = client.get('/api/sweets', headers=headers)
    assert r.status_code == 200
    arr = r.json()
    assert any(s['name']=='Ladoo' for s in arr)
    # purchase
    sid = arr[0]['id']
    r = client.post(f'/api/sweets/{sid}/purchase', headers=headers)
    assert r.status_code == 200
