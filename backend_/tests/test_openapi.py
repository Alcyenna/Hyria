from fastapi.testclient import TestClient
from main import app  # adapte si ton entrypoint s'appelle autrement

def test_openapi_ok():
    c = TestClient(app)
    r = c.get("/openapi.json")
    assert r.status_code == 200
