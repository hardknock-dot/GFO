# CONVERT.md — Complete GFO / ORMP Architecture, Database, API & Migration Blueprint

**Purpose:** Authoritative, source-verified reverse-engineering specification for migrating **GFO (Global Field Operations / Orbit Resource Management Portal — ORMP)** to:
- **Frontend:** React 18 + Vite 6 (reused and reconnected)
- **Backend:** WordPress + custom PHP plugin (REST API under `/wp-json/gfo/v1`)
- **Database:** MySQL 8 / MariaDB 10.6+
- **Hosting:** Shared hosting (with explicit compatibility assessment)

**Ground-Truth Verification Notes:**
- **No** NestJS, Redis, Celery/workers, PDF generation/extraction, AI/LLM/embedding pipelines, `pgvector`, or SMTP/email delivery exist in this repository.
- Actual stack: **React 18 + TypeScript + Vite 6** frontend; **FastAPI + SQLAlchemy + PostgreSQL + OpenPyXL** backend; optional **Microsoft Graph / SharePoint** for engineer photo uploads.
- `GET /api/health/diagnostic` does **not** exist in the current `backend/app/routers/health.py` (only `GET /api/health` and `GET /api/health/database`).
- All secret values are redacted (`<REDACTED>`). Do not modify application source files when using this document.

---

## 1. Repository Structure & Technology Stack

### 1.1 Source Tree (Excluding Generated Artifacts)
```text
GFO/
├── .env.example                       # Frontend env template (VITE_*)
├── package.json                       # React 18.3.1, Vite 6.2.0, TS 5.7.3, Tailwind 3.4.17
├── vite.config.ts / tailwind.config.js / vercel.json / index.html
├── src/
│   ├── App.tsx                        # Root providers & React Router routes
│   ├── index.css                      # Refined enterprise CSS variables & responsive rules
│   ├── config/                        # companyThemes.ts, ionSkillLevels.ts
│   ├── context/                       # AuthContext, CompanyContext, SiteContext, ThemeContext, UserContext
│   ├── hooks/                         # TanStack React Query hooks
│   ├── services/                      # 26 Axios API client modules
│   ├── components/                    # layout/, common/, dashboard/, engineer/, engineers/, ionSkills/, schedule/, settings/, forms/
│   ├── pages/                         # 35 TSX pages (2 unrouted: MainAdminPage, WeeklyReviewPage)
│   └── types/                         # TypeScript interfaces
└── backend/
    ├── Dockerfile                     # python:3.14-slim, non-root appuser, port 8000
    ├── requirements.txt               # fastapi, uvicorn, sqlalchemy, psycopg[binary], pyjwt, bcrypt, openpyxl, alembic==1.20.0
    ├── .env.example                   # Backend env template
    ├── alembic/versions/              # 0001_add_engineer_account_fields.py (legacy/staging)
    ├── alembic_fresh_rds/versions/    # f0_core → f1_tenant_settings → f2_operational → f3_audit_requests → f4_ion_upload → f5_integrity → f6_engineer_site_transfer
    ├── tools/                         # DB metadata inspector & migration tests
    └── app/
        ├── main.py                    # FastAPI app, CORS, global handler, 29 mounted routers
        ├── config.py                  # Pydantic Settings
        ├── database.py                # SQLAlchemy engine & SessionLocal
        ├── models/                    # 26 model files (28 tables)
        ├── schemas/                   # Pydantic DTO schemas
        ├── routers/                   # 31 router files (29 mounted, 2 unmounted)
        └── services/                  # Business logic, RBAC, upload, matching, readiness, alerts, reports, PTO, site access
```

### 1.2 Companies / Tenants
- **LAM Research:** `11b9d863-b83c-4af3-8db5-b6e773f78235` (code `LAM`)
- **Axcelis Technologies (ION):** `f81bd16c-2f63-4818-a653-7486fe3f45ec` (code `AXCELIS`) — enables **ION Skill & Experience Matrix**
- **Axcelis (CCS):** `725584e5-1708-40b3-a1d6-3ffbdca21316` (code `AXC(CCS)`)
- **Vishay Semiconductor:** `34d51cd0-fb63-4684-96a3-662477298678` (code `VISHAY`) — enables **Site Access**, **Post-Deployment PTO** (`/pto`), **Vishay Skill Matrix**, **Shift Type / General Shift**, and **Travel Insurance End Date**
- **Master All Data:** virtual `all-data` view (code `ALL`) for `Main Admin` / `Global Admin`; theme stored in `localStorage` (`ormp_all_data_theme_key`), never written to DB.

### 1.3 Verified Implementation Status
| Status | Items |
| :--- | :--- |
| **Verified Implemented** | Auth/JWT login, multi-tenant switching & theming, Executive Dashboard (incl. `distinct_fabs_count` & `engineers_on_fabs_count`), Engineers CRUD + server-side sorting + matching, Schedule CRUD + readiness + `/schedule/:id`, Deployment Diary (bidirectionally linked to `/schedule/:id`), Visa, Travel, Leave, Derived Post-Deployment PTO (Vishay), Missed Schedules, Performance & Escalations, Operational Alerts (10 rules), Reports + CSV export, Bulk `.xlsx` Upload + 24h error reports, Delete Requests, Settings & Theme, User Management & Audit Logs, Vishay Site Access, ION Skill Matrix, Engineer Self-Service Portal, Client Portal |
| **Unmounted / Unrouted** | Backend: `engineer_site_transfer_requests.py` (table + migration `f6` exist) and `engineer_status_change_requests.py` exist on disk but are **not** mounted in `main.py`. Frontend: `MainAdminPage.tsx` and `WeeklyReviewPage.tsx` exist on disk but are **not** routed in `App.tsx`. |
| **Partial / Mismatch** | `POST /api/auth/refresh` exists on backend, but `src/services/axios.ts` immediately logs out on `401` instead of refreshing. `upload.py` docstring mentions CSV, but only `.xlsx` (`openpyxl`) is implemented. `DELETE /api/users/{target_user_id}` references legacy `general_delete_requests`. |
| **Config-Dependent** | SharePoint / Microsoft Graph photo upload (`SHAREPOINT_TENANT_ID`, `SHAREPOINT_CLIENT_ID`, `SHAREPOINT_CLIENT_SECRET`). |

---

## 2. Complete Database Dictionary (28 Tables / 26 Model Files)

Legend: `column | type | nullable | default | PK/FK(target ON DELETE)` (Python attr noted when different). All PKs are `UUID`.

