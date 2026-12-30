import logging
import os
import re
import smtplib
from datetime import date, timedelta
from email.message import EmailMessage
from typing import List, Optional, Tuple
from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy import and_, or_, select
from sqlalchemy.orm import Session

from app.models.company import Company
from app.models.engineer import Engineer
from app.models.schedule import Schedule
from app.schemas.dashboard import (
    UpcomingDeploymentTravelItem,
    UpcomingTravelResponse,
)

logger = logging.getLogger(__name__)

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
WINDOW_DAYS = 60


def is_smtp_configured() -> bool:
    return bool(
        os.getenv("SMTP_HOST", "").strip()
        and os.getenv("SMTP_USERNAME", "").strip()
        and os.getenv("SMTP_PASSWORD", "").strip()
    )


def _is_pto_schedule(s: Schedule) -> bool:
    stype = (s.support_type or "").strip().lower()
    remarks = (s.remarks or "").strip().lower()
    return any(k in stype for k in ("pto", "loa", "leave", "time off")) or "pto" in remarks or "loa" in remarks


def get_upcoming_deployments(
    db: Session,
    company_ids: Optional[List[UUID]] = None,
    site_ids: Optional[List[UUID]] = None,
    include_unassigned_vishay: bool = False,
    window_days: int = WINDOW_DAYS,
) -> List[UpcomingDeploymentTravelItem]:
    """
    Fetch all non-PTO, non-cancelled schedules starting within [today, today + window_days].
    """
    today = date.today()
    cutoff = today + timedelta(days=window_days)

    stmt = (
        select(Schedule, Engineer)
        .join(Engineer, Schedule.engineer_id == Engineer.engineer_id)
        .where(
            Schedule.start_date.isnot(None),
            Schedule.start_date >= today,
            Schedule.start_date <= cutoff,
        )
    )

    if company_ids is not None:
        if len(company_ids) == 0:
            return []
        stmt = stmt.where(Engineer.company_id.in_(company_ids))
        from app.services.auth_service import get_vishay_company_ids

        vishay_cids = get_vishay_company_ids(db, list(company_ids))
        if vishay_cids and site_ids is not None:
            if len(site_ids) == 0 and not include_unassigned_vishay:
                stmt = stmt.where(~Engineer.company_id.in_(vishay_cids))
            else:
                if include_unassigned_vishay:
                    vishay_cond = and_(
                        Engineer.company_id.in_(vishay_cids),
                        or_(Schedule.site_id.in_(site_ids), Schedule.site_id.is_(None)),
                    )
                else:
                    vishay_cond = and_(
                        Engineer.company_id.in_(vishay_cids),
                        Schedule.site_id.in_(site_ids),
                    )
                stmt = stmt.where(or_(~Engineer.company_id.in_(vishay_cids), vishay_cond))

    rows = db.execute(stmt.order_by(Schedule.start_date.asc())).all()
    items: List[UpcomingDeploymentTravelItem] = []
    for sch, eng in rows:
        if _is_pto_schedule(sch):
            continue
        if (sch.schedule_status or "").strip().lower() == "cancelled":
            continue
        items.append(
            UpcomingDeploymentTravelItem(
                schedule_id=str(sch.schedule_id),
                engineer_id=str(eng.engineer_id),
                engineer_name=eng.engineer_name,
                orbit_id=eng.orbit_id,
                country=(sch.country or "").strip() or None,
                fab_city=(sch.fab_city or "").strip() or None,
                fab_site=(sch.fab_site or "").strip() or None,
                support_type=(sch.support_type or "").strip() or None,
                start_date=sch.start_date.isoformat(),
                end_date=sch.end_date.isoformat() if sch.end_date else None,
                days_until=(sch.start_date - today).days,
                schedule_status=sch.schedule_status,
                remarks=(sch.remarks or "").strip() or None,
            )
        )
    return items


