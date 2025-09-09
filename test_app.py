import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_hello_route(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Lab CI/CD' in response.data
    
def test_new_route(client):
    response = client.get('/new')
    assert response.status_code == 200
    assert b'NEW feature' in response.data
    
def test_health_route(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json['status'] == 'OK'