```mermaid
erDiagram
    companies ||--o{ users : "company_id"
    companies ||--o{ user_companies : "grants"
    users ||--o{ user_companies : "access"
    companies ||--|| company_settings : "settings"
    companies ||--|| company_theme_settings : "theme"
    companies ||--o{ company_sites : "sites"
    company_sites ||--o{ fab_wafer_capabilities : "200/300mm"
    company_sites ||--o{ user_site_access : "scopes"
    users ||--o{ user_site_access : "granted"
    company_sites ||--o{ engineers : "primary_site_id"
    users ||--o| engineers : "engineer_id"
    engineers ||--o{ schedules : "engineer_id"
    company_sites ||--o{ schedules : "site_id"
    engineers ||--o{ deployment_diary : "logs"
    schedules ||--o{ deployment_diary : "schedule_id"
    engineers ||--o{ visa_details : "holds"
    schedules ||--o{ travel_arrangements : "travel"
    schedules ||--o{ missed_schedules : "delays"
    engineers ||--o{ ion_skill_experiences : "ION"
    ion_skill_experiences ||--o{ ion_skill_assessments : "rates"
    ion_skill_tools ||--o{ ion_skill_assessments : "tool"
    companies ||--o{ bulk_uploads : "uploads"
    companies ||--o{ review_tasks : "tasks"
    engineers ||--o{ engineer_site_transfer_requests : "transfer"
```

### 2.1 Identity, Multi-Tenancy & Configuration
1. **`companies`** (`company.py`): `company_id | UUID | NO | - | PK`; `company_name | String | NO`; `short_name | String | NO`; `logo | String | YES`; `is_active | Boolean | NO | True`; `created_at | DateTime | YES`; `updated_at | DateTime | YES`.
2. **`users`** (`user.py`): `user_id | UUID | NO | - | PK`; `company_id | UUID | YES | - | FK(companies, SET NULL)`; `engineer_id | UUID | YES | - | FK(engineers, SET NULL)`; `full_name | String(150) | NO`; `email | String(150) | NO | - | UNIQUE`; `username | String(100) | YES`; `password_hash | String | NO`; `goes_by | String(100) | YES`; `avatar_url | String | YES`; `role | String(30) | NO`; `is_active | Boolean | YES | True`; `must_change_password | Boolean | NO | False (server: false)`; `temp_password_expires_at | DateTime | YES`; `last_login | DateTime | YES`; `created_at | DateTime | YES | utcnow`; `updated_at | DateTime | YES | utcnow`. Index: `uq_users_username_lower` (`lower(username) WHERE username IS NOT NULL`, **PostgreSQL partial unique**).
3. **`user_companies`** (`user_company.py`): `user_company_id | UUID | NO | uuid4 | PK`; `user_id | UUID | NO | - | FK(users, CASCADE), idx`; `company_id | UUID | NO | - | FK(companies, CASCADE), idx`; `created_at | DateTime | NO | utcnow`. Unique: `uq_user_company(user_id, company_id)`.
4. **`company_settings`** (`company_settings.py`): `setting_id | UUID | NO | uuid4 | PK`; `company_id | UUID | NO | - | FK(companies, CASCADE), UNIQUE`; `visa_expiration_days | Integer | NO | 30`; `visa_alerts_enabled | Boolean | NO | True`; `deployment_alerts_enabled | Boolean | NO | True`; `travel_alerts_enabled | Boolean | NO | True`; `leave_alerts_enabled | Boolean | NO | True`; `missed_schedule_alerts_enabled | Boolean | NO | True`; `operational_remark_alerts_enabled | Boolean | NO | True`; `performance_alerts_enabled | Boolean | NO | True`; `created_at | DateTime | YES | utcnow`; `updated_at | DateTime | YES | utcnow`.
5. **`company_theme_settings`** (`company_theme.py`): `company_theme_id | UUID | NO | uuid4 | PK`; `company_id | UUID | NO | - | FK(companies, CASCADE), UNIQUE`; `theme_key | String(50) | NO | "default"`; `created_at | DateTime | NO | utcnow`; `updated_at | DateTime | NO | utcnow`.
6. **`company_sites`** (`company_site.py`): `site_id | UUID | NO | - | PK`; `company_id | UUID | NO | - | FK(companies), idx`; `site_code | String(30) | NO`; `site_name | String(150) | NO`; `country | String(100) | NO`; `city | String(150) | YES`; `is_active | Boolean | NO | server: TRUE`; `created_at | DateTime | NO | CURRENT_TIMESTAMP`; `updated_at | DateTime | NO | CURRENT_TIMESTAMP`. Unique: `uq_company_sites_company_code(company_id, site_code)`, `uq_company_sites_company_site(company_id, site_id)`.
7. **`fab_wafer_capabilities`** (`fab_wafer_capability.py`): `capability_id | UUID | NO | - | PK`; `site_id | UUID | NO | - | FK(company_sites), idx`; `wafer_size_mm | Integer | NO`; `created_at | DateTime | NO | CURRENT_TIMESTAMP`. Unique: `(site_id, wafer_size_mm)`. Check: `wafer_size_mm IN (200, 300)`.
8. **`user_site_access`** (`user_site_access.py`): `user_site_access_id | UUID | NO | - | PK`; `user_id | UUID | NO | - | FK(users, RESTRICT), idx`; `site_id | UUID | NO | - | FK(company_sites, RESTRICT), idx`; `access_level | String(10) | NO`; `is_active | Boolean | NO | server: TRUE`; `granted_by | UUID | NO | - | FK(users, RESTRICT)`; `updated_by | UUID | YES | - | FK(users, RESTRICT)`; `created_at | DateTime | NO`; `updated_at | DateTime | NO`. Unique: `(user_id, site_id)`. Check: `access_level IN ('READ', 'WRITE')`.

