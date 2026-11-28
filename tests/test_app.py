import pytest
from fastapi.testclient import TestClient
import app
@pytest.fixture
def client(tmp_path,monkeypatch):
    monkeypatch.setenv('DB_PATH',str(tmp_path/'test.db'));monkeypatch.delenv('OPENAI_API_KEY',raising=False);monkeypatch.setenv('FLOWOPS_KEY','test')
    return TestClient(app.app,headers={'X-API-Key':'test'})
def send(c,id='1',message='urgent quote'): return c.post('/inquiries',json={'event_id':id,'message':message})
def test_sales(client): assert send(client).json()['route']=='sales'
def test_support(client): assert send(client,message='refund').json()['route']=='support'
def test_uncertain(client): assert send(client,message='hello').json()['route']=='review'
def test_duplicate(client):
    assert send(client).json()==send(client).json();assert client.get('/metrics').json()['total']==1
    assert send(client,message='different').status_code==409
def test_auth(client): assert client.get('/metrics',headers={'X-API-Key':'wrong'}).status_code==401
def test_invalid(client): assert send(client,message='').status_code==422
def test_failure(client,monkeypatch):
    def fail(_): raise TimeoutError()
    monkeypatch.setattr(app,'classify',fail);assert send(client).json()['route']=='review'
