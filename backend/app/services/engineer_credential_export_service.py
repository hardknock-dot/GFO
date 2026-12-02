import io
import logging
from typing import Optional, List, Dict, Any, Tuple
from uuid import UUID
from datetime import datetime

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select, func, or_

from app.database import verify_local_staging_database
from app.models.user import User
from app.models.engineer import Engineer
from app.models.company import Company
from app.services.auth_service import is_main_admin
from app.services.user_service import create_user_account
from app.services.audit_service import log_audit

logger = logging.getLogger(__name__)

# Required export columns as specified by requirements
EXPORT_COLUMNS = [
    "Full Name",
    "Email",
    "Orbit ID",
    "Username",
    "Temporary Password",
    "Password Expiry",
    "Company"
]

def batch_provision_and_export_credentials(
    db: Session,
    admin_user: User,
    engineer_ids: Optional[List[UUID]] = None,
    company_id: Optional[UUID] = None
) -> Tuple[bytes, Dict[str, Any]]:
    """
    One-time batch provisioner and Excel credential export utility for Main Admin.

    Safeguards:
    1. Restricts execution strictly to authorized Main Admin (raises 403 otherwise).
    2. Fail-closed staging database isolation: ensures operation runs only against
       local staging database ('ormp_staging' on localhost/127.0.0.1).
    3. Idempotent: detects and skips engineers who already have an account (linked by
       engineer_id or matching email) and reports them in the batch summary.
    4. Handles database and Excel serialization failures atomically:
       Uses uncommitted transaction state during account generation. If any account creation
       or workbook serialization fails, all changes are rolled back immediately so no newly
       created accounts are left orphaned with lost passwords.
    5. Plaintext temporary passwords are captured ONLY in-memory at creation time,
       written directly into the Excel workbook binary, and NEVER logged or persisted in DB.
    6. Returned summary dictionary and audit logs are strictly sanitized of all passwords.
    """
    # 1. Authorization check
    if not is_main_admin(admin_user):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden: Main Admin access required for credential export."
        )

    # 2. Local staging database safety check (unconditional fail-closed)
    verify_local_staging_database(db)

    # 3. Query target engineers
    stmt = select(Engineer)
    if engineer_ids:
        stmt = stmt.where(Engineer.engineer_id.in_(engineer_ids))
    if company_id:
        stmt = stmt.where(Engineer.company_id == company_id)
    stmt = stmt.order_by(Engineer.engineer_name.asc())

    engineers = db.scalars(stmt).all()

    created_summary: List[Dict[str, Any]] = []
    skipped_summary: List[Dict[str, Any]] = []
    export_rows: List[Dict[str, Any]] = []

    try:
        for eng in engineers:
            clean_email = (eng.email or "").strip().lower()
            if not clean_email:
                skipped_summary.append({
                    "engineer_id": str(eng.engineer_id),
                    "name": eng.engineer_name,
                    "email": None,
                    "orbit_id": eng.orbit_id,
                    "reason": "Missing email address"
                })
                continue

            # Check if engineer already has an account by engineer_id or email
            existing_user = db.scalar(
                select(User).where(
                    or_(
                        User.engineer_id == eng.engineer_id,
                        func.lower(User.email) == clean_email
                    )
                )
            )
            if existing_user:
                skipped_summary.append({
                    "engineer_id": str(eng.engineer_id),
                    "name": eng.engineer_name,
                    "email": eng.email,
                    "orbit_id": eng.orbit_id,
                    "reason": "Account already exists"
                })
                continue

            # Provision engineer account atomically in-memory (commit=False)
            new_user, temp_pwd = create_user_account(
                db=db,
                admin_user=admin_user,
                email=eng.email.strip(),
                full_name=eng.engineer_name.strip(),
                role="Engineer",
                company_id=eng.company_id,
                engineer_id=eng.engineer_id,
                goes_by=eng.goes_by,
                avatar_url=eng.avatar_url,
                password=None,  # Generates 16-char temporary password with must_change_password=True
                commit=False    # Defer commit until Excel workbook generation succeeds
            )

            comp = db.get(Company, eng.company_id)
            comp_name = comp.company_name if comp else "Unknown"
            expiry_str = (
                new_user.temp_password_expires_at.strftime("%Y-%m-%d %H:%M:%S UTC")
                if new_user.temp_password_expires_at
                else ""
            )

            export_rows.append({
                "full_name": new_user.full_name,
                "email": new_user.email,
                "orbit_id": eng.orbit_id,
                "username": new_user.username,
                "temporary_password": temp_pwd,
                "password_expiry": expiry_str,
                "company": comp_name
            })

            created_summary.append({
                "user_id": str(new_user.user_id),
                "engineer_id": str(eng.engineer_id),
                "name": new_user.full_name,
                "email": new_user.email,
                "orbit_id": eng.orbit_id,
                "username": new_user.username,
                "expiry": (
                    new_user.temp_password_expires_at.isoformat()
                    if new_user.temp_password_expires_at
                    else None
                )
            })

        # 3. Generate Excel workbook in-memory
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Engineer Credentials"

        ws.append(EXPORT_COLUMNS)

        header_fill = PatternFill(start_color="1E293B", end_color="1E293B", fill_type="solid")
        header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
        for col_idx in range(1, len(EXPORT_COLUMNS) + 1):
            cell = ws.cell(row=1, column=col_idx)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center", vertical="center")

        mono_font = Font(name="Consolas", size=11)
        for r_idx, row_data in enumerate(export_rows, start=2):
            ws.append([
                row_data["full_name"],
                row_data["email"],
                row_data["orbit_id"],
                row_data["username"],
                row_data["temporary_password"],
                row_data["password_expiry"],
                row_data["company"]
            ])
            pwd_cell = ws.cell(row=r_idx, column=5)
            pwd_cell.font = mono_font

        for col in ws.columns:
            max_len = max(len(str(cell.value or "")) for cell in col)
            col_letter = get_column_letter(col[0].column)
            ws.column_dimensions[col_letter].width = max(max_len + 4, 14)

        buffer = io.BytesIO()
        wb.save(buffer)
        excel_bytes = buffer.getvalue()
        buffer.close()

        # 4. Commit transaction now that Excel workbook is safely generated in memory
        db.commit()

    except Exception as exc:
        db.rollback()
        logger.error(f"Error during engineer credential batch export: {exc}")
        if isinstance(exc, HTTPException):
            raise exc
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Credential batch export failed: {str(exc)}. All changes rolled back."
        )

    # 5. Emit batch audit log (completely sanitized of secrets)
    log_audit(
        db=db,
        user_id=admin_user.user_id,
        company_id=admin_user.company_id,
        action="ENGINEER_CREDENTIALS_EXPORTED",
        entity_type="EngineerExport",
        description=(
            f"Exported credentials for {len(created_summary)} new engineer account(s). "
            f"{len(skipped_summary)} skipped."
        ),
        new_values={
            "created_count": len(created_summary),
            "skipped_count": len(skipped_summary),
            "created_usernames": [c["username"] for c in created_summary],
            "skipped": skipped_summary
        },
        commit=True
    )

    summary = {
        "total_engineers_evaluated": len(engineers),
        "created_count": len(created_summary),
        "skipped_count": len(skipped_summary),
        "created": created_summary,
        "skipped": skipped_summary
    }

    return excel_bytes, summary