### 2.2 Engineers & Skills
9. **`engineers`** (`engineer.py`): `engineer_id | UUID | NO | - | PK`; `company_id | UUID | NO` (**no direct FK to `companies`**; participates in composite FK); `primary_site_id | UUID | YES | idx` (composite FK `(company_id, primary_site_id) -> company_sites(company_id, site_id)`); `engineer_name | String(150) | NO`; `goes_by | String(100) | YES`; `employee_id (attr: lam_id) | String(50) | YES`; `orbit_id | String(50) | NO`; `level | String(100) | YES`; `date_of_joining | Date | YES`; `primary_tool (attr: primary_tool_type) | String(100) | YES`; `module_type | Text | YES`; `customer_experience (attr: lam_experience) | String(100) | YES`; `industry_experience | String(100) | YES`; `status | String(30) | YES`; `email | String(255) | YES`; `phone_number | String(30) | YES`; `avatar_url | String(1000) | YES`; `created_at | DateTime | YES`; `updated_at | DateTime | YES`. Unique: `uq_engineers_company_engineer(company_id, engineer_id)`.
10. **`skills`** (`skill.py`): `skill_id | UUID | NO | - | PK`; `engineer_id | UUID | NO` (**app-ref, no DB FK**); `country | String(100) | YES`; `fab | String(150) | YES`; `wafer_size | String(50) | YES`; `tool_type | String(100) | YES`; `start_date | Date | YES`; `end_date | Date | YES`; `number_of_tools | Integer | YES`; `role | String(100) | YES`; `previous_process_startup | Boolean | YES`; `previous_cm_pm | Boolean | YES`; `ready_for_primary_role | Boolean | YES`; `comments | Text | YES`; `created_at | DateTime | YES`; `updated_at | DateTime | YES`.
11. **`vishay_skill_matrix`** (`vishay_skill_matrix.py`): `skill_matrix_id | UUID | NO | - | PK` (API alias `skill_id`); `engineer_id | UUID | NO` (**app-ref**); `company_id | UUID | NO` (**app-ref**); `equipment_manufacturer | String | YES`; `wafer_size | String | YES`; `model | String | YES`; `process | String | YES`; `chamber | String | YES`; `years_experience | Numeric | YES`; `last_time_on_tool | Date | YES`; `skill_level | String | YES`; `preventive_maintenance | Boolean | YES`; `corrective_maintenance | Boolean | YES`; `process_startup | Boolean | YES`; `installation_experience | Boolean | YES`; `decommission_experience | Boolean | YES`; `vendor_trained | Boolean | YES`; `most_relevant_position | String | YES`; `certification_level | String | YES`; `created_by | UUID | YES` (**app-ref**); `updated_by | UUID | YES` (**app-ref**); `created_at | DateTime | YES`; `updated_at | DateTime | YES`.
12. **`ion_skill_tools`** (`ion_skill.py`): `tool_id | UUID | NO | uuid4 | PK`; `tool_name | String(150) | NO | UNIQUE`; `display_order | Integer | NO | 0`; `is_active | Boolean | NO | True`; `created_at | DateTime | NO | utcnow`; `updated_at | DateTime | NO | utcnow`.
13. **`ion_skill_experiences`** (`ion_skill.py`): `experience_id | UUID | NO | uuid4 | PK`; `engineer_id | UUID | NO | - | FK(engineers, CASCADE)`; `company_id | UUID | NO | - | FK(companies, RESTRICT)`; `where_location | Text | NO`; `start_date | Date | YES`; `end_date | Date | YES`; `notes | Text | YES`; `created_at | DateTime | NO | utcnow`; `updated_at | DateTime | NO | utcnow`.
14. **`ion_skill_assessments`** (`ion_skill.py`): `assessment_id | UUID | NO | uuid4 | PK`; `experience_id | UUID | NO | - | FK(ion_skill_experiences, CASCADE)`; `engineer_id | UUID | NO | - | FK(engineers, RESTRICT)`; `company_id | UUID | NO | - | FK(companies, RESTRICT)`; `tool_id | UUID | NO | - | FK(ion_skill_tools, RESTRICT)`; `skill_level | Integer | NO`; `assessment_comment | Text | YES`; `created_at | DateTime | NO | utcnow`; `updated_at | DateTime | NO | utcnow`. Unique: `(experience_id, tool_id)`. Check: `skill_level >= 1 AND skill_level <= 4`.

### 2.3 Operational Tables
15. **`schedules`** (`schedule.py`): `schedule_id | UUID | NO | - | PK`; `engineer_id | UUID | NO | - | FK(engineers, RESTRICT)`; `senior_engineer_id | UUID | YES | - | FK(engineers, SET NULL)`; `owner_id | UUID | YES | - | FK(users, SET NULL)`; `site_id | UUID | YES | - | FK(company_sites), idx`; `support_type | String(50) | NO`; `country | String(100) | NO`; `fab_city | String(100) | YES`; `fab_site | String(150) | YES`; `wafer_size | Integer | YES`; `shift_type | String(30) | NO | 'GENERAL_SHIFT'`; `start_date | Date | NO`; `end_date | Date | YES`; `travel_insurance_end_date | Date | YES`; `schedule_status | String(20) | YES`; `remarks | Text | YES`; `comment_status | String(30) | YES | "UNADDRESSED"`; `comment_adressal | Boolean | YES | None`; `created_at | DateTime | YES`; `updated_at | DateTime | YES`.
16. **`deployment_diary`** (`deployment_diary.py`): `id | UUID | NO | - | PK`; `engineer_id | UUID | NO | - | FK(engineers)`; `company_id | UUID | NO | - | FK(companies)`; `schedule_id | UUID | YES | - | FK(schedules, SET NULL)`; `entry_date | Date | NO`; `entry | Text | NO`; `created_at | DateTime | YES`; `updated_at | DateTime | YES`.
17. **`visa_details`** (`visa.py`): `visa_id | UUID | NO | - | PK`; `engineer_id | UUID | NO | - | FK(engineers, RESTRICT)`; `owner_id | UUID | YES | - | FK(users, SET NULL)`; `country | String(100) | NO`; `visa_type | String(100) | YES`; `applied_on | Date | YES`; `visa_start_date | Date | YES`; `visa_end_date | Date | YES`; `comments | Text | YES`; `comment_status | String(30) | YES | "UNADDRESSED"`; `created_at | DateTime | YES`; `updated_at | DateTime | YES`.
18. **`travel_arrangements`** (`travel.py`): `travel_id | UUID | NO | - | PK`; `schedule_id | UUID | NO | - | FK(schedules, RESTRICT)`; `owner_id | UUID | YES | - | FK(users, SET NULL)`; `booking_date | Date | YES`; `travel_date | Date | YES`; `purpose | String(100) | YES`; `comments | Text | YES`; `created_at | DateTime | YES`; `updated_at | DateTime | YES`.
19. **`performances`** (`performance.py`): `performance_id | UUID | NO | - | PK`; `schedule_id | UUID | NO` (**app-ref, no DB FK**); `owner_id | UUID | YES | - | FK(users, SET NULL)`; `actual_start_date | Date | YES`; `actual_end_date | Date | YES`; `escalation | Boolean | YES`; `escalation_reason | Text | YES`; `feedback | Text | YES`; `score | Numeric(3,1) | YES`; `attachment | Text | YES`; `created_at | DateTime | YES`; `updated_at | DateTime | YES`.
20. **`leaves`** (`leave.py`): `leave_id | UUID | NO | - | PK`; `engineer_id | UUID | NO` (**app-ref, no DB FK**); `owner_id | UUID | YES | - | FK(users, SET NULL)`; `leave_type | String(50) | YES`; `requested_date | Date | YES`; `requested_on | Date | YES`; `approval_status | String(30) | YES`; `created_at | DateTime | YES`; `updated_at | DateTime | YES`.
21. **`missed_schedules`** (`missed_schedule.py`): `missed_schedule_id | UUID | NO | - | PK`; `schedule_id | UUID | NO | - | FK(schedules, RESTRICT)`; `owner_id | UUID | YES | - | FK(users, SET NULL)`; `requested_start_date | Date | YES`; `requested_end_date | Date | YES`; `actual_start_date | Date | YES`; `actual_end_date | Date | YES`; `reason | Text | YES`; `evidence | Text | YES`; `delay_reason | Text | YES`; `delay_responsible | Text | YES`; `delay_comment | Text | YES`; `created_at | DateTime | YES`; `updated_at | DateTime | YES`.

