from fastapi.testclient import TestClient
from api import app

client = TestClient(app)

#Test Home API 
def test_home():
    response = client.get("/")
    #status code check
    assert response.status_code == 200
    #Response data check
    assert response.json() == { 
        "message": " Hollo World"
    }

#Test ADD API
def test_add():
    response = client.get("/add?a=5&b=4")

    #status code check
    assert response.status_code == 200

    #Response data check
    assert response.json() == { 
        "results": 9
    }
