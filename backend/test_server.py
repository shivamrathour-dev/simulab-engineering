"""Quick server test for Phase 0 verification."""

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "SimuLab Backend API"
    assert "version" in data
    print("✓ Root endpoint works")

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data
    print("✓ Health endpoint works")

if __name__ == "__main__":
    test_root()
    test_health()
    print("\n✅ Backend server verification complete!")