### 2.4 Audit, Uploads & Workflow Requests
22. **`audit_logs`** (`audit_log.py`): `audit_id | UUID | NO | - | PK`; `user_id | UUID | NO` (**app-ref**); `company_id | UUID | YES` (**app-ref**); `action | String(50) | NO`; `entity_type | String(50) | NO`; `entity_id | UUID | YES` (**app-ref**); `description | Text | YES`; `old_values | JSON | YES`; `new_values | JSON | YES`; `ip_address | String(45) | YES`; `created_at | DateTime | YES | utcnow`.
23. **`bulk_uploads`** (`bulk_upload.py`): `upload_id | UUID | NO | uuid4 | PK`; `company_id | UUID | NO | - | FK(companies, RESTRICT)`; `uploaded_by | UUID | YES | - | FK(users, SET NULL)`; `file_name | String | NO`; `upload_type | String | NO`; `total_rows | Integer | NO | 0`; `valid_rows | Integer | NO | 0`; `error_rows | Integer | NO | 0`; `duplicate_rows | Integer | NO | 0`; `existing_rows | Integer | NO | 0`; `warning_rows | Integer | NO | 0`; `imported_rows | Integer | NO | 0`; `failed_rows | Integer | NO | 0`; `status | String | NO`; `report_file | Text | YES`; `created_at | DateTime | YES | utcnow`; `completed_at | DateTime | YES`.
24. **`delete_requests`** (`delete_request.py`): `request_id | UUID | NO | - | PK`; `requested_by | UUID | NO` (**app-ref**); `company_id | UUID | NO | - | FK(companies, RESTRICT)`; `entity_type | String(50) | NO`; `entity_id | UUID | NO` (**app-ref**); `reason | Text | NO`; `status | String(30) | NO | "PENDING"`; `reviewed_by | UUID | YES` (**app-ref**); `reviewed_at | DateTime | YES`; `review_comment | Text | YES`; `created_at | DateTime | YES | utcnow`.
25. **`engineer_deletion_requests`** (`engineer_deletion_request.py`): `request_id | UUID | NO | uuid4 | PK`; `engineer_id | UUID | YES | - | FK(engineers, SET NULL)`; `requested_by | UUID | NO | - | FK(users, RESTRICT)`; `company_id | UUID | NO | - | FK(companies, CASCADE)`; `reason | Text | YES`; `status | String(30) | NO | "PENDING"`; `reviewed_by | UUID | YES | - | FK(users, SET NULL)`; `reviewed_at | DateTime | YES`; `review_comment | Text | YES`; `created_at | DateTime | YES | utcnow`; `updated_at | DateTime | YES | utcnow`.
26. **`engineer_status_change_requests`** (`engineer_status_change_request.py`, *router unmounted*): `request_id | UUID | NO | uuid4 | PK`; `engineer_id | UUID | YES | - | FK(engineers, SET NULL)`; `requested_by | UUID | NO | - | FK(users, RESTRICT)`; `company_id | UUID | NO | - | FK(companies, RESTRICT)`; `current_status | String(30) | NO | "Active"`; `requested_status | String(30) | NO`; `reason | Text | YES`; `status | String(30) | NO | "PENDING"`; `reviewed_by | UUID | YES | - | FK(users, SET NULL)`; `reviewed_at | DateTime | YES`; `review_comment | Text | YES`; `created_at | DateTime | YES | utcnow`; `updated_at | DateTime | YES | utcnow`.
27. **`engineer_site_transfer_requests`** (`engineer_site_transfer_request.py`, *router unmounted*): `transfer_request_id | UUID | NO | uuid4 | PK`; `engineer_id | UUID | NO`; `company_id | UUID | NO | - | FK(companies, RESTRICT)`; `source_site_id | UUID | NO`; `destination_site_id | UUID | NO`; `requested_effective_date | Date | NO`; `requested_by | UUID | NO | - | FK(users, RESTRICT)`; `requested_at | DateTime | NO`; `status | String(20) | NO | "PENDING"`; `decided_by | UUID | YES | - | FK(users, RESTRICT)`; `decision_timestamp | DateTime | YES`; `decision_remarks | Text | YES`; `created_at | DateTime | YES | utcnow`; `updated_at | DateTime | YES | utcnow`. Composite FKs (all `RESTRICT`) to `engineers(company_id, engineer_id)` and `company_sites(company_id, site_id)`. Checks: `source_site_id <> destination_site_id`, `status IN ('PENDING','APPROVED','REJECTED','CANCELLED')`. Index `uq_transfer_requests_pending_engineer` (`engineer_id WHERE status='PENDING'`, **PostgreSQL partial unique**).
28. **`review_tasks`** (`review_task.py`): `task_id | UUID | NO | uuid4 | PK`; `company_id | UUID | NO | - | FK(companies, RESTRICT)`; `engineer_id | UUID | NO | - | FK(engineers, RESTRICT)`; `task_type | String(50) | NO`; `title | String(200) | NO`; `description | Text | YES`; `current_tier | String(50) | YES`; `proposed_tier | String(50) | YES`; `eligibility_details | Text | YES`; `status | String(30) | NO | "PENDING"`; `reviewed_by | UUID | YES | - | FK(users, SET NULL)`; `review_notes | Text | YES`; `reviewed_at | DateTime | YES`; `created_at | DateTime | NO | utcnow`; `updated_at | DateTime | NO | utcnow`.

### 2.5 PostgreSQL → MySQL / MariaDB Migration Rules
- **UUIDs:** Use `CHAR(36)` across all 28 tables (easiest for PHP/WP REST JSON parity) with matching indexes.
- **Partial unique indexes:**
  - `uq_users_username_lower` → generated stored column `username_lower VARCHAR(100) AS (LOWER(username)) STORED` + `UNIQUE (username_lower)` (NULLs do not collide in MySQL).
  - `uq_transfer_requests_pending_engineer` → generated column `pending_engineer_id CHAR(36) AS (IF(status='PENDING', engineer_id, NULL)) STORED` + `UNIQUE (pending_engineer_id)`.
- **`regexp_replace` numeric experience sorting (`engineer_service.py`):** Store normalized `DECIMAL(5,2)` columns (`industry_exp_years`, `customer_exp_years`) updated on write for fast, portable MySQL/MariaDB sorting.
- **JSON (`audit_logs`):** `JSON` (MySQL 8) or `LONGTEXT` (MariaDB compatibility) with `json_encode`/`json_decode`.
- **Missing DB FKs:** `audit_logs`, `delete_requests`, `leaves.engineer_id`, `performances.schedule_id`, `skills.engineer_id`, `vishay_skill_matrix`, and `engineers.company_id` rely on app-level enforcement; audit for orphan rows before optionally adding FKs.
- **Do NOT rely on `dbDelta()` alone:** Use versioned SQL migration scripts tracked in a `gfo_schema_version` WP option / table so composite FKs, `CHECK` constraints, and `ON DELETE RESTRICT` rules are preserved accurately.

---

## 3. Complete API Contract Reference (All 29 Mounted Routers under `/api`)