def build_email_template(
    deployments: List[UpcomingDeploymentTravelItem],
    company_label: str = "All Companies",
    custom_note: Optional[str] = None,
) -> Tuple[str, str, str]:
    """Build (subject, plain_text_body, html_body) for upcoming deployment travel alerts."""
    count = len(deployments)
    subject = (
        f"[GFO] Upcoming Deployment Travel Alert — "
        f"{count} Deployment{'s' if count != 1 else ''} in Next 2 Months ({company_label})"
    )

    lines = [
        f"Hello,",
        "",
        f"This is an automated reminder from GFO (Global Field Operations) that "
        f"{count} upcoming deployment{'s are' if count != 1 else ' is'} scheduled within the next 2 months "
        f"(excluding PTO) for {company_label}.",
        "",
        "Please verify all required travel and deployment readiness items:",
        "  • Valid Passport & destination Visa",
        "  • Flight & Hotel bookings",
        "  • Travel Insurance (where applicable)",
        "  • Fab site access, badge clearance & safety certifications",
        "  • Laptop / tool readiness",
        "",
    ]
    if custom_note and custom_note.strip():
        lines.extend([f"Additional Note: {custom_note.strip()}", ""])

    if deployments:
        lines.append("Upcoming Deployments:")
        lines.append("-" * 72)
        for d in deployments:
            dest = ", ".join(p for p in [d.fab_site, d.fab_city, d.country] if p) or "TBD"
            end_str = d.end_date or "Ongoing"
            lines.append(
                f"• {d.engineer_name} ({d.orbit_id or '—'}) | {dest} | "
                f"{d.start_date} to {end_str} ({d.days_until}d away)"
            )
        lines.append("-" * 72)
    else:
        lines.append("No non-PTO deployments are scheduled within the next 60 days.")

    lines.extend(["", "Regards,", "GFO Automated Deployment Alert System"])
    plain_body = "\n".join(lines)

    # HTML template
    rows_html = "".join(
        f"""
        <tr>
          <td style="padding:8px 10px;border-bottom:1px solid #e2e8f0;font-weight:600;color:#27343a;">{d.engineer_name}</td>
          <td style="padding:8px 10px;border-bottom:1px solid #e2e8f0;color:#475569;">{d.orbit_id or '—'}</td>
          <td style="padding:8px 10px;border-bottom:1px solid #e2e8f0;color:#27343a;">{', '.join(p for p in [d.fab_site, d.fab_city, d.country] if p) or 'TBD'}</td>
          <td style="padding:8px 10px;border-bottom:1px solid #e2e8f0;color:#27343a;">{d.start_date}</td>
          <td style="padding:8px 10px;border-bottom:1px solid #e2e8f0;color:#475569;">{d.end_date or 'Ongoing'}</td>
          <td style="padding:8px 10px;border-bottom:1px solid #e2e8f0;color:#be1727;font-weight:600;">{d.days_until}d</td>
        </tr>
        """
        for d in deployments
    )

    note_block = (
        f'<div style="margin:16px 0;padding:12px 14px;background:#fff7ed;border:1px solid #fed7aa;border-radius:8px;font-size:13px;color:#7c2d12;">'
        f'<strong>Additional Note:</strong> {custom_note.strip()}</div>'
        if custom_note and custom_note.strip()
        else ""
    )

    table_block = (
        f"""
        <table style="width:100%;border-collapse:collapse;font-size:13px;margin-top:14px;border:1px solid #e2e8f0;border-radius:8px;overflow:hidden;">
          <thead>
            <tr style="background:#f8fafc;color:#475569;text-align:left;">
              <th style="padding:9px 10px;border-bottom:1px solid #e2e8f0;">Engineer</th>
              <th style="padding:9px 10px;border-bottom:1px solid #e2e8f0;">Orbit ID</th>
              <th style="padding:9px 10px;border-bottom:1px solid #e2e8f0;">Destination</th>
              <th style="padding:9px 10px;border-bottom:1px solid #e2e8f0;">Start Date</th>
              <th style="padding:9px 10px;border-bottom:1px solid #e2e8f0;">End Date</th>
              <th style="padding:9px 10px;border-bottom:1px solid #e2e8f0;">Days Away</th>
            </tr>
          </thead>
          <tbody>{rows_html}</tbody>
        </table>
        """
        if deployments
        else '<p style="font-size:13px;color:#64748b;">No non-PTO deployments are scheduled within the next 60 days.</p>'
    )

    html_body = f"""
    <div style="font-family:Inter,Arial,sans-serif;max-width:720px;margin:0 auto;border:1px solid #e2e8f0;border-radius:12px;overflow:hidden;background:#ffffff;">
      <div style="height:4px;background:#be1727;"></div>
      <div style="padding:20px 24px;background:#f8fafc;border-bottom:1px solid #e2e8f0;">
        <h2 style="margin:0;font-size:18px;color:#27343a;">Upcoming Deployment Travel Alert</h2>
        <p style="margin:4px 0 0;font-size:12px;color:#64748b;">{company_label} • Next 2 Months (60 Days) • Excluding PTO</p>
      </div>
      <div style="padding:20px 24px;color:#27343a;font-size:14px;line-height:1.5;">
        <p style="margin-top:0;">
          There {'are' if count != 1 else 'is'} <strong>{count}</strong> upcoming deployment{'s' if count != 1 else ''}
          scheduled in the next 60 days. Please review and confirm all required documents and travel readiness:
        </p>
        <ul style="margin:10px 0 16px;padding-left:20px;font-size:13px;color:#334155;">
          <li>Valid Passport &amp; destination Visa</li>
          <li>Flight &amp; Hotel bookings</li>
          <li>Travel Insurance (where applicable)</li>
          <li>Fab site access, badge clearance &amp; safety certifications</li>
          <li>Laptop &amp; tool readiness</li>
        </ul>
        {note_block}
        {table_block}
        <p style="margin-top:20px;font-size:12px;color:#64748b;">
          Sent automatically by GFO (Global Field Operations).
        </p>
      </div>
    </div>
    """

    return subject, plain_body, html_body


