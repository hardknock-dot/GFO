# Regression test plan

## Existing coverage

The repository contains many backend tests under `backend/app/test_*.py`, migration/static tests under `backend/tools/`, scratch integration tests, and frontend code without an equivalent visible unit-test suite in the indexed source. Existing relevant tests include engineer matching/search, schedule/readiness, dashboard metrics, client portal isolation, uploads, migration schema contracts, and fresh-RDS infrastructure.

## Required new tests

| Case | Level | Expected assertion |
|---|---|---|
| VNL 200mm | service/API | Capability allows schedule. |
| VNL 300mm | service/API | Capability rejects schedule. |
| VSIG 200mm | service/API | Capability allows schedule. |
| VSIG 300mm | service/API | Capability allows schedule. |
| Unqualified engineer | service/API | Schedule creation/update rejects missing active qualification. |
| Temporary assignment | service | Primary site remains unchanged; assignment history records dates/type. |
| Permanent transfer | service/API | Primary site changes; prior assignment closes; history remains. |
| Assignment conflict | service/API | Overlapping active assignments are rejected. |
| Unauthorized fab access | API | User cannot read or mutate a site outside approved scope. |
| Other companies | regression | Existing company workflows work with null site fields. |
| Historical schedules | regression | Legacy rows with free-text fab and null site remain readable/filterable. |
| Audit trail | service/API | Site movement, approval, capability, and qualification events capture actor/company/old/new values. |

## Additional security tests

Test every site-aware endpoint with a user authorized for another company, a user authorized for Vishay but not the requested site (if site scoping is selected), Main Admin, Company Admin/Manager, Viewer, Engineer self-service, Client, and inactive user. Test body `company_id`/site ID mismatch, URL object mismatch, bulk-upload mismatch, and indirect access through reports, matching, readiness, dashboard, travel, performance, missed schedules, and client portal.

## Migration tests

Add static checks for revision parent, nullable legacy columns, FK `ondelete`, unique constraints, indexes, and fresh/legacy configuration isolation. Do not use production Supabase for test setup; use an isolated database or static contract tests.