*(Plus `GET /` root health message. Unmounted routers: `engineer_site_transfer_requests.py`, `engineer_status_change_requests.py`.)*

| Router File | Method & Full Path | Handler | Auth / RBAC | Key Params / Body | Tables |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `health.py` | `GET /api/health` | `get_health` | Public | — | — |
| `health.py` | `GET /api/health/database` | `get_db_health` | Public | — | `SELECT 1` |
| `auth.py` | `POST /api/auth/login` | `login` | Public | `UserLoginRequest` | `users`, `user_companies`, `companies`, `audit_logs` |
| `auth.py` | `GET /api/auth/me` | `get_me` | Bearer | — | `users`, `user_companies`, `companies` |
| `auth.py` | `POST /api/auth/logout` | `logout` | Bearer | — | `audit_logs` |
| `auth.py` | `POST /api/auth/refresh` | `refresh` | Bearer | — | `users` |
| `users.py` | `GET/PUT /api/users/me` | `get/update_current_user_profile` | Bearer | `UserProfileUpdateRequest` | `users`, `user_companies`, `companies`, `audit_logs` |
| `users.py` | `GET/POST /api/users`, `PUT/DELETE /api/users/{target_user_id}` | `get_all_users`, `create_new_user`, `update_user_details`, `delete_user_account` | `is_main_admin` | `UserCreateRequest`, `target_user_id` | `users`, `user_companies`, `bulk_uploads`, `schedules`, `visa_details` |
| `admin.py` | `GET /api/admin/overview`, `/audit-logs`, `GET/POST /users`, `PUT /users/{user_id}`, `POST /engineers/export-credentials` | `get_admin_overview`, `get_audit_logs`, `list/create/update_user`, `export_engineer_credentials` | `is_main_admin` (`audit-logs`: `enforce_company_isolation`) | filters, pagination, `engineer_ids` | `companies`, `users`, `engineers`, `schedules`, `audit_logs` |
| `companies.py` | `GET/POST /api/companies`, `PUT/DELETE /api/companies/{company_id}` | `read/create/update/delete_company` | `is_main_admin` for writes | `include_inactive`, `CompanyCreate/Update` | `companies`, `user_companies` |
| `company_theme.py` | `GET/PUT /api/company-theme` | `get/update_company_theme` | `is_main_admin` for `PUT` (`400` on `all-data`) | `company_id`, `CompanyThemeUpdate` | `companies`, `company_theme_settings`, `audit_logs` |
| `settings.py` | `GET /api/settings`, `GET /company/{company_id}`, `PUT /api/settings` | `get_current_user_company_settings`, `get_company_settings_by_id`, `update_settings` | `check_settings_admin` for `PUT` | `company_id`, `CompanySettingsUpdateRequest` | `companies`, `company_settings`, `audit_logs` |
| `sites.py` | `GET /api/sites`, `/me`, `/access`, `/access/eligible-users`, `/{site_id}/capabilities`, `POST/PUT/DELETE /api/sites/access[/{access_id}]` | `list_sites`, `list_my_sites`, `list_site_access`, `grant/change/revoke_site_access` | Service-scoped (`WRITE` + admin role for mutations) | `site_id`, `access_id`, `UserSiteAccessCreate/Update` | `company_sites`, `user_site_access`, `fab_wafer_capabilities`, `users` |
| `engineers.py` | `POST /api/engineers/match`, `GET /options`, `GET/POST ""`, `GET/PUT/DELETE /{id}`, `/{id}/report`, `POST/GET /{id}/photo`, `POST /{id}/training-complete`, sub-resources `/{id}/skills|schedules|visa|leaves|travel|performance|missed-schedules|reports/summary` | `match_engineers_endpoint`, `read_engineers`, `create/update/delete_engineer`, etc. | `enforce_company_isolation`, `enforce_write/delete_permission`, site access | `sort_by`, `sort_order`, `page`, `page_size`, `tool_modules`, `tool_names`, `consumer/customer_min/max`, `industry_min/max`, `countries`, `fabs`, `primary_site_id` | `engineers`, `skills`, `vishay_skill_matrix`, `schedules`, `visa_details`, `travel_arrangements`, `performances`, `leaves`, `missed_schedules`, `company_sites`, `fab_wafer_capabilities`, `audit_logs` |
| `engineer_me.py` | `GET/PATCH /api/engineer/me[/profile]`, `GET/POST/PUT/DELETE /skills[/{id}]`, `GET /schedules[/current|/next]`, `PATCH /schedules/{id}/comments`, `GET /visa`, `PATCH /visa/{id}/comments`, `GET /performance`, `GET /reports/summary`, `GET/POST /leaves` | Self-service handlers | `is_engineer_user` / own record | `ContactUpdatePayload`, `SkillCreate/Update`, `LeaveCreate` | `engineers`, `users`, `schedules`, `skills`, `visa_details`, `performances`, `leaves` |
| `schedules.py` | `GET ""`, `GET /{id}`, `PUT/DELETE /{id}`, `GET/POST /{id}/travel`, `/performance`, `/missed-schedules` *(missing `enforce_write_permission`)*, `POST|PUT|PATCH /{id}/mark-addressed`, `PATCH|PUT /{id}/comments/status`, `GET /{id}/readiness` | `read_schedules`, `read_schedule_by_id`, `update/delete_existing_schedule`, etc. | `get_schedule_and_verify`, `enforce_write/delete_permission` | `company_id`, `engineer_id`, `site_id`, `schedule_status`, `comment_adressal`, `page`, `page_size` | `schedules`, `engineers`, `travel_arrangements`, `performances`, `missed_schedules`, `visa_details`, `skills`, `company_sites`, `fab_wafer_capabilities` |
| `skills.py` | `GET ""`, `PUT/DELETE /{skill_id}` | `read/update/delete_skill` | `enforce_company_isolation`, RBAC | `engineer_id`, `search`, `category` | `skills`, `vishay_skill_matrix`, `engineers`, `audit_logs` |
| `visa.py` | `GET ""`, `PUT/DELETE /{visa_id}`, `PATCH /{visa_id}/comments/status` | `read/update/delete_visa`, `update_visa_comment_status` | `enforce_company_isolation`, RBAC | `engineer_id`, `comment_status` | `visa_details`, `engineers`, `audit_logs` |
| `travel.py` | `GET ""`, `PUT/DELETE /{travel_id}` | `read/update/delete_travel` | `enforce_company_isolation`, RBAC | `schedule_id`, `engineer_id` | `travel_arrangements`, `schedules`, `engineers`, `audit_logs` |
| `performance.py` | `GET/POST ""`, `PUT/DELETE /{performance_id}` | `read/create/update/delete_performance` | `enforce_company_isolation`, RBAC | `schedule_id`, `engineer_id`, `escalation` | `performances`, `schedules`, `engineers`, `audit_logs` |
| `leave.py` | `GET ""`, `PUT/DELETE /{leave_id}` | `read/update/delete_leave` | `enforce_company_isolation`, RBAC | `engineer_id`, `status` | `leaves`, `engineers`, `audit_logs` |
| `pto.py` | `GET /api/pto` | `read_derived_pto` | `enforce_company_isolation`, Vishay site scope | `company_id`, `site_id` | `schedules`, `engineers`, `leaves` |
| `missed_schedule.py` | `GET ""`, `PUT/DELETE /{missed_schedule_id}` | `read/update/delete_missed_schedule` | `enforce_company_isolation`, RBAC | `schedule_id`, `engineer_id` | `missed_schedules`, `schedules`, `engineers`, `audit_logs` |
| `deployment_diary.py` | `GET/POST ""`, `GET/PUT/DELETE /{diary_id}` | `read/create/update/delete_deployment_diary` | `enforce_company_isolation`, site access, engineer self-only | `engineer_id`, `schedule_id`, `entry_date`, `start_date`, `end_date` | `deployment_diary`, `engineers`, `schedules`, `audit_logs` |
| `ion_skills.py` | `GET /tools`, `GET/POST/PUT/DELETE /experiences[/{id}]`, `DELETE /assessments/{id}`, `GET /engineers/{id}/current-summary|history`, `GET /summary` | `ion_skills` handlers | `enforce_company_isolation(ION_COMPANY_ID)` | `tool_id`, `skill_level`, `min_skill_level`, `where_location` | `ion_skill_tools`, `ion_skill_experiences`, `ion_skill_assessments`, `engineers` |
| `dashboard.py` | `GET /api/dashboard` | `get_dashboard` | `enforce_company_isolation`, site scope | `company_id`, `company_ids`, `site_id` | `engineers`, `schedules`, `visa_details`, `travel_arrangements`, `company_sites` |
| `operational.py` | `GET /api/dashboard/operational-alerts`, `/engineers/{id}/operational-alerts`, `/schedules/{id}/operational-alerts` | `read_*_operational_alerts` | `enforce_company_isolation`, site scope | `company_id`, `engineer_id`, `schedule_id` | `engineers`, `schedules`, `visa_details`, `travel_arrangements`, `performances`, `leaves`, `missed_schedules`, `engineer_deletion_requests` |
| `reports.py` | `GET /api/reports/summary`, `/category/{category_name}`, `/export/csv`, `/feedback`, `/escalations`, `/deployments-by-country` | `read_*`, `export_report_csv` | `check_not_engineer`, `enforce_company_isolation`, site scope | `category`, `company_id`, `start_date`, `end_date`, `site_id` | All operational tables |
| `upload.py` | `POST /api/upload`, `GET /download-report/{report_name}`, `GET /history[/{upload_id}]` | `bulk_upload`, `download_report`, `get_upload_history/detail` | `enforce_write_permission`, Vishay `WRITE` site preflight | multipart `file`, `module_id`, `X-Company-ID` | `bulk_uploads` + target entity tables |
| `delete_requests.py` | `POST/GET ""`, `POST /{id}/approve|reject` | `create/list/approve/reject_delete_request` | `Ops Executive` creates; `Main Admin`/`Manager` reviews | `company_id`, `status` | `delete_requests`, target entity, `audit_logs` |
| `engineer_deletion_requests.py` | `POST/GET ""`, `POST /{id}/approve|reject` | `request/list/approve/reject_deletion_request` | `enforce_write_permission`; `Main Admin`/`Manager` reviews | `company_id`, `status` | `engineer_deletion_requests`, `engineers`, `audit_logs` |
| `tier_progression.py` | `GET /tasks`, `POST /tasks/{task_id}/review` | `get/review_tier_progression_task` | `require_manager_or_admin` for review | `company_id`, `status` | `review_tasks`, `engineers`, `users` |
| `weekly_review.py` | `GET /api/weekly-review` | `get_weekly_review` | `enforce_company_isolation`, site scope | `company_id`, `review_date` | `schedules`, `performances`, `travel_arrangements`, `visa_details`, `review_tasks`, `engineers` |
| `client.py` | `GET /overview`, `/companies[/{id}]`, `/workforce`, `/expertise`, `/deployments`, `/geography` | `get_client_*` | Service-scoped | `company_id`, `company_ids` | `companies`, `engineers`, `schedules`, `skills`, `ion_skill_*` |