def get_company_label(db: Session, company_ids: Optional[List[UUID]]) -> str:
    if not company_ids:
        return "All Companies"
    if len(company_ids) == 1:
        comp = db.get(Company, company_ids[0])
        return comp.company_name if comp else "Selected Company"
    return f"{len(company_ids)} Selected Companies"


def get_upcoming_travel_overview(
    db: Session,
    company_ids: Optional[List[UUID]] = None,
    site_ids: Optional[List[UUID]] = None,
    include_unassigned_vishay: bool = False,
) -> UpcomingTravelResponse:
    deployments = get_upcoming_deployments(
        db=db,
        company_ids=company_ids,
        site_ids=site_ids,
        include_unassigned_vishay=include_unassigned_vishay,
    )
    label = get_company_label(db, company_ids)
    subject, plain_body, _ = build_email_template(deployments, company_label=label)
    return UpcomingTravelResponse(
        window_days=WINDOW_DAYS,
        total_count=len(deployments),
        smtp_configured=is_smtp_configured(),
        email_subject_preview=subject,
        email_body_preview=plain_body,
        deployments=deployments,
    )


def send_upcoming_travel_alert_email(
    db: Session,
    recipients: List[str],
    company_ids: Optional[List[UUID]] = None,
    site_ids: Optional[List[UUID]] = None,
    include_unassigned_vishay: bool = False,
    custom_note: Optional[str] = None,
) -> dict:
    clean_recipients = []
    for raw in recipients:
        addr = (raw or "").strip()
        if not addr:
            continue
        if not EMAIL_REGEX.match(addr):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid email address: '{addr}'.",
            )
        if addr.lower() not in {r.lower() for r in clean_recipients}:
            clean_recipients.append(addr)

    if not clean_recipients:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please provide at least one valid recipient email address.",
        )

    deployments = get_upcoming_deployments(
        db=db,
        company_ids=company_ids,
        site_ids=site_ids,
        include_unassigned_vishay=include_unassigned_vishay,
    )
    label = get_company_label(db, company_ids)
    subject, plain_body, html_body = build_email_template(
        deployments, company_label=label, custom_note=custom_note
    )

    if not is_smtp_configured():
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=(
                "Email delivery is not configured yet. Set SMTP_HOST, SMTP_USERNAME, "
                "and SMTP_PASSWORD (and optionally SMTP_PORT, SMTP_FROM_EMAIL, SMTP_USE_TLS) "
                "in your backend environment variables."
            ),
        )

    smtp_host = os.getenv("SMTP_HOST", "").strip()
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_user = os.getenv("SMTP_USERNAME", "").strip()
    smtp_pass = os.getenv("SMTP_PASSWORD", "").strip()
    from_email = os.getenv("SMTP_FROM_EMAIL", smtp_user).strip() or smtp_user
    use_tls = os.getenv("SMTP_USE_TLS", "true").strip().lower() in ("1", "true", "yes")

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = from_email
    msg["To"] = ", ".join(clean_recipients)
    msg.set_content(plain_body)
    msg.add_alternative(html_body, subtype="html")

    try:
        with smtplib.SMTP(smtp_host, smtp_port, timeout=20) as server:
            if use_tls:
                server.starttls()
            server.login(smtp_user, smtp_pass)
            server.send_message(msg)
    except Exception as exc:
        logger.exception("Failed to send upcoming travel alert email")
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"SMTP send failed: {exc}",
        )

    return {
        "sent": True,
        "message": f"Alert email sent to {len(clean_recipients)} recipient(s) covering {len(deployments)} deployment(s).",
        "recipient_count": len(clean_recipients),
        "deployment_count": len(deployments),
        "recipients": clean_recipients,
    }

