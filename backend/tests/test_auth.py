import pytest
from fastapi.testclient import TestClient
from main import app, DB_FILE
import os, sqlite3

client = TestClient(app)

def setup_module(module):
    # ensure test DB fresh
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
    # import main to recreate tables
    import importlib
    importlib.reload(__import__('main'))
def test_register_and_login():
    r = client.post('/api/auth/register', json={'username':'alice','password':'secret','is_admin':True})
    assert r.status_code == 200
    r2 = client.post('/api/auth/login', data={'username':'alice','password':'secret'})
    assert r2.status_code == 200
    json = r2.json()
    assert 'access_token' in json