---

## 4. Detailed Business Logic Specifications

1. **Engineer Matching (`backend/app/services/engineer_matching.py`, `match_engineers`):**
   - Hard filter excludes engineers with any overlapping `Schedule` (`start_date <= req.end_date` and (`end_date >= req.start_date` or `end_date IS NULL`)).
   - **0–100 Score:** Tool competency up to **40** (`EXACT_VARIANT/PRODUCT` = 40, `FAMILY` = 20/40, `PROCESS` = 10/40, `AMBIGUOUS` = 15) + Availability **30** + Visa validity covering deployment **15** + Country/location experience **10** + Customer/site experience **5**. Sorted by `-score`, `match_level_priority`, `engineer_name`.
2. **Schedule Readiness (`backend/app/services/readiness_service.py`, `validate_schedule_readiness_and_mobility`):**
   - Checks 5 dimensions: (1) Visa (`missing`/`expired` = blocker; expires mid-deployment = warning), (2) Travel (missing `<=7d` = blocker; `>7d` = warning), (3) Engineer status (`Training` = warning; `Resigned/Terminated` = blocker), (4) Skills (`no skills` = warning), (5) Leave/PTO overlap (approved = blocker; pending = warning).
   - `complete_engineer_training_workflow()` marks `Skill.ready_for_primary_role = True`, optionally completes schedule, transitions engineer `Training → Active`, and logs `TRAINING_COMPLETED`.
3. **Operational Alerts (`backend/app/services/operational_service.py`):**
   - 10 rule categories respecting `company_settings` toggles, sorted by priority (`P1` Critical → `P4` Routine): (1) Schedule/Leave overlap, (2) Schedule/Schedule overlap (excl. PTO), (3) Visa missing/expired/expiring (`<=14d` `P2`, `<=visa_expiration_days` `P3`)/shorter than schedule, (4) Travel missing (`<=3d` `P1`, `<=7d` `P2`, `<=30d` `P3`) + departing `0..7d`, (5) Performance missing/escalation without reason/empty feedback+score, (6) Missed schedules, (7) Engineers with no skills, (8) Concurrent pending PTO in same country (`PTO_ALERT_THRESHOLD = 2`), (9) Pending `EngineerDeletionRequest`, (10) Unaddressed schedule remarks (`>=3d` `P2`, `<3d` `P3`) & visa comments.
4. **Dashboard KPIs (`backend/app/services/dashboard_service.py`, `get_dashboard_metrics`):**
   - `active_projects_count`, `distinct_fabs_count`, and `engineers_on_fabs_count` all exclude PTO schedules (`pto`, `loa`, `leave`, `time off`). Fab key resolves `fab_site` → `site_id` → `fab_city`, ignoring placeholders (`n/a`, `na`, `none`, `-`, `tbd`, `unknown`, `null`).
