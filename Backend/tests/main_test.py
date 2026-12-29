# test_main.py

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_upload_rejects_non_image():
    response = client.post(
        "/api/meals/analyze",
        files={"image": ("notes.txt", b"hello", "text/plain")},
    )
    print(response.json())
    assert response.status_code == 400