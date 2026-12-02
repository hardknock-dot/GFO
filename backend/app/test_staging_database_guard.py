import uuid
from unittest.mock import MagicMock
import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlalchemy.engine import make_url

from app.database import verify_local_staging_database, get_db
from app.models.user import User
from app.services.auth_service import get_current_user
from app.services.engineer_credential_export_service import batch_provision_and_export_credentials
from app.main import app

def create_mock_session(url_str: str, dialect_name: str = "postgresql", runtime_result=None, query_error=None):
    """
    Construct a mock Session with specified connection URL, dialect, and query behavior.
    Does not connect to any actual database.
    """
    mock_bind = MagicMock()
    mock_bind.url = make_url(url_str)
    mock_bind.dialect.name = dialect_name

    mock_session = MagicMock()
    mock_session.get_bind.return_value = mock_bind
    mock_session.bind = mock_bind

    if query_error:
        mock_session.execute.side_effect = query_error
    elif runtime_result is not None:
        mock_row = MagicMock()
        mock_row.__getitem__.side_effect = lambda idx: runtime_result[idx]
        mock_row.__len__.return_value = 2
        # Mock .one() to return the row
        mock_session.execute.return_value.one.return_value = runtime_result
    else:
        # Default runtime result for valid local staging
        mock_session.execute.return_value.one.return_value = ("ormp_staging", "127.0.0.1")

    return mock_session

# 1. Supabase pooler host rejection
def test_guard_rejects_supabase_pooler_host():
    supabase_session = create_mock_session(
        "postgresql+psycopg://dummy_user:dummy_pass@aws-0-ap-south-1.pooler.supabase.com:6543/postgres"
    )
    with pytest.raises(HTTPException) as exc_info:
        verify_local_staging_database(supabase_session)
    assert exc_info.value.status_code == 403
    assert "remote or production host detected" in exc_info.value.detail

# 2. Arbitrary remote host rejection
def test_guard_rejects_arbitrary_remote_host():
    remote_session = create_mock_session(
        "postgresql+psycopg://dummy_user:dummy_pass@staging.external-cloud.com:5432/ormp_staging"
    )
    with pytest.raises(HTTPException) as exc_info:
        verify_local_staging_database(remote_session)
    assert exc_info.value.status_code == 403
    assert "remote or production host detected" in exc_info.value.detail

# 3. Wrong database name on localhost
def test_guard_rejects_wrong_database_on_localhost():
    wrong_db_session = create_mock_session(
        "postgresql+psycopg://dummy_user:dummy_pass@localhost:5432/postgres"
    )
    with pytest.raises(HTTPException) as exc_info:
        verify_local_staging_database(wrong_db_session)
    assert exc_info.value.status_code == 403
    assert "target database is not 'ormp_staging'" in exc_info.value.detail

# 4. Production database name on 127.0.0.1
def test_guard_rejects_production_db_name_on_loopback():
    prod_loopback_session = create_mock_session(
        "postgresql+psycopg://dummy_user:dummy_pass@127.0.0.1:5432/ormp_production"
    )
    with pytest.raises(HTTPException) as exc_info:
        verify_local_staging_database(prod_loopback_session)
    assert exc_info.value.status_code == 403
    assert "target database is not 'ormp_staging'" in exc_info.value.detail

# 5. Non-PostgreSQL dialect rejection
def test_guard_rejects_non_postgresql_dialect():
    sqlite_session = create_mock_session(
        "sqlite:///:memory:",
        dialect_name="sqlite"
    )
    with pytest.raises(HTTPException) as exc_info:
        verify_local_staging_database(sqlite_session)
    assert exc_info.value.status_code == 403
    assert "credential export requires local PostgreSQL staging database" in exc_info.value.detail

# 6. Runtime database name mismatch rejection
def test_guard_rejects_when_runtime_database_mismatches():
    session = create_mock_session(
        "postgresql+psycopg://dummy_user:dummy_pass@localhost:5432/ormp_staging",
        runtime_result=("production_db", "127.0.0.1")
    )
    with pytest.raises(HTTPException) as exc_info:
        verify_local_staging_database(session)
    assert exc_info.value.status_code == 403
    assert "connected database identity is not 'ormp_staging'" in exc_info.value.detail