5. **Derived Post-Deployment PTO (`backend/app/services/pto_service.py`):**
   - Dynamically computed from non-cancelled, non-PTO `Schedule` rows where `end_date <= today`. Completion date = `add_calendar_month(end_date)`. Status is `ACTIVE` (with `remaining_days`) or `COMPLETED`.
6. **Vishay Site Access (`backend/app/services/site_access_service.py`):**
   - Inspection requires `Main Admin`, `Manager`, `Fab Manager`, or `Ops Executive` with `WRITE` access. Management (grant/update/revoke) requires `WRITE` access plus role in `Main Admin`/`Global Admin`/`Manager`/`Company Admin`. `Client`/`Viewer` may only receive `READ`. Duplicate `(user_id, site_id)` returns `409`. Revocation is a hard delete.
7. **Reports & CSV Export (`backend/app/services/report_service.py`):**
   - Blocks engineers. Supports categories: `workforce`/`engineers`, `schedules`, `skills`, `visa`, `leave`, `travel`, `performance`, `missed-schedules`, `operational`/`exceptions`. Exports `text/csv`.

---

## 5. Excel Bulk Upload Specification (`routers/upload.py`, `bulk_upload_service.py`)

- **Format:** **`.xlsx` only** (parsed with `openpyxl.load_workbook(io.BytesIO(...))`; CSV docstring is outdated — no CSV parser exists). **No** max file size check in backend code.
- **Module Aliases (`MODULE_ALIAS_MAP`) & Sheet Names:**
  - `engineers` / `up-engineers` → sheets `("engineer", "engineers", "roster")` — mandatory: `Engineer Name`, `Orbit ID`
  - `skills` / `up-skills` → sheets `("skill matrix", "skills", "skill")` (routes Vishay companies to `process_vishay_skill_matrix_upload`) — mandatory: `Orbit ID`
  - `schedules` / `up-schedule` → sheets `("schedule", "schedules")` — mandatory: `Orbit ID`, `Support Type`, `Country`, `Start Date`
  - `visas` / `up-visa` → sheets `("visa", "visas", "visa details", "visa matrix")` — mandatory: `Orbit ID`, `Country`
  - `travel` / `up-travel` → sheets `("travel", "travels", "travel details", "travel arrangements", "travel itinerary")` — mandatory: `Orbit ID`
  - `performance` / `up-performance` → sheets `("performance", "performances", "performance details", "performance evaluations", "evaluations")` — mandatory: `Schedule ID`, `Score` (+ `Escalation Reason` if `escalation` true)
  - `leaves` / `up-leave` → sheets `("leave", "leaves", "leave details", "leave records", "absences")` — mandatory: `Orbit ID`, `Requested Date`
- **Parsing Rules:**
  - `parse_date`: `datetime`/`date`, Excel serial numbers, and `%m/%d/%Y`, `%Y-%m-%d`, `%Y/%m/%d`, `%d/%m/%Y`.
  - `fix_date_order`: if `end_date < start_date`, tries swapping month/day to fix DD/MM vs MM/DD mismatches.
  - `parse_boolean`: `yes/y/true/t/1` vs `no/n/false/f/0`.
- **Upsert Semantics:** Strict PK-based split! If a PK UUID column is present, updates existing record after verifying tenant ownership (rejects missing PK). No PK = **insert-only** (does not upsert by `orbit_id`).
- **Vishay Preflight:** `validate_vishay_upload_rows` validates `engineer_id`/`orbit_id`, `schedule_id`, and `site_id` against authorized `WRITE` sites **before** creating the `bulk_uploads` row.
- **Reports:** Writes `validation_report_{uuid}.xlsx` to `backend/app/temp_reports/` with a `.owner.json` sidecar (`REPORT_MAX_AGE = 24h`). `GET /api/upload/download-report/{report_name}` validates basename, owner/admin, company isolation, and Vishay site intersection.

---

## 6. Authentication & RBAC Matrix (`backend/app/services/auth_service.py`)

| Role Constant (incl. legacy aliases) | Direct Write | Direct Delete | Company Scope | Vishay Site Scope | Admin / Settings |
| :--- | :---: | :---: | :--- | :--- | :--- |
| `Main Admin` / `Global Admin` | Yes | Yes | All active companies + `all-data` | All active Vishay sites | Full (`/users`, `/audit`, theme, settings) |
| `Manager` / `Company Admin` | Yes | Yes | Assigned (`user_companies`) | All active Vishay sites in assigned | `/settings`, `/upload`, `/site-access`, `/delete-requests` |
| `Ops Executive` / `Resource Manager` | Yes | No (Delete Request) | Assigned | `user_site_access` (`READ`/`WRITE`) | No |
| `Fab Manager` | Yes | No | Assigned | `user_site_access` (`READ`/`WRITE`) | Site access inspector only |
| `Field Engineer` / `Engineer` | Self-service only | Own diary/skills only | Own company | `user_site_access` | `/engineer/dashboard`, `/engineer/profile`, `/schedule/:id` |
| `Viewer` | No | No | Assigned | All active Vishay sites (`READ`) | No (no Alerts) |
| `Client` / `CLIENT` | No | No | Assigned | All active Vishay sites (`READ`) | `/client` portal only |

### Confirmed Security Issues
1. **High — Missing write check (`backend/app/routers/schedules.py`):** `POST /api/schedules/{schedule_id}/missed-schedules` omits `enforce_write_permission(current_user)`.
2. **High — Permissive CORS on 500 (`backend/app/main.py`):** `global_exception_handler` reflects `request.headers.get("origin") or "*"` with `Access-Control-Allow-Credentials: true`.
3. **Medium — Stateless logout:** `POST /api/auth/logout` does not revoke the 24-hour HS256 JWT.
4. **Low — `DELETE /api/users/{target_user_id}`** checks legacy table `general_delete_requests` (verify/remove during migration).

---

## 7. Recommended WordPress Custom Plugin Architecture

```text
wp-content/plugins/gfo-core/
├── gfo-core.php                       # Bootstrap, activation hook, REST registration
├── includes/
│   ├── class-gfo-migrations.php       # Versioned SQL migrations (InnoDB FKs, CHECKs, generated columns)
│   ├── class-gfo-auth.php             # WP auth / JWT bearer, capability & tenant/site middleware
│   ├── class-gfo-audit.php            # audit_logs writer
│   ├── class-gfo-response.php         # Standardized JSON + CORS + safe error handler
│   └── modules/
│       ├── class-gfo-companies.php    # companies, company_settings, company_theme_settings
│       ├── class-gfo-sites.php        # company_sites, fab_wafer_capabilities, user_site_access
│       ├── class-gfo-engineers.php    # CRUD, server-side numeric sorting, match_engineers
│       ├── class-gfo-schedules.php    # CRUD, GET /{id}, readiness, comment status
│       ├── class-gfo-diary.php        # deployment_diary (linked to schedules)
│       ├── class-gfo-mobility.php     # visa_details, travel_arrangements, leaves, derived PTO
│       ├── class-gfo-skills.php       # skills, vishay_skill_matrix, ion_skill_*
│       ├── class-gfo-performance.php  # performances, missed_schedules, review_tasks
│       ├── class-gfo-alerts.php       # 10 deterministic alert rules + dashboard KPIs
│       ├── class-gfo-reports.php      # Summaries & fputcsv exports
│       ├── class-gfo-uploads.php      # Chunked PhpSpreadsheet .xlsx importer + 24h reports
│       └── class-gfo-requests.php     # delete_requests, engineer_deletion_requests
└── composer.json                      # phpoffice/phpspreadsheet, firebase/php-jwt (optional)
```

