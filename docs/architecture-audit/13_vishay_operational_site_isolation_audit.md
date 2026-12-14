# GFO Vishay Operational Site-Isolation Audit

## Scope and result

This audit covers backend routes and service query paths for engineers, schedules, operational data, reports, exports, notifications, customer views, and frontend flows. Company isolation was not treated as site isolation. The frontend `SiteContext` remains a usability filter only; backend authorization is authoritative.

Confirmed fixes in Phases 5G and 5G.1 add the authenticated user's active Vishay site scope to dashboard metrics, operational alerts, report summaries/category/CSV exports, feedback/escalations/deployment-country reports, engineer-owned operational lists, deployment diary, weekly review, client aggregates, matching, tier progression, filter metadata, and Vishay write entry points.

No schema, migration, production SQL, permission seed, or company-membership change was made.

## Central authorization path

`backend/app/services/auth_service.py` now exposes `get_authorized_vishay_site_ids()`. It delegates to the existing `get_accessible_site_ids()` resolver, preserving role behavior:

- Main/Global Admin: all active Vishay sites in authorized company scope.
- Manager/Company Admin: company-wide Vishay site scope.
- Client/Viewer: read-only active Vishay site scope.
- Fab Manager/Ops Executive: active explicitly assigned sites.
- Engineers: existing self-service and record checks remain authoritative.

The helper is used by dashboard, reports, operational, engineer, list, deployment-diary, weekly-review, and upload paths. Empty site scope is meaningful for a Vishay user and does not fall back to unrestricted company data.

## Endpoint inventory and classification

### Safe or already record-scoped

| Endpoint group | Classification | Evidence / behavior |
|---|---|---|
| `GET /api/engineers/{engineer_id}` and engineer child detail routes | SAFE | `get_engineer_and_verify()` enforces company, self-service, and primary-site access. |
| `GET/POST /api/engineers/{id}/schedules` | SAFE | Schedule access is verified and schedule-site validation is enforced for Vishay writes. |
| `GET/POST/PUT/DELETE /api/schedules*` | SAFE | Schedule verification and site-aware mutation validation are present. |
| `GET/POST/PUT/DELETE /api/sites*` | SAFE | Site-access service applies site/company authorization. |
| Transfer request endpoints | SAFE | Request service applies company/site scope, pending-state checks, and approval locking. |
| Engineer self-service routes under `/api/engineer-me` | SAFE | Authenticated engineer identity and self-service checks are applied. |
| `/api/operational` engineer/schedule detail alerts | SAFE | Detail records are verified before alert generation; site scope is now passed to the aggregate alert service. |

### Fixed in this pass

| Endpoint | Classification before fix | Correction |
|---|---|---|
| `GET /api/dashboard` | NEEDS_SITE_FILTER | Dashboard engineer, schedule, visa, and travel queries now receive authorized Vishay site scope. Engineer visibility considers primary site or an authorized schedule site; schedules use `schedules.site_id`. |
| `GET /api/dashboard/operational-alerts` | NEEDS_SITE_FILTER | Operational aggregate queries now filter engineer- and schedule-derived entities by site scope. |
| `GET /api/reports/summary` | NEEDS_SITE_FILTER | All summary module queries and alert counts now apply site scope. |
| `GET /api/reports/category/{category}` | NEEDS_SITE_FILTER | Workforce, schedules, skills, visas, leave, travel, performance, missed-schedule, and operational category queries now apply site scope. |
| `GET /api/reports/export/csv` | NEEDS_SITE_FILTER | CSV generation uses the same filtered category-report path. The previously incomplete router handler now returns a CSV response. |
| `GET /api/reports/feedback` | NEEDS_SITE_FILTER | Performance rows are filtered by schedule site. |
| `GET /api/reports/escalations` | NEEDS_SITE_FILTER | Escalation rows are filtered by schedule site. |
| `GET /api/reports/deployments-by-country` | NEEDS_SITE_FILTER | Deployment rows are filtered by `schedules.site_id`. |
| Engineer and schedule operational alert aggregates | NEEDS_SITE_FILTER | Site scope is propagated from the authenticated request into the service. |
| `GET /api/skills`, `/api/visa`, `/api/travel`, `/api/performance`, `/api/leave`, `/api/missed-schedule` | NEEDS_SITE_FILTER | List queries now apply primary-site predicates for engineer-owned records and `schedules.site_id` predicates for schedule-derived records. Detail verification and mutations also enforce record-site access. |
| `GET/POST/PUT/DELETE /api/deployment-diary*` | NEEDS_SITE_FILTER / NEEDS_WRITE_AUTHORIZATION | Reads use schedule-site scope with primary-site fallback for schedule-less entries; create/update/delete validate the affected engineer/schedule site and retain existing write/delete rules. |
| `GET /api/weekly-review` | NEEDS_SITE_FILTER | Engineer, schedule, performance, travel, and visa inputs are site-scoped before aggregation. |
| `/api/client/*` workforce, expertise, deployments, geography and company detail | NEEDS_SITE_FILTER | Client aggregate inputs are filtered to authorized Vishay primary sites and schedule sites; non-Vishay company behavior is preserved. |
| `GET/POST/PUT/DELETE /api/ion-skills/*` | SAFE / NOT_APPLICABLE | This router is explicitly Axcelis ION-company scoped; it does not expose Vishay records. Existing ION authorization remains unchanged. |
| `/api/tier-progression/*` | NEEDS_SITE_FILTER / NEEDS_WRITE_AUTHORIZATION | Task listing is restricted to visible Vishay engineers; review mutation rechecks company and primary-site access before changing engineer level. |
| `POST /api/engineers/match` | NEEDS_SITE_FILTER | Vishay candidates and overlap/all-schedule reads are limited to authorized site scope; LAM/Axcelis matching remains company-scoped. |
| `GET /api/engineers/options` | NEEDS_SITE_FILTER | Tool metadata derives from site-scoped engineer and skill rows. |
| `POST /api/upload` | NEEDS_WRITE_AUTHORIZATION | Vishay uploads now require an authorized WRITE site scope in addition to existing company/write checks. Existing row-level company validation remains. |
| `GET /api/upload/download-report/*` | NEEDS_WRITE_AUTHORIZATION | Download now requires an authenticated write-capable role; report files have no persisted company/site association, so per-report site authorization remains unresolved. |

