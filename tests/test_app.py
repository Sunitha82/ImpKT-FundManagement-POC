from app.main import app


def test_hello():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json() == {"message": "Hello World"}


def test_goodbye():
    client = app.test_client()
    response = client.get("/goodbye")
    assert response.status_code == 200
    assert response.get_json() == {"message": "Goodbye"}


def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}