---

## 8. Shared Hosting Deployment Requirements

| Resource | Minimum / Target | Classification |
| :--- | :--- | :--- |
| **PHP** | `8.1+` (recommended `8.2` or `8.3`) | Recommended target |
| **MySQL / MariaDB** | MySQL `8.0.16+` or MariaDB `10.6+` (for `CHECK`, `JSON`, generated columns) | Actual requirement for schema parity |
| **PHP Extensions** | `pdo_mysql`/`mysqli`, `mbstring`, `json`, `zip`, `xml`, `gd`, `curl` (if SharePoint used) | Actual requirement (`zip`/`xml` for PhpSpreadsheet) |
| **Memory Limit** | `256M` (min `128M` for small `.xlsx` files) | Recommended target |
| **Upload / Execution** | `upload_max_filesize=20M`, `post_max_size=25M`, `max_execution_time=60` | Recommended target (use chunked uploads for large sheets) |
| **Cron** | cPanel cron every 5–15 min (only if scheduled alerts/report cleanup added) | Optional; report cleanup (24h TTL) needs cron |
| **SSL / HTTPS** | Required for Bearer JWT & `X-Company-ID` headers | Mandatory |
| **Outbound HTTPS** | Required only if keeping Microsoft Graph / SharePoint photo uploads | Optional (not needed with WP Media Library) |

---

## 9. Migration Acceptance Criteria Checklist
- [ ] All 28 MySQL tables created via versioned migration script with preserved UUIDs (`CHAR(36)`), generated unique columns replacing PostgreSQL partial indexes, and verified row counts.
- [ ] All 7 role behaviors + legacy aliases verified (`Main Admin`/`Global Admin`, `Manager`/`Company Admin`, `Ops Executive`/`Resource Manager`, `Fab Manager`, `Field Engineer`/`Engineer`, `Viewer`, `Client`/`CLIENT`).
- [ ] Tenant isolation (`X-Company-ID` + `user_companies`) and Vishay site scoping (`user_site_access` `READ`/`WRITE`) pass negative `403` tests.
- [ ] `GET /api/engineers` sorts across **all** engineers before pagination (numeric `industry_experience` & `customer_experience`).
- [ ] `GET /api/dashboard` returns accurate `distinct_fabs_count` and `engineers_on_fabs_count` (excluding PTO and placeholders).
- [ ] `POST /api/engineers/match` reproduces the 0–100 deterministic scoring and overlap hard-filter.
- [ ] `GET /api/schedules/{id}` and `/schedule/:id` work for both Engineers and Non-Engineers, with bidirectional `DeploymentDiary` creation and viewing.
- [ ] **Shift Type / General Shift** shown only for **Vishay**; **Assigned Senior Engineer** hidden everywhere; **Comment Status** removed from Engineer Profile schedules.
- [ ] All 10 `operational_service` alert rules and 5 `readiness_service` dimensions match baseline outputs.
- [ ] `.xlsx` bulk upload reproduces strict PK update-vs-insert semantics, date-swap autocorrect, Vishay preflight checks, and downloadable 24h validation report.
- [ ] Confirmed security gaps fixed (`POST /schedules/{id}/missed-schedules` write check, strict CORS on 500s, token expiry/revocation policy).
- [ ] Master All Data (`all-data`) theme remains isolated in `localStorage` and never mutates DB rows.

---

## 10. Training & Development Module (Shift Training Assessment — Added `f7_training_development`)
- **Backend Models (`backend/app/models/training.py`) & Migration (`f7_training_development.py`):**
  - `training_programs` (shared or company-scoped)
  - `engineer_training_records` (`NOT_STARTED`, `SCHEDULED`, `IN_PROGRESS`, `COMPLETED`, `ON_HOLD`; includes `laptop_issue_date`)
  - `training_sessions` (`PRE_LAPTOP` / `POST_LAPTOP` stages)
  - `training_assessments` (`DRAFT`, `SUBMITTED`, `RETURNED`, `APPROVED`; `total_score` 0–70, `rag_classification` `GREEN`/`AMBER`/`RED`, `analysis_by_engineer`, `return_reason`, `revision_number`)
  - `training_assessment_scores` (7 fixed keys: `SAFETY`, `LEARNING_ATTITUDE`, `OWNERSHIP`, `BEHAVIOUR`, `CONFIDENCE`, `MINDSET`, `COMMUNICATION`; unique per assessment, check `0..10`)
  - `training_assessment_history` (immutable revision & action log)
- **Scoring & RAG Bands (Backend-Authoritative in `training_service.py`):** `GREEN` = `62–70`, `AMBER` = `55–61`, `RED` = `0–54` (including `<47`). Frontend cannot override total or RAG.
- **API Routes (`backend/app/routers/training.py`, mounted at `/api/training`):** `/programs`, `/overview`, `/records[/{id}]`, `/records/{id}/complete`, `/records/{id}/sessions`, `/sessions/{id}`, `/assessments[/{id}]`, `/assessments/{id}/submit|approve|return|history`, `/assessments/export/csv`, `/engineers/{engineer_id}`.
- **Frontend Pages & Routes:** `/training` (`TrainingOverviewPage`), `/training/assessments` (`TrainingAssessmentsPage`), `/training/records/new` & `/:id` (`TrainingRecordFormPage`), `/training/assessments/new` & `/:id/edit` (`TrainingAssessmentFormPage`), `/training/assessments/:id` (`TrainingAssessmentDetailPage`), plus management-only **Training & Assessment** tab on `EngineerProfilePage` (`EngineerTrainingTab`).
- **RBAC:** Management-only — `Engineer`/`Field Engineer`, `Client`, and `Viewer` receive `403`. `Ops Executive`/`Resource Manager`/`Trainer`/`Fab Manager` can create/edit/submit; only `Main Admin`/`Global Admin`/`Manager`/`Company Admin` can approve/return (with mandatory return reason).
- **MySQL Migration Note:** Convert UUID PKs/FKs to `CHAR(36)`, `JSON` (`previous_values`/`new_values`) to `JSON`/`LONGTEXT`, and preserve `CHECK` constraints (MySQL 8.0.16+/MariaDB 10.6+).

