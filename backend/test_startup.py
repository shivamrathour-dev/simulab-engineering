"""
Test backend startup and health endpoint.
Validates that the app can be imported, instantiated, and responds correctly.
"""

import sys
from pathlib import Path

# Add backend directory to path (simulating --app-dir behavior)
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

try:
    # Test import
    from app.main import app
    from app.config import settings
    from fastapi.testclient import TestClient
    
    print("✓ App imports successful")
    print(f"✓ App name: {settings.app_name}")
    print(f"✓ Version: {settings.version}")
    print(f"✓ FastAPI app title: {app.title}")
    
    # Test that routes are registered
    routes = []
    for route in app.routes:
        if hasattr(route, 'path'):
            routes.append(route.path)
    print(f"✓ Registered routes: {len(routes)}")
    
    if "/health" in routes:
        print("✓ Health endpoint registered")
    if "/" in routes:
        print("✓ Root endpoint registered")
    
    # Test actual HTTP requests
    client = TestClient(app)
    
    # Test health endpoint
    response = client.get("/health")
    assert response.status_code == 200, f"Health endpoint returned {response.status_code}"
    data = response.json()
    assert data["status"] == "healthy", f"Health status is {data.get('status')}"
    assert data["version"] == "0.1.0", f"Version is {data.get('version')}"
    print(f"✓ GET /health → 200 {data}")
    
    # Test root endpoint
    response = client.get("/")
    assert response.status_code == 200, f"Root endpoint returned {response.status_code}"
    data = response.json()
    assert "message" in data, "Root response missing message"
    print(f"✓ GET / → 200 {data}")
    
    print("\n✅ Backend startup and health check validation PASSED")
    print("\nVerified startup command:")
    print("  python -m uvicorn app.main:app --app-dir backend --reload")
    sys.exit(0)
    
except ImportError as e:
    print(f"✗ Import failed: {e}")
    sys.exit(1)
except AssertionError as e:
    print(f"✗ Assertion failed: {e}")
    sys.exit(1)
except Exception as e:
    print(f"✗ Validation failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
