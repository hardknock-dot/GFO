import io
import uuid
from datetime import datetime, timedelta
from unittest.mock import patch, MagicMock
import pytest
import openpyxl
from fastapi import HTTPException
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.models.company import Company
from app.models.engineer import Engineer
from app.models.user import User
from app.models.user_company import UserCompany
from app.models.audit_log import AuditLog
from app.services.security import verify_password, generate_temporary_password
from app.services.user_service import (
    generate_unique_username,
    normalize_name_for_username,
    create_user_account
)
from app.services.engineer_credential_export_service import (
    batch_provision_and_export_credentials,
    EXPORT_COLUMNS
)
from app.services.admin_service import create_user_admin

@pytest.fixture(autouse=True)
def bypass_staging_guard_for_sqlite_unit_tests(monkeypatch):
    """Bypass staging database check only for isolated in-memory SQLite unit tests."""
    monkeypatch.setattr(
        "app.services.engineer_credential_export_service.verify_local_staging_database",
        lambda db: None
    )

@pytest.fixture
def db_session():
    """Create an isolated in-memory SQLite database session for unit tests."""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    TestingSessionLocal = sessionmaker(bind=engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()

@pytest.fixture
def sample_admin(db_session):
    admin = User(
        user_id=uuid.uuid4(),
        full_name="Main Administrator",
        email="main.admin@test.com",
        username="main.admin",
        password_hash="fakehash",
        role="Main Admin",
        is_active=True
    )
    db_session.add(admin)
    db_session.commit()
    return admin

@pytest.fixture
def non_admin_user(db_session):
    manager = User(
        user_id=uuid.uuid4(),
        full_name="Operations Manager",
        email="ops.manager@test.com",
        username="ops.manager",
        password_hash="fakehash",
        role="Manager",
        is_active=True
    )
    db_session.add(manager)
    db_session.commit()
    return manager

@pytest.fixture
def sample_company(db_session):
    comp = Company(
        company_id=uuid.uuid4(),
        company_name="Test Semiconductor Corp",
        short_name="TSC",
        is_active=True
    )
    db_session.add(comp)
    db_session.commit()
    return comp

@pytest.fixture
def sample_engineer(db_session, sample_company):
    eng = Engineer(
        engineer_id=uuid.uuid4(),
        company_id=sample_company.company_id,
        engineer_name="Rahul Sharma",
        orbit_id="ORB_5001",
        email="rahul.sharma@domain.com"
    )
    db_session.add(eng)
    db_session.commit()
    return eng

# 1. Test Temporary Password Generation
def test_temporary_password_generation():
    pwd = generate_temporary_password(16)
    assert len(pwd) == 16
    assert any(c.isupper() for c in pwd)
    assert any(c.islower() for c in pwd)
    assert any(c.isdigit() for c in pwd)
    assert any(c in "!@#$%^&*()-_=+" for c in pwd)

    passwords = {generate_temporary_password(16) for _ in range(50)}
    assert len(passwords) == 50

# 2. Test Username Normalization & Generation
def test_normalize_name_for_username():
    assert normalize_name_for_username("Rahul Sharma") == "rahul.sharma"
    assert normalize_name_for_username("John O'Connor") == "john.oconnor"
    assert normalize_name_for_username("  Alice   M.   Smith  ") == "alice.m.smith"
    assert normalize_name_for_username("") == "user"

def test_unique_username_collision_handling(db_session):
    u1 = generate_unique_username(db_session, "Rahul Sharma")
    assert u1 == "rahul.sharma"

    user1 = User(
        user_id=uuid.uuid4(),
        full_name="Rahul Sharma",
        email="rahul1@test.com",
        username=u1,
        password_hash="hash",
        role="Engineer"
    )
    db_session.add(user1)
    db_session.commit()

    u2 = generate_unique_username(db_session, "Rahul Sharma")
    assert u2 == "rahul.sharma1"

    user2 = User(
        user_id=uuid.uuid4(),
        full_name="Rahul Sharma",
        email="rahul2@test.com",
        username=u2,
        password_hash="hash",
        role="Engineer"
    )
    db_session.add(user2)
    db_session.commit()

    u3 = generate_unique_username(db_session, "Rahul Sharma")
    assert u3 == "rahul.sharma2"

# 3. Test Engineer Account Creation with Generated Temporary Password
def test_create_engineer_account_with_temp_password(db_session, sample_admin, sample_company, sample_engineer):
    new_user, temp_pwd = create_user_account(
        db=db_session,
        admin_user=sample_admin,
        email="rahul.new@company.com",
        full_name="Rahul Sharma",
        role="Engineer",
        company_id=sample_company.company_id,
        engineer_id=sample_engineer.engineer_id,
        password=None # Omitting password triggers secure temp password generation
    )

    assert new_user.user_id is not None
    assert new_user.email == "rahul.new@company.com"
    assert new_user.username == "rahul.sharma"
    assert new_user.engineer_id == sample_engineer.engineer_id
    assert new_user.company_id == sample_company.company_id
    assert new_user.must_change_password is True
    assert new_user.temp_password_expires_at is not None

    # Password hash must be bcrypt and never plaintext or old default
    assert new_user.password_hash != "OrbitAdmin123!"
    assert new_user.password_hash.startswith("$2b$")
    assert temp_pwd is not None
    assert len(temp_pwd) == 16
    assert verify_password(temp_pwd, new_user.password_hash) is True

    # user_companies junction table must be populated
    uc = db_session.query(UserCompany).filter_by(user_id=new_user.user_id).all()
    assert len(uc) == 1
    assert uc[0].company_id == sample_company.company_id

# 4. Test Rejection of Duplicate Email
def test_duplicate_email_rejected(db_session, sample_admin, sample_company):
    create_user_account(
        db=db_session,
        admin_user=sample_admin,
        email="existing@domain.com",
        full_name="First User",
        role="Manager",
        company_id=sample_company.company_id,
        password="ValidPassword123!"
    )

    with pytest.raises(HTTPException) as exc_info:
        create_user_account(
            db=db_session,
            admin_user=sample_admin,
            email="EXISTING@domain.com",
            full_name="Second User",
            role="Manager",
            company_id=sample_company.company_id,
            password="AnotherPassword123!"
        )
    assert exc_info.value.status_code == 409

# 5. Test Invalid Engineer Association Rejection
def test_invalid_engineer_rejected(db_session, sample_admin, sample_company):
    invalid_eid = uuid.uuid4()
    with pytest.raises(HTTPException) as exc_info:
        create_user_account(
            db=db_session,
            admin_user=sample_admin,
            email="eng.invalid@domain.com",
            full_name="Engineer User",
            role="Engineer",
            company_id=sample_company.company_id,
            engineer_id=invalid_eid,
            password="Password123!"
        )
    assert exc_info.value.status_code == 404

# 6. Test Authorization: Restricted to Main Admin
def test_export_authorization_forbidden_for_non_main_admin(db_session, non_admin_user):
    with pytest.raises(HTTPException) as exc_info:
        batch_provision_and_export_credentials(
            db=db_session,
            admin_user=non_admin_user
        )
    assert exc_info.value.status_code == 403
    assert "Main Admin access required" in exc_info.value.detail

# 7. Test Account Duplication & Idempotency
def test_export_account_duplication_safety(db_session, sample_admin, sample_company):
    eng1 = Engineer(
        engineer_id=uuid.uuid4(),
        company_id=sample_company.company_id,
        engineer_name="Engineer One",
        orbit_id="ORB_6001",
        email="eng1@test.com"
    )
    eng2 = Engineer(
        engineer_id=uuid.uuid4(),
        company_id=sample_company.company_id,
        engineer_name="Engineer Two",
        orbit_id="ORB_6002",
        email="eng2@test.com"
    )
    db_session.add_all([eng1, eng2])
    db_session.commit()

    # Pre-create account for eng1
    create_user_account(
        db=db_session,
        admin_user=sample_admin,
        email="eng1@test.com",
        full_name="Engineer One",
        role="Engineer",
        company_id=sample_company.company_id,
        engineer_id=eng1.engineer_id
    )

    # First batch export run
    excel_bytes, summary = batch_provision_and_export_credentials(
        db=db_session,
        admin_user=sample_admin,
        company_id=sample_company.company_id
    )

    assert summary["created_count"] == 1
    assert summary["skipped_count"] == 1
    assert summary["skipped"][0]["name"] == "Engineer One"
    assert summary["skipped"][0]["reason"] == "Account already exists"
    assert summary["created"][0]["name"] == "Engineer Two"

    # Second batch export run (retry / re-run): both must now be skipped!
    excel_bytes2, summary2 = batch_provision_and_export_credentials(
        db=db_session,
        admin_user=sample_admin,
        company_id=sample_company.company_id
    )
    assert summary2["created_count"] == 0
    assert summary2["skipped_count"] == 2

# 8. Test Workbook Contents, Formatting, and Fields
def test_export_workbook_contents(db_session, sample_admin, sample_company, sample_engineer):
    excel_bytes, summary = batch_provision_and_export_credentials(
        db=db_session,
        admin_user=sample_admin,
        company_id=sample_company.company_id
    )

    assert summary["created_count"] == 1
    assert len(excel_bytes) > 0

    # Parse Excel workbook from in-memory bytes
    wb = openpyxl.load_workbook(io.BytesIO(excel_bytes))
    assert "Engineer Credentials" in wb.sheetnames
    ws = wb["Engineer Credentials"]

    # Verify header row matches required fields
    header_values = [cell.value for cell in ws[1]]
    assert header_values == [
        "Full Name",
        "Email",
        "Orbit ID",
        "Username",
        "Temporary Password",
        "Password Expiry",
        "Company"
    ]

    # Verify data row
    data_row = [cell.value for cell in ws[2]]
    assert data_row[0] == "Rahul Sharma"
    assert data_row[1] == "rahul.sharma@domain.com"
    assert data_row[2] == "ORB_5001"
    assert data_row[3] == "rahul.sharma"
    # Temporary password must be 16 chars, random, complex
    temp_pwd = data_row[4]
    assert len(temp_pwd) == 16
    assert any(c.isupper() for c in temp_pwd)
    assert any(c.islower() for c in temp_pwd)
    assert any(c.isdigit() for c in temp_pwd)
    assert "UTC" in data_row[5]
    assert data_row[6] == "Test Semiconductor Corp"

# 9. Test Password Hashing in Database
def test_export_password_hashing(db_session, sample_admin, sample_company, sample_engineer):
    excel_bytes, summary = batch_provision_and_export_credentials(
        db=db_session,
        admin_user=sample_admin,
        company_id=sample_company.company_id
    )

    wb = openpyxl.load_workbook(io.BytesIO(excel_bytes))
    ws = wb.active
    temp_pwd_from_excel = ws[2][4].value

    user = db_session.query(User).filter_by(engineer_id=sample_engineer.engineer_id).first()
    assert user is not None
    # Password hash in DB must start with bcrypt identifier $2b$
    assert user.password_hash.startswith("$2b$")
    # Must NOT equal plaintext temporary password
    assert user.password_hash != temp_pwd_from_excel
    # Must match Bcrypt verification
    assert verify_password(temp_pwd_from_excel, user.password_hash) is True
    # Mandatory first-login flag & expiry
    assert user.must_change_password is True
    assert user.temp_password_expires_at is not None

# 10. Test Export Failure Atomicity and Rollback
def test_export_failure_rolls_back_atomically(db_session, sample_admin, sample_company, sample_engineer):
    # Simulate an error during workbook generation/saving
    with patch("openpyxl.Workbook.save", side_effect=IOError("Simulated disk/serialization error")):
        with pytest.raises(HTTPException) as exc_info:
            batch_provision_and_export_credentials(
                db=db_session,
                admin_user=sample_admin,
                company_id=sample_company.company_id
            )
        assert exc_info.value.status_code == 500

    # Verify that transaction rolled back and no orphaned user was created
    user_in_db = db_session.query(User).filter_by(engineer_id=sample_engineer.engineer_id).first()
    assert user_in_db is None

    # Retry should now succeed cleanly without duplicate errors
    excel_bytes, summary = batch_provision_and_export_credentials(
        db=db_session,
        admin_user=sample_admin,
        company_id=sample_company.company_id
    )
    assert summary["created_count"] == 1
    user_after_retry = db_session.query(User).filter_by(engineer_id=sample_engineer.engineer_id).first()
    assert user_after_retry is not None

# 11. Test Secret Leakage Prevention
def test_secret_leakage_prevention(db_session, sample_admin, sample_company, sample_engineer):
    excel_bytes, summary = batch_provision_and_export_credentials(
        db=db_session,
        admin_user=sample_admin,
        company_id=sample_company.company_id
    )

    wb = openpyxl.load_workbook(io.BytesIO(excel_bytes))
    temp_pwd = wb.active[2][4].value

    # 1. Summary dict must NEVER contain temporary password or password hash
    summary_str = str(summary)
    assert temp_pwd not in summary_str
    assert "password" not in summary["created"][0]

    # 2. Audit logs must NEVER contain temporary password or password hash
    audit_logs = db_session.query(AuditLog).all()
    assert len(audit_logs) >= 1
    for log in audit_logs:
        log_content = f"{log.description} {log.new_values} {log.old_values}"
        assert temp_pwd not in log_content
        assert "$2b$" not in log_content

    # 3. Standard admin user creation endpoint must NEVER return plaintext password
    standard_result = create_user_admin(
        db=db_session,
        admin_user=sample_admin,
        payload={
            "full_name": "Standard Admin User",
            "email": "standard.admin@test.com",
            "role": "Manager",
            "company_id": str(sample_company.company_id)
        }
    )
    assert "password" not in standard_result
    assert "temp_password" not in standard_result
    assert "temporary_password" not in standard_result
    assert temp_pwd not in str(standard_result)