# 7. Runtime server address is remote IP rejection
def test_guard_rejects_when_runtime_server_address_is_remote():
    session = create_mock_session(
        "postgresql+psycopg://dummy_user:dummy_pass@localhost:5432/ormp_staging",
        runtime_result=("ormp_staging", "13.235.10.20")
    )
    with pytest.raises(HTTPException) as exc_info:
        verify_local_staging_database(session)
    assert exc_info.value.status_code == 403
    assert "connected server address is not local" in exc_info.value.detail

# 8. Runtime query failure fail-closed behavior
def test_guard_rejects_when_runtime_query_fails():
    session = create_mock_session(
        "postgresql+psycopg://dummy_user:dummy_pass@localhost:5432/ormp_staging",
        query_error=RuntimeError("Simulated connection dropped")
    )
    with pytest.raises(HTTPException) as exc_info:
        verify_local_staging_database(session)
    assert exc_info.value.status_code == 403
    assert "unable to verify runtime staging database identity" in exc_info.value.detail

# 9. Allowed: valid local staging over localhost
def test_guard_allows_valid_local_staging_localhost():
    session = create_mock_session(
        "postgresql+psycopg://dummy_user:dummy_pass@localhost:5432/ormp_staging",
        runtime_result=("ormp_staging", "127.0.0.1")
    )
    # Should not raise
    verify_local_staging_database(session)

# 10. Allowed: valid local staging over Unix socket (server_addr is None)
def test_guard_allows_valid_local_staging_socket():
    session = create_mock_session(
        "postgresql+psycopg://dummy_user:dummy_pass@127.0.0.1:5432/ormp_staging",
        runtime_result=("ormp_staging", None)
    )
    # Should not raise
    verify_local_staging_database(session)

# 11. Allowed: valid local staging over IPv6 loopback
def test_guard_allows_valid_local_staging_ipv6():
    session = create_mock_session(
        "postgresql+psycopg://dummy_user:dummy_pass@[::1]:5432/ormp_staging",
        runtime_result=("ormp_staging", "::1")
    )
    # Should not raise
    verify_local_staging_database(session)

# 12. Batch provision service enforces staging guard unconditionally
def test_batch_provision_service_rejects_supabase_unconditionally():
    supabase_session = create_mock_session(
        "postgresql+psycopg://dummy_user:dummy_pass@aws-0-ap-south-1.pooler.supabase.com:6543/postgres"
    )
    admin_user = User(
        user_id=uuid.uuid4(),
        full_name="Admin",
        email="admin@test.com",
        role="Main Admin",
        is_active=True
    )
    with pytest.raises(HTTPException) as exc_info:
        batch_provision_and_export_credentials(
            db=supabase_session,
            admin_user=admin_user
        )
    assert exc_info.value.status_code == 403
    assert "remote or production host detected" in exc_info.value.detail

# 13. FastAPI Endpoint rejects Supabase database connection
def test_export_endpoint_rejects_supabase_database_via_client():
    client = TestClient(app)

    fake_admin = User(
        user_id=uuid.uuid4(),
        full_name="Main Administrator",
        email="admin@test.com",
        username="main.admin",
        password_hash="fakehash",
        role="Main Admin",
        is_active=True
    )
    supabase_session = create_mock_session(
        "postgresql+psycopg://dummy_user:dummy_pass@aws-0-ap-south-1.pooler.supabase.com:6543/postgres"
    )

    app.dependency_overrides[get_current_user] = lambda: fake_admin
    app.dependency_overrides[get_db] = lambda: supabase_session

    try:
        response = client.post("/api/admin/engineers/export-credentials", json={})
        assert response.status_code == 403
        assert "Database target blocked" in response.json()["detail"]
    finally:
        app.dependency_overrides.clear()
