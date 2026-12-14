# Implementation specification (future work)

This document is a design target only. No implementation was made during the audit.

## Models to modify

1. `backend/app/models/engineer.py`: nullable `primary_site_id` FK to `company_sites.site_id`; relationship; retain `company_id` and all legacy fields.
2. `backend/app/models/schedule.py`: nullable `site_id` FK and nullable `wafer_size`; relationship; retain free-text fields for historical compatibility.
3. `backend/app/schemas/engineer.py`: create/update/response primary-site field with company/site validation outside Pydantic.
4. `backend/app/schemas/schedule.py`: create/update/response site and wafer fields.
5. `backend/app/models/audit_log.py` only if site events require stronger FK/index conventions; existing JSON event shape is otherwise sufficient.

## New models

Create `company_site.py`, `fab_wafer_capability.py`, `engineer_site_assignment.py`, and `engineer_wafer_qualification.py`. Use UUID PKs, explicit relationships, timestamps, and FKs consistent with fresh-RDS conventions. Assignment and qualification rows should carry company context where required for authorization and indexes.

## Backend routes/services

Add site/capability read endpoints and controlled assignment/qualification endpoints. Modify `routers/engineers.py`, `routers/schedules.py`, `routers/skills.py` only where the new concepts are exposed; keep the existing `skills` module distinct from qualifications. Update `auth_service.py` with site-scope checks if business confirmation requires them. Update `audit_service.py` call sites for primary-site change, temporary assignment, permanent transfer, approval/rejection, capability changes, and qualification verification.

Modify `engineer_service.py`, `schedule_service.py`, `readiness_service.py`, `engineer_matching.py`, dashboard/report services, and upload services. Centralize capability and qualification validation in a service so create, update, upload, and self-service paths cannot diverge.

## Frontend components/services

Likely change points: `src/pages/EngineersPage.tsx`, `src/pages/EngineerProfilePage.tsx`, `src/pages/SchedulePage.tsx`, `src/pages/SkillsPage.tsx` only for navigation/qualification separation, `src/context/CompanyContext.tsx`, `src/services/engineers.ts`, `schedule.ts`, `skills.ts`, new site/assignment/qualification clients, matching/readiness/report hooks, and shared dropdown/search components. Add a Vishay-only feature flag or capability response; do not add site controls to other companies unless enabled.

## Migration shape

Build from the verified lineage head: `0001_add_engineer_account_fields` for legacy or `f5_integrity` for fresh-RDS, never by assumption. Create new tables first, then nullable columns and indexes. Do not backfill production data in the feature migration without a separately approved mapping process.

## Non-functional requirements

All site/qualification mutations require backend authorization, transaction boundaries, audit events, and tests at both service and API levels. Historical schedules must remain readable with null site IDs. Cross-company and cross-site object ownership must be checked server-side.
