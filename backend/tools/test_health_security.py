"""HTTP-level regression tests for health endpoint information disclosure."""

import os
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))

# Use non-production values so importing the application cannot target a real database.
os.environ["DATABASE_URL"] = "postgresql+psycopg://localhost/test"
os.environ["JWT_SECRET_KEY"] = "test-only-key"

from fastapi.testclient import TestClient

from app.main import app


def _raise_internal_error():
    raise RuntimeError("sensitive database connection detail")


app.add_api_route("/api/_test_internal_error", _raise_internal_error, methods=["GET"])
client = TestClient(app, raise_server_exceptions=False)


def test_health_remains_public():
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "ORMP API"}


def test_diagnostic_is_not_publicly_exposed():
    response = client.get("/api/health/diagnostic")

    assert response.status_code == 404


def test_internal_exception_message_is_not_returned():
    response = client.get("/api/_test_internal_error")

    assert response.status_code == 500
    assert response.json() == {"detail": "An internal server error occurred"}
    assert "sensitive database connection detail" not in response.text