### Remaining gaps requiring follow-up

These routes still use company/engineer scoping without a centralized Vishay site scope and should not be treated as site-isolated:

| Endpoint group | Classification | Required correction |
|---|---|---|
| `POST /api/upload` row-level site validation | FIXED | A preflight workbook pass resolves explicit engineer, orbit, schedule, and site references before upload history creation or parser-side writes. It rejects cross-company, cross-site, inactive, mismatched, and unauthorized Vishay references with generic row-level errors. |
| `GET /api/upload/download-report/*` per-report ownership | FIXED | Random report filenames now require an adjacent ownership sidecar containing creator, company, generation-time site scope, creation time, and expiry. Downloads enforce owner/admin, company, current site intersection, authentication, and expiry checks. |
| `/api/admin/overview` | GLOBAL_ADMIN_ONLY | Main/Global Admin-only behavior is preserved. If later exposed to Vishay managers, site-scoped aggregation is required first. |
| `/api/admin/engineers/export-credentials` | GLOBAL_ADMIN_ONLY | Main/Global Admin-only credential export remains outside ordinary site views; do not broaden it without a separate security review. |

### Not applicable or intentionally company/global

- Authentication, health, company selection, theme, and site metadata endpoints are not operational engineer/schedule aggregates.
- LAM Research and Axcelis company-level behavior remains unchanged by the Vishay-specific aggregate filters.
- Pending transfer requests do not alter site access or schedule authorization.
- Historical schedule fields remain unchanged; approved primary-site transfers do not rewrite history.

## Frontend data-flow findings

- `SiteContext` loads `/api/sites/me` and filters selected-site views for usability.
- `useEngineers` and `useSchedule` apply selected-site presentation filtering, but backend filtering is now authoritative for the audited aggregates.
- Transfer UI uses the transfer request APIs and shows pending status separately from schedule site.
- Reports, dashboard, notifications, customer pages, uploads, and generated reports now receive backend authorization where listed above. Frontend filtering remains non-authoritative.

## Files changed

- `backend/app/services/auth_service.py`
- `backend/app/routers/dashboard.py`
- `backend/app/services/dashboard_service.py`
- `backend/app/routers/operational.py`
- `backend/app/services/operational_service.py`
- `backend/app/routers/reports.py`
- `backend/app/services/report_service.py`
- `backend/tools/test_phase5g_site_isolation.py`
- `backend/app/services/skill_service.py`, `visa_service.py`, `travel_service.py`, `performance_service.py`, `leave_service.py`, `missed_schedule_service.py`
- `backend/app/routers/skills.py`, `visa.py`, `travel.py`, `performance.py`, `leave.py`, `missed_schedule.py`
- `backend/app/services/deployment_diary_service.py`, `backend/app/routers/deployment_diary.py`
- `backend/app/services/weekly_review_service.py`, `backend/app/routers/weekly_review.py`
- `backend/app/services/client_service.py`, `backend/app/services/engineer_matching.py`, `backend/app/routers/engineers.py`, `backend/app/services/engineer_service.py`
- `backend/app/services/tier_progression_service.py`, `backend/app/routers/tier_progression.py`, `backend/app/routers/upload.py`
- `backend/tools/test_phase5g1_remaining_site_isolation.py`
- `backend/tools/test_phase5g2_upload_security.py`

## Verification

The site-scope predicate tests cover engineer-primary and schedule-site predicates and confirm that aggregate routers use the authenticated site resolver. Existing Phase 5A–5F regression tests remain part of the validation run.

## Security conclusion

The two Phase 5G.2 gaps are implemented and covered by focused tests. Upload preflight occurs before upload history creation and parser writes; report downloads require ownership metadata and current authorization. This audit does not establish production readiness.
