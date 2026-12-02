import sys
import os
import uuid
from datetime import date, timedelta
from fastapi.testclient import TestClient

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.main import app
from app.database import SessionLocal, Base, engine
from app.models.company import Company
from app.models.engineer import Engineer
from app.models.user import User
from app.models.schedule import Schedule
from app.models.skill import Skill
from app.models.visa import Visa
from app.models.travel import Travel
from app.models.performance import Performance
from app.models.review_task import ReviewTask
from app.services.security import get_password_hash, create_access_token
from app.services import readiness_service, tier_progression_service, weekly_review_service

client = TestClient(app)

def run_tests():
    print("=== STARTING OPERATIONAL ENHANCEMENTS TEST SUITE ===")
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    suffix = uuid.uuid4().hex[:6]

    try:
        # 1. Setup Company
        company = Company(
            company_id=uuid.uuid4(),
            company_name=f"Test Semicon-{suffix}",
            short_name=f"TS{suffix}",
            is_active=True
        )
        db.add(company)
        db.commit()

        # 2. Setup Manager User
        mgr_user = User(
            user_id=uuid.uuid4(),
            company_id=company.company_id,
            full_name=f"Manager-{suffix}",
            email=f"mgr.{suffix}@test.com",
            password_hash=get_password_hash("pass123"),
            role="Manager",
            is_active=True
        )
        db.add(mgr_user)
        db.commit()
        token = create_access_token({"sub": str(mgr_user.user_id), "role": "Manager"})
        headers = {"Authorization": f"Bearer {token}"}

        # 3. Setup Engineers
        # Engineer in Training
        eng_training = Engineer(
            engineer_id=uuid.uuid4(),
            company_id=company.company_id,
            engineer_name=f"Trainee Eng-{suffix}",
            orbit_id=f"ORB-TR-{suffix}",
            status="Training",
            level="Level 1 - Field Specialist",
            date_of_joining=date.today() - timedelta(days=60)
        )
        # Senior Engineer eligible for Level 2 promotion
        eng_senior = Engineer(
            engineer_id=uuid.uuid4(),
            company_id=company.company_id,
            engineer_name=f"Senior Eng-{suffix}",
            orbit_id=f"ORB-SR-{suffix}",
            status="Active",
            level="Level 1 - Field Specialist",
            industry_experience="2.5 years",
            date_of_joining=date.today() - timedelta(days=800)
        )
        db.add_all([eng_training, eng_senior])
        db.commit()

        # Add Skills for Senior Engineer (2 skills to qualify for Level 2)
        sk1 = Skill(skill_id=uuid.uuid4(), engineer_id=eng_senior.engineer_id, tool_type="Centura Etch", ready_for_primary_role=True)
        sk2 = Skill(skill_id=uuid.uuid4(), engineer_id=eng_senior.engineer_id, tool_type="Endura Deposition", ready_for_primary_role=True)
        # Trainee skill (not yet ready)
        sk_trainee = Skill(skill_id=uuid.uuid4(), engineer_id=eng_training.engineer_id, tool_type="Akara Etch", ready_for_primary_role=False)
        db.add_all([sk1, sk2, sk_trainee])
        db.commit()

        # Add training schedule
        sch_train = Schedule(
            schedule_id=uuid.uuid4(),
            engineer_id=eng_training.engineer_id,
            support_type="Training",
            country="Singapore",
            start_date=date.today() - timedelta(days=14),
            end_date=date.today() - timedelta(days=1),
            schedule_status="Upcoming"
        )
        # Add completed schedule for Senior Engineer with performance score 4.8
        sch_sr = Schedule(
            schedule_id=uuid.uuid4(),
            engineer_id=eng_senior.engineer_id,
            support_type="Installation",
            country="Taiwan",
            start_date=date.today() - timedelta(days=30),
            end_date=date.today() - timedelta(days=10),
            schedule_status="Completed"
        )
        db.add_all([sch_train, sch_sr])
        db.commit()

        perf_sr = Performance(
            performance_id=uuid.uuid4(),
            schedule_id=sch_sr.schedule_id,
            score=4.8,
            feedback="Outstanding installation support"
        )
        db.add(perf_sr)
        db.commit()

        print("[OK] Test environment and entities created.")

        # ========================================================
        # TEST 1: Training Completion & Readiness Record Update
        # ========================================================
        print("Testing Training Completion Endpoint...")
        res_train = client.post(
            f"/api/engineers/{eng_training.engineer_id}/training-complete?schedule_id={sch_train.schedule_id}",
            headers=headers
        )
        assert res_train.status_code == 200, f"Expected 200, got {res_train.status_code}: {res_train.text}"
        data_train = res_train.json()
        assert data_train["new_status"] == "Active"
        assert data_train["skills_updated"] >= 1
        assert data_train["schedule_updated"] is True

        # Verify DB directly
        db.expire_all()
        eng_refreshed = db.get(Engineer, eng_training.engineer_id)
        assert eng_refreshed.status == "Active"
        sk_refreshed = db.get(Skill, sk_trainee.skill_id)
        assert sk_refreshed.ready_for_primary_role is True
        sch_refreshed = db.get(Schedule, sch_train.schedule_id)
        assert sch_refreshed.schedule_status == "Completed"
        print("[PASS] Test 1: Training completion successfully updated readiness record to Active.")

        # ========================================================
        # TEST 2: Scheduling Updates & Readiness Validation
        # ========================================================
        print("Testing Scheduling Readiness & Mobility Check...")
        # Create schedule in Ireland without visa or travel
        res_sch_create = client.post(
            f"/api/engineers/{eng_senior.engineer_id}/schedules",
            json={
                "support_type": "Chamber Upgrade",
                "country": "Ireland",
                "start_date": str(date.today() + timedelta(days=3)),
                "end_date": str(date.today() + timedelta(days=10)),
                "schedule_status": "Upcoming"
            },
            headers=headers
        )
        assert res_sch_create.status_code == 201, f"Expected 201, got {res_sch_create.status_code}: {res_sch_create.text}"
        sch_new = res_sch_create.json()
        assert "readiness_check" in sch_new
        rc = sch_new["readiness_check"]
        assert rc is not None
        assert rc["is_ready"] is False
        assert rc["mobility_cleared"] is False
        assert any("visa or work-permit" in b for b in rc["blockers"])
        print("[PASS] Test 2: Schedule creation successfully triggered onboarding-readiness & mobility check.")

        # ========================================================
        # TEST 3: Alert Prioritization (P1, P2, P3, P4)
        # ========================================================
        print("Testing Operational Alert Prioritization...")
        res_alerts = client.get(f"/api/dashboard/operational-alerts?company_id={company.company_id}", headers=headers)
        assert res_alerts.status_code == 200
        alerts = res_alerts.json()
        assert len(alerts) > 0

        # Verify all alerts have priority and alert_class
        for a in alerts:
            assert a["priority"] in ("P1", "P2", "P3", "P4"), f"Alert {a['id']} has invalid priority {a['priority']}"
            assert a["alert_class"] in ("exception", "reminder", "validation")

        # Verify deterministic priority order: all P1s before P2s, P2s before P3s, P3s before P4s
        prio_map = {"P1": 0, "P2": 1, "P3": 2, "P4": 3}
        prio_values = [prio_map[a["priority"]] for a in alerts]
        assert prio_values == sorted(prio_values), f"Alerts are not sorted by priority! Got: {prio_values}"
        print(f"[PASS] Test 3: Operational alerts correctly prioritized and sorted (Total: {len(alerts)}).")

        # ========================================================
        # TEST 4: Tier Progression Tasks & Promotion Workflow
        # ========================================================
        print("Testing Tier Progression Evaluation & Review Task...")
        res_tasks = client.get(f"/api/tier-progression/tasks?company_id={company.company_id}", headers=headers)
        assert res_tasks.status_code == 200
        tasks = res_tasks.json()
        # eng_senior should be eligible for Level 2 - Senior Specialist!
        matching_tasks = [t for t in tasks if t["engineer_id"] == str(eng_senior.engineer_id)]
        assert len(matching_tasks) == 1, f"Expected 1 progression task for Senior Eng, got {len(matching_tasks)}"
        task = matching_tasks[0]
        assert task["proposed_tier"] == "Level 2 - Senior Specialist"
        assert task["status"] == "PENDING"
        print(f"[PASS] Test 4A: Tier progression eligibility generated review task for {eng_senior.engineer_name}.")

        # Approve promotion
        res_review = client.post(
            f"/api/tier-progression/tasks/{task['task_id']}/review",
            json={"action": "APPROVE", "review_notes": "Meets tenure and tool certification criteria."},
            headers=headers
        )
        assert res_review.status_code == 200
        task_approved = res_review.json()
        assert task_approved["status"] == "APPROVED"

        # Verify engineer's level updated in DB
        db.expire_all()
        eng_promoted = db.get(Engineer, eng_senior.engineer_id)
        assert eng_promoted.level == "Level 2 - Senior Specialist"
        print("[PASS] Test 4B: Manager approved promotion, engineer level updated to Level 2 - Senior Specialist.")

        # ========================================================
        # TEST 5: Weekly Review (Missing Feedback & Overdue Actions)
        # ========================================================
        print("Testing Weekly Review Endpoint...")
        # Create a completed schedule without feedback
        sch_no_feedback = Schedule(
            schedule_id=uuid.uuid4(),
            engineer_id=eng_training.engineer_id,
            support_type="Customer PM",
            country="Singapore",
            start_date=date.today() - timedelta(days=20),
            end_date=date.today() - timedelta(days=5),
            schedule_status="Completed"
        )
        db.add(sch_no_feedback)
        db.commit()

        res_wr = client.get(f"/api/weekly-review?company_id={company.company_id}", headers=headers)
        assert res_wr.status_code == 200
        wr_data = res_wr.json()
        assert "kpis" in wr_data
        assert "missing_feedback" in wr_data
        assert "overdue_actions" in wr_data

        # Verify missing feedback list contains sch_no_feedback
        missing_ids = [m["schedule_id"] for m in wr_data["missing_feedback"]]
        assert str(sch_no_feedback.schedule_id) in missing_ids
        print(f"[PASS] Test 5: Weekly review successfully aggregates missing feedback (Count: {wr_data['kpis']['missing_feedback_count']}).")

        print("\n============================================================")
        print("ALL OPERATIONAL ENHANCEMENTS TESTS PASSED SUCCESSFULLY!")
        print("============================================================")

    finally:
        db.close()

if __name__ == "__main__":
    run_tests()
