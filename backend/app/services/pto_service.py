import calendar
from datetime import date
from sqlalchemy import select, and_, or_
from sqlalchemy.orm import Session
from app.models.schedule import Schedule
from app.models.engineer import Engineer
from app.models.company import Company
from app.models.company_site import CompanySite


def add_calendar_month(value: date) -> date:
    month_index = value.year * 12 + value.month
    year, month_index = divmod(month_index, 12)
    month = month_index + 1
    return date(year, month, min(value.day, calendar.monthrange(year, month)[1]))


def is_qualifying_deployment(schedule: Schedule) -> bool:
    support_type = (schedule.support_type or '').strip().upper()
    status = (schedule.schedule_status or '').strip().upper()
    if status in {'CANCELLED', 'CANCELED'}:
        return False
    return not (
        'PTO' in support_type
        or 'LEAVE' in support_type
        or 'TIME OFF' in support_type
        or support_type in {'HOLIDAY', 'VACATION'}
    )


def get_derived_pto(
    db: Session,
    company_id=None,
    site_ids=None,
    vishay_company_ids=None,
    today: date | None = None,
):
    today = today or date.today()
    stmt = (
        select(Schedule, Engineer, Company.company_name, CompanySite.site_code, CompanySite.site_name)
        .join(Engineer, Schedule.engineer_id == Engineer.engineer_id)
        .join(Company, Engineer.company_id == Company.company_id)
        .outerjoin(CompanySite, Schedule.site_id == CompanySite.site_id)
        .where(Schedule.end_date.is_not(None), Schedule.end_date <= today)
    )
    conditions = []
    if company_id is not None:
        if isinstance(company_id, (list, tuple, set)):
            conditions.append(Engineer.company_id.in_(company_id))
        else:
            conditions.append(Engineer.company_id == company_id)
    if vishay_company_ids:
        conditions.append(
            or_(
                ~Engineer.company_id.in_(vishay_company_ids),
                Schedule.site_id.in_(site_ids or []),
            )
        )
    if conditions:
        stmt = stmt.where(and_(*conditions))

    records = []
    for schedule, engineer, company_name, site_code, site_name in db.execute(stmt).all():
        if not is_qualifying_deployment(schedule):
            continue
        completion = add_calendar_month(schedule.end_date)
        completed = today > completion
        records.append({
            'pto_id': schedule.schedule_id,
            'schedule_id': schedule.schedule_id,
            'engineer_id': engineer.engineer_id,
            'engineer_name': engineer.engineer_name,
            'employee_id': engineer.lam_id,
            'company_id': engineer.company_id,
            'company_name': company_name,
            'site_id': schedule.site_id,
            'site_code': site_code,
            'site_name': site_name,
            'deployment_end_date': schedule.end_date,
            'pto_start_date': schedule.end_date,
            'pto_completion_date': completion,
            'remaining_days': 0 if completed else max((completion - today).days, 0),
            'status': 'COMPLETED' if completed else 'ACTIVE',
            'alert': 'PTO period completed — one month has elapsed.' if completed else None,
        })
    return sorted(records, key=lambda item: (item['status'] != 'ACTIVE', item['pto_completion_date']))
