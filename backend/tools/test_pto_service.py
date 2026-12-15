from datetime import date
from types import SimpleNamespace
from uuid import uuid4

from app.services.pto_service import add_calendar_month, get_derived_pto


class FakeResult:
    def __init__(self, rows):
        self.rows = rows

    def all(self):
        return self.rows


class FakeDb:
    def __init__(self, rows):
        self.rows = rows

    def execute(self, _statement):
        return FakeResult(self.rows)


def test_calendar_month_and_qualifying_record_serialization():
    engineer_id = uuid4()
    schedule_id = uuid4()
    schedule = SimpleNamespace(
        schedule_id=schedule_id,
        engineer_id=engineer_id,
        support_type='Customer Support',
        schedule_status='Completed',
        end_date=date(2024, 1, 31),
        site_id=uuid4(),
    )
    engineer = SimpleNamespace(
        engineer_id=engineer_id,
        engineer_name='Test Engineer',
        lam_id='EMP-1',
        company_id=uuid4(),
    )

    records = get_derived_pto(
        FakeDb([(schedule, engineer, 'Vishay Semiconductor', 'VNL', 'VNL')]),
        today=date(2024, 2, 15),
    )

    assert add_calendar_month(date(2024, 1, 31)) == date(2024, 2, 29)
    assert len(records) == 1
    assert records[0]['company_name'] == 'Vishay Semiconductor'
    assert records[0]['pto_completion_date'] == date(2024, 2, 29)
    assert records[0]['status'] == 'ACTIVE'


def test_empty_pto_result_is_safe():
    assert get_derived_pto(FakeDb([]), today=date(2024, 2, 15)) == []
