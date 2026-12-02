# Part B4B — Fresh-RDS F0 Schema Decision Register

Status: source-reconciled decision register. This document does not create or
approve F0. “Verified fact” means present in repository source; “recommendation”
is proposed design only; “approval required” means the choice changes product
behavior, authorization, compatibility, retention, or existing data.

## Executive summary

The fresh-RDS Alembic infrastructure is ready for static F0 development, but
F0 is not implementation-ready. B4B-01 through B4B-07 policy decisions,
including all 49 relationship deletion policies, have approved user decisions
recorded in this register. Recording those decisions does not authorize
database implementation. B4B-07 remains open for source reconciliation and
implementation readiness.

The remaining B4B-07 blockers are source inconsistencies, model/action
conflicts, nullability alignment, orphan and integrity preflight, deletion and
retention review, and separate authorization of implementation changes. The
repository does not contain a trustworthy live-schema baseline, so no applied
migration state, row distribution, duplicate, or orphan count is inferred here.

F0 should remain structural and data-preserving. Role normalization,
membership backfill, settings seeding, schedule-comment backfill, username
normalization, and level conversion should be separate explicitly approved
data revisions, not hidden inside table creation.

## Reports and evidence limits

The requested `docs/database/part_b2_schema_reconciliation.md` and
`docs/database/part_b2_database_baseline_reconciliation.md` files are not
present. The available reports are:

- `docs/database/part_b2_1_schema_decision_preparation.md`;
- `docs/database/part_b3_fresh_rds_alembic_architecture.md`;
- `docs/database/part_b3_1_final_migration_architecture.md`;
- `docs/database/part_b4a_6_empty_target_scope_contract.md`.

B2.1 states that no live database has been contacted and that applied migration
state is unknown. This register preserves that boundary.

## Current schema baseline from source

`backend/app/models/__init__.py` registers the model set. The current source
contains these table groups:

| Group | Tables | Evidence |
|---|---|---|
| Identity/tenancy | `companies`, `users`, `user_companies` | `backend/app/models/company.py:Company`, `user.py:User`, `user_company.py:UserCompany` |
| Operations | `engineers`, `schedules`, `skills`, `visa_details`, `leaves`, `travel_arrangements`, `performances`, `missed_schedules` | corresponding files under `backend/app/models/` |
| Settings/audit/upload | `company_settings`, `company_theme_settings`, `audit_logs`, `delete_requests`, `bulk_uploads` | corresponding model files |
| Workflows | `review_tasks`, `engineer_deletion_requests`, `engineer_status_change_requests` | model files; weekly-review/tier services |
| ION/deployment | `ion_skill_tools`, `ion_skill_experiences`, `ion_skill_assessments`, `deployment_diary` | `ion_skill.py`, `deployment_diary.py` |

The models are not a verified database baseline. Several relationships are
application-enforced only, and Python defaults are not database defaults.

Historical evidence is in:

- `backend/alembic/versions/0001_add_engineer_account_fields.py:upgrade`;
- `backend/app/migrate_portal.py:migrate`;
- `backend/app/migrate_fk_ondelete.py:fix_fk_constraints`;
- `backend/app/migrate_settings.py:run_migration`;
- `backend/app/migrate_v2.py:run_migrations`;
- `backend/app/migrate_v2_multitenant.py:migrate_multitenant`;
- `backend/app/migrate_review_tasks.py:run_migrations`.

These scripts are historical evidence only and must not be replayed
automatically.

## Decision register

| ID | Decision | Recommendation | Approval required | Blocks F0? |
|---|---|---|---|---|
| B4B-01 | Username nullability, normalization, uniqueness | **APPROVED — nullable usernames, lowercase normalization, and case-insensitive uniqueness using a partial unique index on lower(username). Existing data normalization and collision resolution require a separate approved migration.** | Approved | Yes for the approved index/data revision; no for an unindexed nullable structural column |
| B4B-02 | Engineer level length/vocabulary | **APPROVED — `VARCHAR(100)`, nullable, free-form values; preserve existing values exactly and keep tier progression evaluation disabled.** | Approved | No for the approved fresh-RDS structural definition; separate model alignment remains required |
| B4B-03 | Audit JSON versus JSONB | **APPROVED — `audit_logs.old_values` and `audit_logs.new_values` use PostgreSQL `JSON`, matching the current SQLAlchemy model; no JSONB-specific indexes or structural-query requirements are approved.** | Approved | No for the approved JSON definition; yes for any future JSONB conversion |
| B4B-04 | Roles and aliases | **APPROVED — preserve the canonical roles and all recognized legacy aliases; make no role normalization, rewrite, backfill, enum, or new CHECK constraint in F0.** | Approved | No for the compatibility-preserving structure; yes for any future role rewrite or constraint |
| B4B-05 | Primary company versus memberships | **APPROVED — retain users.company_id as primary/default compatibility field and user_companies as the multi-company authorization membership set. Memberships may exist without a primary company.** | Approved direction; source inconsistencies remain | Yes for consistency fixes, not for the approved structure |
| B4B-06 | Initial staging scope | **APPROVED DIRECTION — complete current ORMP staging scope, subject to technical feasibility and documented feature limitations.** | Scope direction approved; implementation blockers remain | Yes |
| B4B-07 | FKs and deletion | **OPEN — 49 relationship policies have approved user decisions; source reconciliation, preflight, model alignment, and implementation authorization remain outstanding.** | Implementation approval required | Yes for every new or changed FK/`ON DELETE` action |
| B4B-08 | Review/skill/upload integrity | Preserve existing checks; separately approve ownership and workflow checks | Yes | Yes for additions |
| B4B-09 | Theme/status/delay vocabularies | No database checks until vocabulary approval and baseline validation | Yes | Yes for checks |
| B4B-10 | Time/default/UUID policy | Preserve current naive UTC/Python-default behavior unless changed by approval | Yes | Yes for changes |
| B4B-11 | Integrity/performance indexes | F0 only PK/unique/FK-support indexes; defer query indexes | Release approval | Only related integrity constraints |
| B4B-12 | Data migrations/backfills | Separate preflighted approved revisions; no hidden F0 DML | Yes | Yes for included DML |

## Detailed decision analysis

### B4B-01 — Username nullability, normalization, case sensitivity, uniqueness

**Behavior affected:** `users.username` nullability, stored casing, collision
rules, and its unique index.

**Verified facts:** `backend/app/models/user.py:User` declares nullable
`String(100)`, `unique=True`, `index=True`. The unchanged legacy revision
`0001_add_engineer_account_fields.py:upgrade` adds nullable `VARCHAR(100)` and
regular unique `ix_users_username`. `backend/app/migrate_review_tasks.py:run_migrations`
adds a different partial unique index. `backend/app/services/user_service.py:normalize_name_for_username`
lowercases names, removes apostrophes, replaces non-alphanumeric runs with
periods, and falls back to `user`; `generate_unique_username` checks
`func.lower(User.username)`. Supplied values are trimmed but retain case in
`create_user_account`. `backend/app/routers/auth.py:login` uses email, not
username.

**Options/conflict:** preserve mixed behavior; lower-case stored values with a
partial unique index on `lower(username)`; or require and normalize every
username.

**Recommendation:** choose nullable usernames, lower-case generated/supplied
values, and a partial case-folded unique index after preflighting duplicates,
overlength values, and normalization collisions. Do not rewrite rows in F0.

**Implications:** improves uniqueness but changes supplied casing and may create
collisions. It does not change email login. Approval is required.

**Approval question:** Should usernames be nullable, stored lower-case, and
unique by `lower(username)` only when non-null, with collisions repaired by a
separate data revision? **F0 blocker:** yes for the final index; no if deferred.

### B4B-02 — Engineer level length and allowed values

**Behavior affected:** tier labels stored in `engineers.level`.

**Verified facts:** `backend/app/models/engineer.py:Engineer.level` is nullable
`String(20)`. `backend/app/schemas/engineer.py:EngineerCreate` and `EngineerUpdate`
accept a free-form nullable string. `backend/app/migrate_review_tasks.py:run_migrations`
widens the column to `VARCHAR(100)`. `backend/app/services/tier_progression_service.py`
defines labels including `Level 4 - Master Technical Lead` and can write a
proposed tier; its evaluation flag is currently false.

**Options:** retain 20 and restrict labels; widen to 100 and preserve free-form
legacy values; or introduce a reviewed level reference/enum.

**Approved recommendation:** use nullable `VARCHAR(100)` with free-form values.
Preserve existing values exactly, without normalization, rewriting, truncation,
or conversion. Do not introduce a closed enum or database `CHECK` constraint.

**Implications:** widening preserves data; narrowing/enum conversion can reject
or truncate values and affect tier workflows. **Approval question:** Is
`VARCHAR(100)` approved, and must arbitrary legacy labels remain readable? The
question is resolved by B4B-02 approval: yes. The approved fresh-RDS F0
definition is nullable `VARCHAR(100)`; model metadata alignment is a separate
implementation task. **F0 blocker:** no for this approved structural
definition; any data transformation or feature change is a separate approval.

## B4B-02 Approved Engineer Level Policy

**Approved decision:** APPROVED — `engineers.level` is nullable `VARCHAR(100)` with free-form string values. Existing values must be preserved exactly; F0 must not normalize, rewrite, truncate, or convert them. No closed enum or database `CHECK` constraint is authorized by this decision.

**Decision rationale and source discrepancy**

- `backend/app/models/engineer.py:Engineer.level` currently declares nullable `String(20)`.
- `backend/app/migrate_review_tasks.py:run_migrations` widens the database column to `VARCHAR(100)`.
- `backend/app/schemas/engineer.py:EngineerCreate` and `EngineerUpdate` accept a free-form nullable string rather than a closed vocabulary.
- `backend/app/services/tier_progression_service.py` defines labels including `Level 4 - Master Technical Lead`, which exceeds 20 characters. Its evaluation feature gate is currently disabled and must remain disabled; this schema decision does not authorize enabling it.

The approved fresh-RDS F0 definition is therefore nullable `VARCHAR(100)`. SQLAlchemy model metadata must be updated in a separate implementation task to match the approved database definition. That task must not silently add normalization, an enum, or a database check constraint.

**Data-preservation boundary**

F0 must create the column structurally for a fresh database and must not rewrite existing values. No truncation, normalization, conversion, or tier-label backfill is included. Any future data transformation requires a separately approved and preflighted migration with explicit recovery planning.

**Feature boundary**

The tier progression evaluation feature gate remains disabled. Approving the storage definition does not approve enabling or changing tier progression behavior.

**Status:** B4B-02 is approved as a schema policy. Model metadata alignment and any feature or data changes remain separate tasks.

### B4B-03 — Audit JSON versus JSONB

**Behavior affected:** `audit_logs.old_values` and `new_values` storage and
future querying.

**Verified facts:** `backend/app/models/audit_log.py:AuditLog` uses SQLAlchemy
`JSON`; `backend/app/migrate_v2.py:run_migrations` explicitly creates JSONB.
`backend/app/services/audit_service.py:sanitize_values` stores sanitized
dictionaries/lists and `log_audit` commits them.

**Options:** keep JSON; standardize model and F0 on JSONB; or defer type choice.

**Approved recommendation:** retain PostgreSQL `JSON` for both audit payload
columns. This matches the current SQLAlchemy model and avoids introducing
JSONB-specific query or index behavior without a separate approval.

**Implications:** the historical JSONB definition is a discrepancy, not the
target definition. No JSONB-specific indexes or structural-query requirements
are approved at this stage. A future JSONB conversion requires a separately
reviewed and approved migration. Audit retention, payload structure, and
`backend/app/services/audit_service.py` behavior are unchanged.

**Status:** B4B-03 is approved as a schema policy. No audit retention change,
payload redesign, or audit-service change is authorized by this decision.

### B4B-04 — Canonical roles and legacy aliases

**Behavior affected:** authentication, authorization, admin reporting, and
role constraints/updates.

**Verified facts:** `backend/app/services/auth_service.py` defines canonical
`Main Admin`, `Manager`, `Ops Executive`, `Engineer`, `Viewer`, `Client`, while
helpers accept `Global Admin`, `Company Admin`, `Resource Manager`, `Field
Engineer`, and `CLIENT` handling. `user_service.py:VALID_ROLES` contains the
canonical values and aliases. `migrate_v2.py:run_migrations` updates aliases;
`admin_service.py` still counts legacy aliases.

**Options:** retain all strings; normalize aliases in a separate revision; or
add a database check after normalization.

**Approved recommendation:** preserve the six canonical roles and all recognized
legacy aliases for the initial fresh-RDS staging deployment. No role enum, new
database `CHECK`, normalization, rename, rewrite, or backfill belongs in F0.

**Implications:** preserving existing strings avoids changing permissions,
authorization behavior, reporting, or audit meaning. Any future role
normalization requires a compatibility review, consumer inventory, explicit
security approval, and a preflighted migration. This approval does not
authorize changing user permissions or role mappings. **F0 blocker:** no for
compatibility-preserving role storage; yes for any future checks or rewrites.

## B4B-04 Approved Role Compatibility Policy

**Approved decision:** B4B-04 is approved for the initial fresh-RDS staging deployment.

The canonical roles remain:

- `Main Admin`
- `Manager`
- `Ops Executive`
- `Engineer`
- `Viewer`
- `Client`

The recognized legacy aliases remain supported:

- `Global Admin`
- `Company Admin`
- `Resource Manager`
- `Field Engineer`
- `CLIENT`

**Approved policy**

- Preserve all existing role strings and aliases.
- Do not normalize, rename, rewrite, or backfill role values in F0.
- Do not introduce PostgreSQL enums or new role `CHECK` constraints.
- Preserve existing application authorization and role-resolution behavior.
- Do not remove legacy role support from services or reporting.
- Any future role normalization requires a separate compatibility review,
  consumer inventory, explicit security approval, and a preflighted migration.
- This approval does not authorize changing user permissions or role mappings.

**Status:** B4B-04 is approved as a compatibility policy. Role normalization,
constraint introduction, permission changes, and role-mapping changes remain
outside this approval.

### B4B-05 — `users.company_id` versus `user_companies`

**Behavior affected:** primary-company display/defaults and tenant authorization.

**Verified facts:** `User.company_id` is nullable and has no model FK.
`UserCompany` has required `CASCADE` FKs to users/companies and unique
`(user_id, company_id)`. `user_service.py:create_user_account` sets the scalar
and creates junction rows. `auth_service.py:get_user_authorized_company_ids`
reads memberships and adds the scalar if missing; main admins receive all
active companies. `enforce_company_isolation` is the application boundary.

**Options:** junction-only authority; scalar-only authority; or both with a
required agreement.

**Recommendation:** retain both; memberships are the multi-company authorization
set and scalar is primary/default compatibility. Do not make scalar non-null or
remove it. No backfill without approval.

**Implications:** preserves current access behavior; disagreement cleanup can
change tenant access. **Approval question:** Which field is authoritative, and
may a user have memberships without a primary company? **F0 blocker:** yes for
backfill/nullability/FK changes.

### B4B-06 — Initial staging feature/table scope

**Behavior affected:** which routers and services can operate after F0.

**Verified facts:** current source uses the baseline identity, operational,
settings, audit, upload, request, review, ION, and deployment tables. Review
and tier services use `review_tasks`; tier evaluation is gated but routes/services
exist. `models/__init__.py` registers the models.

**Decision status:** **APPROVED DIRECTION — complete current ORMP staging
scope, subject to technical feasibility and documented feature limitations.**
This approves intended scope only. It does not approve role changes, tenant
authorization changes, data migrations, or unapproved constraints.

The evidence-based mapping is in **Complete ORMP Staging Scope** below. The
23 registered model tables are the proposed schema scope, subject to resolving
the source inconsistencies identified there.

**F0 blocker:** yes for technical reconciliation, but the product scope
direction itself is approved.

## B4B-05 Approved Tenant Model and Source Consistency

**Approved decision:** retain `users.company_id` as the nullable primary/default
compatibility field. Retain `user_companies` as the multi-company authorization
membership set. Memberships may exist without a primary company. Both
structures remain, and existing authorization behavior must remain unchanged.

### Source audit

**Authorization resolution.** `backend/app/services/auth_service.py:get_user_authorized_company_ids`
returns all active companies for Main Admin users. For other users it reads
`UserCompany.company_id` rows and then appends `user.company_id` when non-null
and absent. Therefore the current implementation treats `users.company_id` as
an additional authorization source, not merely a display/default field.
`enforce_company_isolation` calls this function and checks requested IDs against
the resulting set. This compatibility behavior remains unchanged by approval.

**User creation.** `backend/app/services/user_service.py:create_user_account`
accepts `company_id` and `company_ids`, creates `UserCompany` rows, and assigns
`primary_company_id` to the requested scalar or first target membership. If
neither is supplied it falls back to the creating admin's scalar company or the
first active company. Normal creation therefore normally produces a primary
company and does not expose the membership-only case.

**User update.** `backend/app/routers/users.py:update_user_details` removes
old `UserCompany` rows, inserts new memberships, and updates the scalar when
`req.company_id` is supplied or when a non-empty membership set is provided.
With `req.company_ids=[]` and no scalar, it removes memberships but leaves the
old scalar in place; the scalar then continues to authorize access through
`get_user_authorized_company_ids`. This is a consistency risk for “remove all
memberships” behavior.

**Company switching.** `src/pages/CompanySelectionPage.tsx` calls
`src/services/company.ts:switchCompanyTenant`, which only writes
`ormp_active_company` to browser local storage. `src/context/AuthContext.tsx:selectCompany`
updates in-memory/local-storage user state and `CompanyContext`; it does not
update `users.company_id` or `user_companies`. Switching therefore changes the
frontend request scope, not persisted membership or primary-company state.
Backend requests still validate scope through `enforce_company_isolation`.

**Direct `users.company_id` reads/writes.** `backend/app/routers/auth.py` uses
it for `currentCompanyId`, company display, and audit `company_id`.
`backend/app/routers/users.py` uses it for profile responses, effective display
fallbacks, and update responses. `backend/app/services/admin_service.py` uses
it for counts/display and user updates. `backend/app/services/company_service.py:delete_company`
deletes non-admin users with that scalar, then sets remaining users' scalar to
NULL. `backend/app/routers/companies.py` also adds the scalar to visible IDs,
duplicating the authorization helper's fallback.

**`user_companies` reads/writes.** `auth_service.py` reads it for authorization
and summaries. `user_service.py:create_user_account` writes it;
`users.py:update_user_details` adds/removes rows; `company_service.py:delete_company`
deletes rows for a deleted company. `backend/app/models/user_company.py:UserCompany`
preserves required `CASCADE` FKs and unique `(user_id, company_id)`.

**Main Admin.** `auth_service.py:is_main_admin` recognizes `Main Admin` and
`Global Admin`. Main Admin authorization returns all active companies, and
frontend/API paths add the `all-data` sentinel. This is intentionally broader
than membership authorization and remains unchanged.

**Membership-only users.** The model permits `users.company_id IS NULL` with
`user_companies` rows. Existing data or direct database operations can express
that state, but normal creation currently assigns a primary company. The
approved decision requires preserving membership-only users.

**Deletion and access risks.** Removing a membership can leave access if the
scalar still names that company, because the scalar is an authorization
fallback. Company deletion removes memberships and nulls surviving users'
scalar after deleting non-admin users, relying on manual SQL and role strings.
`users.py` also contains legacy deletion SQL for `user_company_access`, a table
not represented by the current model; it is not evidence for a new table and
requires separate reconciliation.

**Consistency verdict.** The intended structures exist and most access paths
use memberships, but source consistency is partial: the scalar remains an
authorization fallback, normal creation/update does not deliberately support
membership-only users, and switching is client-side only. These are documented
risks, not changes authorized here.

### Database design implications

- Preserve nullable `users.company_id`.
- Preserve `user_companies` and unique `(user_id, company_id)`.
- Preserve existing membership FK semantics (`CASCADE` to users and companies)
  unless separately approved.
- Do not introduce a new FK on `users.company_id` without a separate deletion-
  policy decision.
- Do not perform membership backfill or authorization DML.
- Do not add database authorization rules or RLS.
- Do not change application authorization code in this task.

**Unresolved risks:** whether the scalar remains an authorization fallback;
how an explicit no-primary update should behave; whether switching should ever
be persisted; how membership removal interacts with the scalar; and how to
replace or retire legacy `user_company_access` deletion SQL. These do not reopen
the approved F0 structure, but they block a claim of full source consistency.

## Complete ORMP Staging Scope

The backend router modules are registered in `backend/app/main.py` under
`/api`. The frontend API client in `src/services/axios.ts` targets the same
prefix. The matrix below maps the complete current application surface to its
database requirements. “Active” means the route/service is present and
registered; it does not mean every path is production-ready.

| Feature | Routes/services | Required tables | Gate/status | External dependencies | Inclusion recommendation | Known limitations |
|---|---|---|---|---|---|---|
| Authentication, tenancy, user/company administration | `/api/auth/*`, `/api/users/*`, `/api/companies/*`, `/api/admin/*`, `/api/client/*`; `auth_service.py`, `user_service.py`, `company_service.py`, `admin_service.py`, `client_service.py` | `users`, `companies`, `user_companies`, `engineers`, `audit_logs` | Active; bearer auth and role helpers in `auth_service.py` | JWT/bcrypt libraries; no separate service | Include | Role aliases and scalar/membership authority remain unresolved; tenant isolation is application-enforced |
| Engineer management and matching | `/api/engineers/*`, `/api/engineer/me/*`; `engineer_service.py`, `engineer_matching.py`, `engineer_credential_export_service.py` | `engineers`, `companies`, `users`, `skills`, `schedules`, `visa_details`, `travel_arrangements`, `performances`, `leaves`, `missed_schedules`, `audit_logs`, request tables | Active; self-service paths enforce engineer identity | SharePoint/Microsoft Graph for engineer photos; `openpyxl` for credential export | Include | Photo upload fails or is unavailable without Graph configuration; `TravelArrangement` import mismatch is unresolved |
| Scheduling and operational workflows | `/api/schedules/*`, `/api/travel/*`, `/api/performance/*`, `/api/leaves/*`, `/api/missed-schedules/*`, `/api/operational/*`, `/api/dashboard/*`, `/api/reports/*`; schedule/travel/performance/leave/missed/operational/dashboard/report/readiness services | `engineers`, `schedules`, `travel_arrangements`, `performances`, `leaves`, `missed_schedules`, `visa_details`, `skills`, `company_settings`, `audit_logs`, request tables | Active; alert cards are controlled by company settings booleans | `openpyxl` only for related upload/report paths; no separate service | Include | Several relationships are application-only; schedule/visa comment and delay columns came from standalone/startup history |
| Skills | `/api/skills/*`, engineer skill subroutes, engineer self-service skill routes; `skill_service.py` | `skills`, `engineers`, `companies`, `audit_logs` | Active | None beyond PostgreSQL | Include | `skills.engineer_id` has no model FK; delete services manually clean it |
| Visa and immigration | `/api/visa/*`, engineer visa routes; `visa_service.py` | `visa_details`, `engineers`, `users`, `companies`, `audit_logs` | Active | None beyond PostgreSQL | Include | Owner FK exists in model with `SET NULL`; other engineer relationship is not consistently modelled |
| Leaves | `/api/leaves/*`, engineer self-service leave routes; `leave_service.py` | `leaves`, `engineers`, `users`, `companies`, `audit_logs` | Active | None | Include | `leaves.engineer_id` and owner relationship are not fully represented as FKs |
| Settings and themes | `/api/settings/*`, `/api/company-theme/*`; `company_settings_service.py`, `company_theme_service.py` | `company_settings`, `company_theme_settings`, `companies`, `users`, `audit_logs` | Active; seven alert toggles and theme fallback/default behavior | None | Include | Theme vocabulary is application-defined; service may create defaults at request time |
| Audit and deletion workflows | `/api/admin/audit-logs`, `/api/delete-requests/*`, `/api/engineer-deletion-requests/*`, `/api/engineer-status-change-requests/*`; `audit_service.py`, `delete_request_service.py`, request services | `audit_logs`, `delete_requests`, `engineer_deletion_requests`, `engineer_status_change_requests`, plus every entity table that can be deleted | Active | None | Include | Deletion code performs manual SQL cleanup and references legacy table names not represented in current models |
| Weekly reviews | `/api/weekly-review/*`; `weekly_review_service.py` | `engineers`, `schedules`, `performances`, `travel_arrangements`, `visa_details`, `review_tasks`, request tables, `audit_logs`, `companies` | Active route; generates/reads pending review data | None | Include | Review status/task vocabulary is free-form in the model; no product-approved database checks |
| Tier progression | `/api/tier-progression/*`; `tier_progression_service.py` | `review_tasks`, `engineers`, `skills`, `schedules`, `performances`, `audit_logs`, `companies`, `users` | **Gated:** `TIER_PROGRESSION_EVALUATION_ENABLED = False`; routes still exist | None | Include schema and routes for complete current scope, but document gate | Tier labels conflict with `Engineer.level String(20)`; enabling requires separate product approval |
| ION skills | `/api/ion-skills/*`; `ion_skill_service.py` | `ion_skill_tools`, `ion_skill_experiences`, `ion_skill_assessments`, `engineers`, `companies`, `users`, `audit_logs` | Active | None | Include | Skill level 1–4 is validated in schema/model check; tool deletion is `RESTRICT` |
| Bulk uploads and validation reports | `/api/upload/*`; large upload handlers in `routers/upload.py`, `bulk_upload_service.py` | `bulk_uploads`, `companies`, `users`, plus target tables `engineers`, `skills`, `visa_details`, `travel_arrangements`, `performances`, `leaves`, `missed_schedules` | Active | `openpyxl`; local temporary report files; no object-store dependency verified | Include | `BulkUpload` has no ownership FKs/checks; report files are local-process artifacts unless deployment adds shared storage |
| Deployment diary | `/api/deployment-diary/*`; `deployment_diary_service.py` | `deployment_diary`, `engineers`, `companies`, `schedules`, `users`, `audit_logs` | Active | None | Include | Schedule linkage is nullable and model FK actions require final deletion review |
| Health/diagnostics | `/api/health/*`; `health.py` | No application table for `/health`; `/health/database` checks configured DB connectivity | Active operational endpoint | PostgreSQL connection at runtime | Include endpoint, not a schema table | This is a deployment dependency check, not proof that schema is complete |

### Frontend coverage

Frontend feature modules corroborate the backend scope: `src/pages/` includes
login/auth, company selection, dashboards, user management, engineers,
schedules/comments, skills, visa, leaves, travel, performance, missed
schedules, operational alerts, reports, uploads, settings, deletion requests,
ION skills, weekly review, client portal, and engineer self-service pages.
Matching API wrappers/hooks are present under `src/services/` and `src/hooks/`,
including `useClientPortal`, `useIonSkills`, `useTierProgression`,
`useWeeklyReview`, `useUpload`, and the operational hooks. `src/services/axios.ts`
uses `VITE_API_BASE_URL` plus `/api`; the fallback is local development.

### Incomplete, experimental, gated, or operationally conditional functionality

- Tier evaluation is explicitly disabled by
  `backend/app/services/tier_progression_service.py:TIER_PROGRESSION_EVALUATION_ENABLED`.
  Its schema is included for complete scope, but enabling it is not approved by
  this scope decision.
- The frontend engineer report contains a `TODO / Proposal` raises section in
  `src/components/reports/EngineerIndividualReportView.tsx`; this is not
  treated as a completed database-backed feature.
- Engineer photo upload depends on Microsoft Graph/SharePoint credentials and
  permissions. Those credentials are application configuration, not F0 schema.
- Upload validation depends on `openpyxl` and local temporary report files;
  durable multi-instance report storage is not established by source.
- Frontend query `enabled` flags are data-dependent fetch controls, not global
  product feature gates. Company alert booleans control alert presentation,
  not table existence.

### Model/table completeness and source mismatches

The current model registry contains **23 tables**, which matches the prior
inventory and is sufficient as the proposed table set for the complete current
feature surface. It is not sufficient to claim technical readiness without
reconciliation:

1. `backend/app/services/auth_service.py:get_travel_and_verify` and
   `backend/app/services/delete_request_service.py` import
   `TravelArrangement`, but `backend/app/models/travel.py` defines `Travel` for
   table `travel_arrangements`. This is a code/model symbol mismatch, not a
   reason to invent a 24th table.
2. `backend/app/routers/users.py` contains deletion SQL referencing
   `general_delete_requests` and `user_company_access`; neither appears in
   `backend/app/models/__init__.py` or the current model files. These must be
   reconciled before claiming complete deletion workflow support.
3. The same user deletion path drops `bulk_uploads.uploaded_by` nullability and
   sets it to NULL, while `backend/app/models/bulk_upload.py:BulkUpload.uploaded_by`
   is `nullable=False`. This conflicts with the model/F0 contract.
4. `company_service.py:delete_company` executes runtime `ALTER TABLE` and
   manual deletes, so database constraints must be reviewed against its
   behavior rather than inferred from model declarations.
5. `schedules.comment_adressal`, visa/travel comments, delay fields, and some
   account fields are represented in current models but have historical
   standalone/startup migration provenance that remains unverified for any
   existing database.

Therefore the answer to “are the 23 tables sufficient?” is: **yes as the
current model inventory and proposed complete-scope table set; no as a claim of
technical completeness until the symbol/table/field mismatches above are fixed
or explicitly retired.** No additional table should be added based only on
the legacy raw SQL names.

### External dependencies versus PostgreSQL requirements

PostgreSQL schema requirements are the 23 model tables and their approved
constraints/indexes. Separate runtime dependencies are:

- Microsoft Graph/SharePoint: `backend/app/services/sharepoint_service.py` and
  `backend/app/config.py` use tenant/client/secret/site/drive/folder settings
  for engineer-photo uploads.
- `openpyxl`: `backend/app/routers/upload.py` and credential/report services
  parse spreadsheets and create validation workbooks.
- JWT/bcrypt: authentication and password hashing in `auth.py`/`security.py`.
- Local temporary filesystem storage for upload validation reports.
- Frontend external image URLs (including Unsplash fallbacks) are presentation
  dependencies, not PostgreSQL schema dependencies.

These dependencies require deployment readiness work, permissions, or shared
storage decisions, but they do not authorize additional F0 tables.

### B4B-07 — Foreign keys, nullable relationships, and `ON DELETE`

**Behavior affected:** orphan prevention, deletion, audit retention, and tenant
isolation.

**Verified facts:** model actions include `user_companies` and settings
`CASCADE`; ION experience/assessment relationships use `CASCADE` and assessment
tool uses `RESTRICT`; request tables mix requester/company `CASCADE` with
engineer/reviewer `SET NULL`; schedule/visa owner FKs use `SET NULL`.
`engineers.company_id`, `users.company_id`, several operational IDs, audit IDs,
and bulk-upload ownership are not consistently model FKs. `migrate_portal.py`
adds owner FKs and `migrate_fk_ondelete.py:fix_fk_constraints` recreates some
with `SET NULL`; `company_service.py:delete_company` performs manual cleanup.

**Options:** preserve application relationships; add `NO ACTION`; use `SET NULL`
for history/ownership; or cascade strict child lifecycles.

**Recommendation:** encode only approved model FKs/actions in F0. Candidate FKs
require orphan counts and product-owned deletion decisions; prefer retention-
preserving `SET NULL`/`NO ACTION` for audit and history.

**Implications:** wrong cascade can destroy tenant history; missing FKs allow
orphans. **Approval question:** For each relationship, which action is approved,
and should audit history survive parent deletion? **F0 blocker:** yes for new
FKs/actions.

## B4B-07 Foreign-Key and Deletion Policy Reconciliation

**Status:** All 49 relationship policies below are recorded as approved user
decisions. B4B-07 remains **UNRESOLVED overall** because source reconciliation,
model alignment, orphan preflight, and implementation authorization are still
required. The decisions below do not themselves implement schema changes,
backfills, or application deletion changes.

### Source-backed inventory

The current SQLAlchemy models contain 49 relationship edges or relationship-like
references. A model `ForeignKey` is metadata evidence and is not proof that the
same constraint exists in every deployed database. Conversely, a same-named ID
column without `ForeignKey` is treated below as application-enforced only.

The principal deletion paths are:

- `backend/app/services/company_service.py:delete_company` executes runtime
  `ALTER TABLE users ALTER COLUMN company_id DROP NOT NULL`, then manually
  deletes operational rows, junction rows, settings, engineers, and some users,
  while nulling retained users. It does not delete or explicitly preserve every
  related table, including `review_tasks`, `audit_logs`, or
  `deployment_diary`.
- `backend/app/routers/users.py:delete_user_account` executes runtime DDL on
  `bulk_uploads.uploaded_by`, attempts to null ownership fields, and references
  legacy `general_delete_requests` and `user_company_access` table names rather
  than the current `delete_requests` and `user_companies` models. It then deletes
  the user or deactivates it on failure.
- `backend/app/services/engineer_service.py:delete_engineer` manually deletes
  travel, performance, missed-schedule, skill, visa, leave, schedule, and
  pending request rows; deletes some engineer users; nulls remaining user
  `engineer_id`; then deletes the engineer.
- `backend/app/services/schedule_service.py:delete_schedule` refuses deletion
  when travel, performance, or missed-schedule rows exist.
- Historical scripts differ: `backend/app/migrate_portal.py:migrate` added
  nullable user/schedule/visa references without explicit delete actions;
  `backend/app/migrate_fk_ondelete.py:fix_fk_constraints` changed schedule and
  visa owner references to `ON DELETE SET NULL`; and
  `backend/app/migrate_review_tasks.py:run_migrations` created review-task
  FKs with `CASCADE` for company/engineer and `SET NULL` for reviewer.

### Group A detailed decisions

The source-review paragraphs below retain their original alternatives and risk
analysis for traceability. Their earlier provisional recommendations are
superseded by the approved user decisions in the matrix; the matrix and the
status statements below are authoritative for B4B-07 policy.

#### A1 — `users.company_id -> companies.company_id`

**Verified source behavior:** `backend/app/models/user.py:User.company_id` is
nullable and has no SQLAlchemy `ForeignKey`. `backend/app/models/company.py:Company`
defines the parent key as `company_id`. `backend/app/services/auth_service.py:
get_user_authorized_company_ids` reads `user_companies` and then adds the
nullable scalar `user.company_id` when it is not already present;
`enforce_company_isolation` uses that result. The company list route also adds
the scalar compatibility value. `backend/app/services/company_service.py:
delete_company` deletes or nulls company-associated users and first executes
runtime `ALTER TABLE users ALTER COLUMN company_id DROP NOT NULL`. No historical
migration reviewed here adds a users-to-companies FK; the multitenant script
instead creates/populates the membership table from the scalar field.

**Information role:** primary/default company compatibility and a secondary
authorization input in the current application. It is not the complete
multi-company authorization set; that set is `user_companies` under approved
B4B-05.

**Recommended deletion policy:** **UNRESOLVED — prefer no new FK in F0, or an
explicitly reviewed `SET NULL` FK only if company deletion is retained. Do not
use `CASCADE`.**

**Rationale:** nullable `SET NULL` matches the approved tenant model and the
existing company-deletion behavior for retained users. `CASCADE` could delete
authentication accounts and change access. `RESTRICT` would prevent the
existing hard company deletion workflow. No FK preserves compatibility but
leaves orphan company IDs unless application and preflight controls are strong.

**Risks and unresolved questions:** a stale scalar ID can affect authorization
because the helper adds it to the membership-derived set; the runtime DDL
indicates the deployed schema may disagree with model nullability. Owners must
decide whether deleting a company is allowed when users or historical rows
remain, and whether a retained user may keep a null primary company. **Approval
status: APPROVED USER DECISION; implementation remains pending source reconciliation and preflight.**

#### A2 — `user_companies.user_id -> users.user_id`

**Verified source behavior:** `backend/app/models/user_company.py:UserCompany.user_id`
declares a non-null FK with `ondelete="CASCADE"` and an index. The model also
has the unique `uq_user_company` constraint. `backend/app/models/user.py:User`
defines `user_companies = relationship(..., cascade="all, delete-orphan")`.
`backend/app/routers/users.py:delete_user_account` attempts to delete from the
legacy `user_company_access` table, while the current model table is
`user_companies`; ORM/database cascade is therefore the only current-model
mechanism identified for the actual membership table. The multitenant script
creates membership rows from `users.company_id`, but B4B-05 prohibits treating
that historical backfill as an F0 action.

**Information role:** authorization membership and tenant access-control data,
not merely a convenience relationship.

**Recommended deletion policy:** **UNRESOLVED — retain the existing model
`CASCADE` only if user deletion is intended to revoke all memberships; otherwise
use an explicitly designed archival/restriction policy.**

**Rationale:** `CASCADE` prevents memberships from becoming authorization
orphans and is consistent with deleting a user’s access. `SET NULL` is
impossible without changing the non-null key and would leave an unusable
membership. `RESTRICT` preserves membership evidence but blocks user deletion.
No FK is unsafe for an authorization table.

**Risks and unresolved questions:** deleting a user with multiple company
memberships removes access to every company; owners must confirm whether
membership history must remain auditable after user deletion and whether user
deletion should be hard delete or deactivation. No membership backfill or
authorization DML is approved. **Approval status: APPROVED USER DECISION; implementation remains pending source reconciliation and preflight.**

#### A3 — `user_companies.company_id -> companies.company_id`

**Verified source behavior:** `backend/app/models/user_company.py:UserCompany.company_id`
declares a non-null FK with `ondelete="CASCADE"` and an index, paired with
`uq_user_company`. `backend/app/services/company_service.py:delete_company`
manually deletes `user_companies` rows before deleting the company. The
approved B4B-05 model retains this membership set and allows memberships for a
user without a primary `users.company_id`; that policy does not authorize
membership creation, backfill, or deletion DML here.

**Information role:** multi-company tenant authorization. Removing a row
removes the user’s access to that company.

**Recommended deletion policy:** **UNRESOLVED — retain the existing model
`CASCADE` only if deleting a company is approved to revoke its memberships;
otherwise use `RESTRICT` or an approved archival membership design.**

**Rationale:** `CASCADE` matches the current manual company-deletion order and
prevents memberships from pointing at a deleted company. `SET NULL` conflicts
with the non-null membership key and would not represent a valid authorization
record. `RESTRICT` protects access history but requires a different company
retirement workflow. No FK permits authorization orphans.

**Risks and unresolved questions:** company deletion would revoke all users’
access to that company, including users whose primary scalar points elsewhere;
owners must approve whether memberships are hard-deleted, archived, or retained
for audit. **Approval status: APPROVED USER DECISION; implementation remains pending source reconciliation and preflight.**

#### A4 — `users.engineer_id -> engineers.engineer_id`

**Verified source behavior:** `backend/app/models/user.py:User.engineer_id` is
nullable and declares a `ForeignKey("engineers.engineer_id")` with no explicit
`ondelete`, so the model default is `NO ACTION`/`RESTRICT` semantics. Historical
`backend/app/migrate_portal.py:migrate` adds the same nullable reference without
an `ON DELETE` clause. `backend/app/services/engineer_service.py:
delete_engineer` deletes some engineer-role users and sets remaining users’
`engineer_id` to `NULL` before deleting the engineer. Engineer self-service
authorization reads this field in `backend/app/services/auth_service.py:
enforce_engineer_self_service`.

**Information role:** links an authentication account to an engineer profile
and affects self-service authorization; it is ownership/access data rather than
historical operational evidence.

**Recommended deletion policy:** **UNRESOLVED — prefer an explicitly declared
`SET NULL` policy if engineer deletion remains supported; otherwise use
`RESTRICT`/`NO ACTION` and require application-level detachment before delete.
Do not use `CASCADE`.**

**Rationale:** `SET NULL` matches the service’s handling of retained users and
preserves accounts. `RESTRICT` is safer if every linked account must be
reviewed before engineer deletion. `CASCADE` could delete login accounts and
change authorization unexpectedly. No FK would allow stale self-service links.

**Risks and unresolved questions:** the current model FK has no explicit
action while service behavior assumes nulling is possible; owners must decide
whether engineer-role users are deleted or retained, and whether a retained
user may remain without an engineer profile. **Approval status: APPROVED USER
DECISION; implementation remains pending source reconciliation and preflight.**

### Relationship decision matrix — 49 approved user decisions

Each matrix row records an approved user decision. The required-approval column
records the implementation review still required; it does not reopen the user
decision or authorize source changes.

| Relationship | Current source behavior | Candidate action | Data-retention impact | Required approval |
|---|---|---|---|---|
| `users.company_id -> companies.company_id` | Nullable application-only reference in `models/user.py:User`; authorization also uses memberships and the scalar. Company deletion nulls retained users and deletes non-admin users. | **APPROVED USER DECISION: SET NULL** | Preserves user accounts and the nullable primary/default compatibility field; does not authorize membership backfill or authorization DML. | User decision recorded; implementation requires model/schema reconciliation. |
| `users.engineer_id -> engineers.engineer_id` | Nullable model FK with no `ondelete`; engineer deletion deletes some engineer users and nulls remaining references. | **APPROVED USER DECISION: SET NULL** | Preserves retained authentication accounts and detaches engineer self-service ownership. | User decision recorded; implementation requires explicit FK action. |
| `user_companies.user_id -> users.user_id` | Model FK `CASCADE`; `User.user_companies` has ORM delete-orphan cascade. | **APPROVED USER DECISION: CASCADE** | Revokes all memberships when a user is deleted; membership history is not retained by this policy. | User decision recorded; security review remains required. |
| `user_companies.company_id -> companies.company_id` | Model FK `CASCADE`; company deletion manually deletes memberships first. | **APPROVED USER DECISION: CASCADE** | Revokes memberships for the deleted company and prevents authorization orphans. | User decision recorded; security review remains required. |
| `engineers.company_id -> companies.company_id` | Required application-only reference; company deletion manually deletes engineers. | **APPROVED USER DECISION: preserve application-enforced behavior; no new database FK** | Avoids introducing a destructive cascade or blocking existing workflow; orphan preflight remains required. | User decision recorded; application enforcement must be reconciled. |
| `schedules.engineer_id -> engineers.engineer_id` | Required application-only reference; engineer deletion manually deletes schedules. | **APPROVED USER DECISION: RESTRICT** | Protects schedule history and blocks engineer deletion while dependent schedules remain. | User decision recorded; deletion workflow must be reconciled. |
| `schedules.senior_engineer_id -> engineers.engineer_id` | Nullable model FK with `SET NULL`; relationship is used for display only. | **APPROVED USER DECISION: SET NULL** | Preserves schedules while removing the departed senior-engineer assignment. | User decision recorded; preserve existing action. |
| `schedules.owner_id -> users.user_id` | Nullable model FK; `migrate_fk_ondelete.py:fix_fk_constraints` explicitly sets `SET NULL`; user deletion also tries to null it. | **APPROVED USER DECISION: SET NULL** | Preserves schedules and removes only deleted-owner attribution. | User decision recorded; preserve historical action. |
| `skills.engineer_id -> engineers.engineer_id` | Required application-only reference; engineer deletion manually deletes skills. | **APPROVED USER DECISION: preserve application-enforced behavior; no new database FK** | Avoids automatic skill-history deletion; orphan preflight remains required. | User decision recorded; application enforcement must be reconciled. |
| `visa_details.engineer_id -> engineers.engineer_id` | Required application-only reference; engineer and company deletion manually delete visa rows. | **APPROVED USER DECISION: RESTRICT** | Protects visa history and blocks engineer deletion while visa rows remain. | User decision recorded; compliance review remains required. |
| `visa_details.owner_id -> users.user_id` | Nullable model FK with `SET NULL`; historical script enforces `SET NULL`; user deletion nulls owners. | **APPROVED USER DECISION: SET NULL** | Preserves visa records while removing owner attribution. | User decision recorded; preserve existing action. |
| `leaves.engineer_id -> engineers.engineer_id` | Required application-only reference; deletion service manually deletes leaves. | **APPROVED USER DECISION: preserve application-enforced behavior; no new database FK** | Avoids automatic leave-history deletion; orphan preflight remains required. | User decision recorded; application enforcement must be reconciled. |
| `leaves.owner_id -> users.user_id` | Nullable application-only owner reference; no model FK or explicit user-deletion cleanup was found. | **APPROVED USER DECISION: SET NULL** | Preserves leave records and removes owner attribution; the column must remain nullable. | User decision recorded; adding an FK requires orphan preflight. |
| `travel_arrangements.schedule_id -> schedules.schedule_id` | Required application-only reference; schedule deletion refuses related rows, while engineer/company deletion manually deletes travel first. | **APPROVED USER DECISION: RESTRICT** | Preserves travel history and blocks schedule deletion while travel rows remain. | User decision recorded; Travel/TravelArrangement naming requires reconciliation. |
| `travel_arrangements.owner_id -> users.user_id` | Nullable application-only reference; no model FK or explicit cleanup found. | **APPROVED USER DECISION: SET NULL** | Preserves travel records and removes owner attribution. | User decision recorded; adding an FK requires orphan preflight. |
| `performances.schedule_id -> schedules.schedule_id` | Required application-only reference; schedule deletion refuses related rows, while engineer/company deletion manually deletes performance rows. | **APPROVED USER DECISION: preserve application-enforced behavior; no new database FK** | Avoids automatic performance-history deletion; orphan preflight remains required. | User decision recorded; application enforcement must be reconciled. |
| `performances.owner_id -> users.user_id` | Nullable application-only reference; no model FK or explicit cleanup found. | **APPROVED USER DECISION: SET NULL** | Preserves performance history and removes owner attribution. | User decision recorded; adding an FK requires orphan preflight. |
| `missed_schedules.schedule_id -> schedules.schedule_id` | Required application-only reference; schedule deletion refuses related rows, while engineer/company deletion manually deletes missed schedules. | **APPROVED USER DECISION: RESTRICT** | Protects missed-schedule evidence and blocks schedule deletion while dependent rows remain. | User decision recorded; deletion workflow must be reconciled. |
| `missed_schedules.owner_id -> users.user_id` | Nullable application-only reference; no model FK or explicit cleanup found. | **APPROVED USER DECISION: SET NULL** | Preserves missed-schedule evidence and removes owner attribution. | User decision recorded; adding an FK requires orphan preflight. |
| `review_tasks.company_id -> companies.company_id` | Model FK `CASCADE`; historical creation uses `ON DELETE CASCADE`; company deletion service does not manually delete review tasks. | **APPROVED USER DECISION: RESTRICT** | Preserves review history and blocks company deletion while review tasks remain; differs from current model CASCADE. | User decision recorded; model/migration action must be reconciled. |
| `review_tasks.engineer_id -> engineers.engineer_id` | Model and historical migration use `CASCADE`; engineer deletion service does not explicitly delete review tasks. | **APPROVED USER DECISION: RESTRICT** | Preserves review history and blocks engineer deletion; differs from current model CASCADE and non-nullable column is compatible with RESTRICT. | User decision recorded; model/migration action must be reconciled. |
| `review_tasks.reviewed_by -> users.user_id` | Nullable model and historical FK use `SET NULL`. | **APPROVED USER DECISION: SET NULL** | Preserves review tasks while removing reviewer identity. | User decision recorded; preserve existing action. |
| `audit_logs.user_id -> users.user_id` | Required application-only reference; audit service writes it and no model FK exists. User deletion does not explicitly preserve or null audit rows. | **APPROVED USER DECISION: preserve application-enforced behavior; no new database FK** | Avoids cascading deletion of audit evidence; orphan/retention handling remains application-owned. | User decision recorded; security and audit reconciliation remain required. |
| `audit_logs.company_id -> companies.company_id` | Nullable application-only reference; cleanup scripts update some company IDs and no model FK exists. | **APPROVED USER DECISION: preserve application-enforced behavior; no new database FK** | Preserves audit records without automatically nulling tenant attribution. | User decision recorded; security and audit reconciliation remain required. |
| `delete_requests.requested_by -> users.user_id` | Required application-only reference; current user deletion references legacy `general_delete_requests`, not this model table. | **APPROVED USER DECISION: preserve current application-enforced behavior; no new database FK** | Preserves current workflow compatibility without forcing requester deletion semantics. | User decision recorded; legacy table-name mismatch must be reconciled. |
| `delete_requests.company_id -> companies.company_id` | Required application-only reference; company deletion manually deletes current `delete_requests` rows. | **APPROVED USER DECISION: RESTRICT** | Protects deletion workflow history and blocks company deletion while requests remain. | User decision recorded; manual cleanup must be reconciled. |
| `delete_requests.reviewed_by -> users.user_id` | Nullable application-only reference; no current cleanup found. | **APPROVED USER DECISION: preserve current application-enforced behavior; no new database FK** | Preserves current request compatibility without changing reviewer retention semantics. | User decision recorded; audit review remains required. |
| `delete_requests.entity_id` polymorphic target | Required application-only ID paired with `entity_type`; no FK can represent all targets. | **APPROVED USER DECISION: preserve current application-managed behavior; no new database FK** | Retains polymorphic flexibility; stale-target validation remains application-owned. | User decision recorded; application validation remains required. |
| `engineer_deletion_requests.engineer_id -> engineers.engineer_id` | Nullable model FK `SET NULL`; engineer deletion removes pending requests manually. | **APPROVED USER DECISION: SET NULL** | Preserves request history without requiring the deleted engineer row. | User decision recorded; preserve existing action. |
| `engineer_deletion_requests.requested_by -> users.user_id` | Required model FK `CASCADE`; deletes request history when requester is deleted. | **APPROVED USER DECISION: RESTRICT** | Preserves authorization workflow evidence and blocks requester deletion while requests remain; differs from current model CASCADE. | User decision recorded; model/migration action must be reconciled. |
| `engineer_deletion_requests.company_id -> companies.company_id` | Required model FK `CASCADE`; company deletion manually deletes current rows. | **APPROVED USER DECISION: preserve existing CASCADE FK** | Preserves current tenant deletion behavior and removes requests with the company. | User decision recorded; preserve existing action. |
| `engineer_deletion_requests.reviewed_by -> users.user_id` | Nullable model FK `SET NULL`. | **APPROVED USER DECISION: SET NULL** | Preserves request history while removing reviewer identity. | User decision recorded; preserve existing action. |
| `engineer_status_change_requests.engineer_id -> engineers.engineer_id` | Nullable model FK `SET NULL`; no explicit engineer deletion cleanup was found. | **APPROVED USER DECISION: SET NULL** | Preserves status-change history without the engineer row. | User decision recorded; preserve existing action. |
| `engineer_status_change_requests.requested_by -> users.user_id` | Required model FK `CASCADE`. | **APPROVED USER DECISION: RESTRICT** | Preserves status-change authorization evidence and blocks requester deletion while requests remain; differs from current model CASCADE. | User decision recorded; model/migration action must be reconciled. |
| `engineer_status_change_requests.company_id -> companies.company_id` | Required model FK `CASCADE`. | **APPROVED USER DECISION: RESTRICT** | Preserves tenant status-change history and blocks company deletion while requests remain; differs from current model CASCADE. | User decision recorded; model/migration action must be reconciled. |
| `engineer_status_change_requests.reviewed_by -> users.user_id` | Nullable model FK `SET NULL`. | **APPROVED USER DECISION: preserve existing SET NULL behavior** | Preserves request history while removing reviewer identity. | User decision recorded; preserve existing action. |
| `bulk_uploads.company_id -> companies.company_id` | Required application-only reference; company deletion manually deletes uploads; cleanup scripts reassign company IDs. | **APPROVED USER DECISION: RESTRICT** | Protects upload results and tenant history by blocking company deletion while uploads remain. | User decision recorded; manual cleanup and orphan preflight required. |
| `bulk_uploads.uploaded_by -> users.user_id` | Required application-only field in model, but user deletion executes runtime DDL to drop `NOT NULL` and then sets it NULL. | **APPROVED USER DECISION: SET NULL** | Preserves upload results but loses uploader attribution; model nullability must be reconciled before implementation. | User decision recorded; model nullability and FK require reconciliation. |
| `deployment_diary.engineer_id -> engineers.engineer_id` | Model FK with default `NO ACTION`; deletion service does not include diary rows in engineer cleanup. | **APPROVED USER DECISION: preserve existing FK behavior (NO ACTION)** | Protects deployment history and preserves current model behavior. | User decision recorded; preserve existing action. |
| `deployment_diary.company_id -> companies.company_id` | Model FK with default `NO ACTION`; company deletion service does not include diary rows. | **APPROVED USER DECISION: preserve existing FK behavior (NO ACTION)** | Protects deployment history and preserves current model behavior. | User decision recorded; preserve existing action. |
| `deployment_diary.schedule_id -> schedules.schedule_id` | Nullable model FK with default `NO ACTION`; schedule deletion does not account for diary rows. | **APPROVED USER DECISION: SET NULL** | Preserves diary entries while removing schedule linkage. | User decision recorded; model/migration action requires reconciliation. |
| `company_settings.company_id -> companies.company_id` | Model FK `CASCADE`; company deletion manually deletes settings; historical migration uses `ON DELETE CASCADE`. | **APPROVED USER DECISION: preserve existing CASCADE FK** | Removes disposable tenant settings with the company and preserves current behavior. | User decision recorded; preserve existing action. |
| `company_theme_settings.company_id -> companies.company_id` | Model FK with default `NO ACTION`; company deletion manually deletes theme settings. | **APPROVED USER DECISION: CASCADE** | Removes disposable theme configuration with the company; differs from current model default. | User decision recorded; model/migration action requires reconciliation. |
| `ion_skill_experiences.engineer_id -> engineers.engineer_id` | Model FK `CASCADE`; ION service deletes experiences explicitly. | **APPROVED USER DECISION: preserve existing CASCADE FK** | Removes ION experience rows with the engineer and preserves current behavior. | User decision recorded; preserve existing action. |
| `ion_skill_experiences.company_id -> companies.company_id` | Model FK `CASCADE`; no separate company cleanup was found for ION rows. | **APPROVED USER DECISION: RESTRICT** | Preserves tenant ION history and blocks company deletion while experiences remain; differs from current model CASCADE. | User decision recorded; model/migration action requires reconciliation. |
| `ion_skill_assessments.experience_id -> ion_skill_experiences.experience_id` | Model FK `CASCADE`; ORM relationship also has delete-orphan behavior. | **APPROVED USER DECISION: preserve existing CASCADE FK** | Deletes assessments with their parent experience and preserves current behavior. | User decision recorded; preserve existing action. |
| `ion_skill_assessments.engineer_id -> engineers.engineer_id` | Model FK `CASCADE`; no independent archival behavior found. | **APPROVED USER DECISION: RESTRICT** | Preserves assessment history and blocks engineer deletion while assessments remain; differs from current model CASCADE. | User decision recorded; model/migration action requires reconciliation. |
| `ion_skill_assessments.company_id -> companies.company_id` | Model FK `CASCADE`. | **APPROVED USER DECISION: RESTRICT** | Preserves tenant assessment history and blocks company deletion while assessments remain; differs from current model CASCADE. | User decision recorded; model/migration action requires reconciliation. |
| `ion_skill_assessments.tool_id -> ion_skill_tools.tool_id` | Model FK `RESTRICT`; tool deletion is blocked while assessments exist. | **APPROVED USER DECISION: preserve existing RESTRICT FK** | Protects assessment meaning and tool history. | User decision recorded; preserve existing action. |

### Source-reconciliation blockers after the 49 decisions

B4B-07 remains open for implementation despite the completed user decisions.
Each item below distinguishes the verified source fact, the approved decision,
the required follow-up, and whether implementation is blocked.

1. **Runtime DDL and manual company deletion**
   - **Verified fact:** `backend/app/services/company_service.py:delete_company`
     drops `NOT NULL` from `users.company_id`, manually deletes dependent rows,
     and nulls retained users.
   - **Approved decision:** `users.company_id -> companies.company_id` is `SET
     NULL`.
   - **Required follow-up:** reconcile the runtime deletion sequence with the
     future FK and remove reliance on runtime DDL before implementation.
   - **Blocked:** yes; implementation must not silently preserve startup/request
     DDL as the schema-control mechanism.

2. **Legacy user-deletion table names**
   - **Verified fact:** `backend/app/routers/users.py:delete_user_account`
     references `general_delete_requests` and `user_company_access`, while the
     current models define `delete_requests` and `user_companies`.
   - **Approved decision:** request/membership decisions remain as recorded in
     the matrix, including `user_companies.user_id/company_id` `CASCADE` and
     current application-managed delete-request relationships where specified.
   - **Required follow-up:** confirm the deployed table names and reconcile the
     user-deletion implementation before relying on database actions.
   - **Blocked:** yes; no migration or FK implementation should assume either
     legacy name is valid.

3. **Bulk-upload uploader nullability**
   - **Verified fact:** `backend/app/models/bulk_upload.py:BulkUpload.uploaded_by`
     is non-nullable, but `delete_user_account` executes runtime DDL to drop
     `NOT NULL` and sets the field to `NULL`.
   - **Approved decision:** `bulk_uploads.uploaded_by -> users.user_id` is
     `SET NULL`.
   - **Required follow-up:** reconcile SQLAlchemy nullability, database column
     definition, and the approved FK action; preserve upload results while
     documenting loss of uploader attribution.
   - **Blocked:** yes until model/schema nullability is explicitly aligned.

4. **Model FK-action conflicts**
   - **Verified fact:** `review_tasks.company_id` and `review_tasks.engineer_id`
     currently declare `CASCADE`, while the approved decisions are `RESTRICT`;
     several request and ION relationships have similar approved-action
     differences.
   - **Approved decision:** the matrix is authoritative for the requested
     deletion-policy decisions; existing CASCADE/NO ACTION behavior is preserved
     only where the matrix explicitly says so.
   - **Required follow-up:** update model metadata and fresh-RDS migration
     design in a separate reviewed implementation step; do not alter legacy
     revisions in this task.
   - **Blocked:** yes for every conflicting model or migration operation.

5. **Application-enforced relationships without database FKs**
   - **Verified fact:** relationships such as `engineers.company_id`, primary
     schedule/skill/leave/performance links, audit links, and selected request
     links are represented by application code without model FKs.
   - **Approved decision:** rows marked “no new database FK” remain
     application-enforced; they are not RESTRICT constraints.
   - **Required follow-up:** perform read-only orphan counts and document the
     application enforcement path before any future constraint reconsideration.
   - **Blocked:** yes for adding a new FK; no database FK is authorized by the
     no-new-FK decisions.

6. **Data-integrity preflight**
   - **Verified fact:** repository source contains no executed baseline/orphan
     counts for the target database.
   - **Approved decision:** the selected policies do not claim that existing
     data is compatible.
   - **Required follow-up:** preflight orphan counts, dependent-row counts,
     nullability, existing constraints, and retention-sensitive records before
     any fresh-RDS or incremental implementation.
   - **Blocked:** yes for implementation of any new or changed FK/action.

7. **Nullability and deletion-retention implications**
   - **Verified fact:** `SET NULL` requires nullable child columns; current
     conflicts include `bulk_uploads.uploaded_by`, while review-task and request
     requester fields have required columns that are not approved for nulling.
   - **Approved decision:** only relationships explicitly marked `SET NULL` may
     detach, and the matrix records required model changes where needed.
   - **Required follow-up:** validate every column nullability and decide how
     audit, review, deployment, request, visa, leave, and ION history remains
     queryable after parent deletion.
   - **Blocked:** yes until those retention and nullability checks are complete.

8. **Travel model/source naming**
   - **Verified fact:** the source inventory references `TravelArrangement` in
     some service/import paths, while `backend/app/models/travel.py` defines
     `Travel` and maps it to `travel_arrangements`.
   - **Approved decision:** `travel_arrangements.schedule_id` is `RESTRICT` and
     `travel_arrangements.owner_id` is `SET NULL`.
   - **Required follow-up:** reconcile the class/import naming before changing
     model metadata or implementing migration constraints.
   - **Blocked:** yes for implementation touching these relationships.

No database orphan check or runtime verification has been performed. B4B-07
therefore remains open for source reconciliation and implementation readiness,
even though all 49 relationship policies have recorded decisions.

### B4B-08 — Review-task, skill, and bulk-upload integrity

**Behavior affected:** workflow uniqueness, skill ranges, ownership, counters,
and upload lifecycle.

**Verified facts:** `ReviewTask` has required company/engineer `CASCADE` FKs,
nullable reviewer `SET NULL`, and free-form task/status strings. `IonSkillAssessment`
has required FKs, `RESTRICT` tool deletion, unique `(experience_id, tool_id)`,
and check `skill_level >= 1 AND skill_level <= 4`; the Pydantic schema repeats
1–4. `BulkUpload` has no FKs, status check, or counter checks. The standalone
review migration adds indexes but not equivalent model integrity.

**Recommendation:** preserve existing ION checks/uniques and review FKs. Require
approval before task/status checks, non-negative counters, upload ownership FKs,
or cross-table consistency checks; preflight rows first.

**Implications:** hardening can reject legacy imports and affects tenant record
retention. **Approval question:** Which task/upload states are contractual and
should upload records survive user/company deletion? **F0 blocker:** yes for
additions; no for existing model constraints.

### B4B-09 — Theme, review-status, and delay-responsibility values

**Behavior affected:** database acceptance and service/frontend fallbacks.

**Verified facts:** `backend/app/schemas/company_theme.py:ALLOWED_THEME_KEYS`
contains `lam`, `axcelis`, `vishay`, `default`, `cobalt`, `emerald`, `copper`,
`amethyst`; `company_theme_service.py` lowercases and falls back to defaults.
Review workflows use `PENDING`, `APPROVED`, `REJECTED`, `DEFERRED`. Schedule/visa
comment paths include `UNADDRESSED`, `ADDRESSED`, `APPROVED`, `TRUE`, `FALSE`,
`PENDING`. `schemas/missed_schedule.py` and `missed_schedule_service.py` accept
`NULL`, `Engineer`, or `Operations Team`; the removed startup block added a
database check. Other statuses remain free-form.

**Recommendation:** no database checks until closed vocabularies and legacy
values are approved and baselined. Keep delay, theme, and workflow checks
separate.

**Approval question:** What exact case-sensitive values are contractual?
**F0 blocker:** yes for checks; no for plain strings.

### B4B-10 — Timestamp timezone, defaults, and UUID generation

**Behavior affected:** direct SQL writes, chronology, and key generation.

**Verified facts:** most models use naive `DateTime`, Python `datetime.utcnow`,
and ORM `onupdate`; they do not declare `timezone=True` or server timestamps.
Most UUIDs use Python `uuid4`; `User`, `Engineer`, and `AuditLog` do not visibly
declare UUID defaults. `users.must_change_password` has the visible `false`
server default, also in the legacy revision. No UUID extension or
`gen_random_uuid()` DDL is present.

**Recommendation:** preserve current behavior in F0: naive UTC/Python defaults
and only the existing server default. Any `timestamptz`, server-default, or
database-UUID change needs a separate approved decision.

**Implications:** changing time types shifts reporting; server defaults alter
direct-write behavior. **Approval question:** Should ORMP standardize on
`timestamptz`, database UTC defaults, and database UUID generation? **F0
blocker:** yes for changes; no for preservation.

### B4B-11 — Integrity versus performance indexes

**Behavior affected:** uniqueness, FK support, write cost, and query latency.

**Verified facts:** models define primary/unique indexes including
`uq_user_company`, settings/theme uniqueness, and ION uniqueness. Historical
scripts add username, audit/delete, review, and owner indexes with definitions
that are not all equivalent to the models.

**Recommendation:** F0 includes PKs, approved unique constraints, and indexes
required by approved FK policy. Defer company/date/status/reporting indexes to a
later performance revision after query-plan evidence. Do not use
`CREATE INDEX CONCURRENTLY` for empty-target integrity indexes.

**Approval question:** Which indexes are correctness requirements versus
workload optimizations? **F0 blocker:** only related integrity choices block.

### B4B-12 — Data migrations, role normalization, and backfills

**Behavior affected:** existing rows, authorization, settings, comments, and
compatibility.

**Verified facts:** `migrate_v2.py:run_migrations` updates legacy roles and
creates audit/delete structures. `migrate_v2_multitenant.py:migrate_multitenant`
uses `Base.metadata.create_all` and inserts `user_companies` rows from
`users.company_id`. `migrate_settings.py:run_migration` inserts default company
settings. `migrate_portal.py:migrate` adds owner/comments columns. Former
startup mutation code included schedule comment/backfill, account/index, delay,
and theme operations; Part A removed it. No source proves which ran anywhere.

**Recommendation:** F0 contains no DML. Use separate approved revisions with
preflight counts, duplicate/orphan checks, rollback/recovery plans, and explicit
authorization for roles, memberships, usernames, levels, settings, comments,
or ownership.

**Approval question:** Is the RDS staging database truly empty, and which exact
transformations are authorized if it is not? **F0 blocker:** yes for any DML;
no for a purely structural empty-target F0.

## Recommended design pending approval

Use a conservative structural F0: approved tables only; model-declared integrity
constraints; nullable/free-form fields where the repository has no closed
contract; no hidden DML; no unapproved application-wide FKs; and only required
integrity indexes. This is an engineering recommendation, not approval.

## B4B-01 Approved Username Policy

**Approved decision:** APPROVED — nullable usernames, lowercase normalization, and case-insensitive uniqueness using a partial unique index on lower(username). Existing data normalization and collision resolution require a separate approved migration.

**Approved behavior**

- `users.username` remains nullable; the current `String(100)` length is not changed by this decision.
- Generated usernames and user-supplied usernames are normalized to lowercase before storage.
- Username uniqueness is case-insensitive.
- The intended PostgreSQL enforcement is a unique functional index on `lower(username)` with the predicate `username IS NOT NULL`.
- Authentication continues to use email. This decision does not change login behavior.

**Model and legacy migration differences**

- `backend/app/models/user.py:User` currently declares `String(100), unique=True, nullable=True, index=True`. That metadata describes a regular column-level unique/index arrangement and does not express the approved functional partial index.
- `backend/alembic/versions/0001_add_engineer_account_fields.py:upgrade` creates nullable `VARCHAR(100)` and the regular `ix_users_username` index, which is case-sensitive and is preserved unchanged.
- `backend/app/migrate_review_tasks.py:run_migrations` creates the partial `idx_users_username` index on raw `username`; it is partial but still case-sensitive and is not equivalent to the approved `lower(username)` index.
- `backend/app/services/user_service.py:create_user_account` uses `normalize_name_for_username` for generated values, but currently trims supplied values without lowercasing them before storage. This is a source mismatch to be addressed only through a separately approved application change.

**Why the functional partial index is required**

An ordinary unique index on `username` permits values such as `Alice` and `alice` as distinct keys, so it cannot enforce the approved case-insensitive policy. The `lower(username)` expression compares the stored value case-insensitively, while the `username IS NOT NULL` predicate scopes enforcement to the optional, non-null usernames.

**SQLAlchemy metadata alignment requirement**

F0 design and the later application-model change must align SQLAlchemy metadata with the approved index, for example through a named `Index` using `func.lower(User.username)`, `unique=True`, and `postgresql_where=User.username.is_not(None)`, or an equivalent reviewed declarative definition. Conflicting regular `unique=True`/index declarations must be removed or otherwise reconciled. This task does not modify the model or create the index.

**Duplicate and normalization-collision preflight**

Before creating the approved index or changing stored values, a separately authorized preflight must identify case-folded duplicates, collisions produced by the approved normalization algorithm, overlength values, and invalid or empty normalized results. The data/index revision must abort without rewriting rows when conflicts exist. Existing usernames may be normalized or collision-resolved only by a separately approved, explicit data revision with an agreed recovery and audit plan.

**F0 and authentication boundaries**

F0 must not rewrite existing usernames, normalize existing data, or resolve collisions. F0 may create only the approved nullable structural column if it is needed for the fresh target; the functional partial unique index and any data correction require their own approved, preflighted step. Email login in `backend/app/routers/auth.py:login` remains unchanged.

**Status:** B4B-01 is approved as a policy. Implementation of application normalization, SQLAlchemy metadata alignment, the index, and any existing-data migration remains outside this document-only task.

## Blocking decisions and approval checklist

F0 design is blocked until owners confirm table scope, level representation,
roles/aliases, tenant authority, each FK/action, closed vocabularies, audit
type, timestamp/default/UUID policy, required indexes, and any data migration.

- [x] B4B-06 scope direction approved: complete current ORMP staging scope,
  subject to technical feasibility and documented feature limitations;
  technical readiness remains unresolved.
- [x] B4B-04 approved: preserve canonical roles and recognized legacy aliases;
  no F0 normalization, rewrite, backfill, enum, new role `CHECK`, permission
  change, or role-mapping change is authorized.
- [x] B4B-01 approved: nullable usernames, lowercase normalization, and case-insensitive uniqueness using a partial unique index on lower(username). Existing data normalization and collision resolution require a separate approved migration.
- [x] B4B-02 approved: nullable `VARCHAR(100)`, free-form values, exact preservation of existing data, no enum or database `CHECK`, and tier progression evaluation remains disabled.
- [x] B4B-03 approved: `audit_logs.old_values` and `audit_logs.new_values` use
  PostgreSQL `JSON`, matching the current SQLAlchemy model; no JSONB-specific
  indexes or structural-query requirements are approved. Audit retention and
  payload behavior remain unchanged.
- [x] B4B-05 approved: retain `users.company_id` as primary/default compatibility
  and `user_companies` as the multi-company authorization membership set;
  memberships may exist without a primary company.
- [ ] B4B-07 implementation readiness: all 49 relationship policies have approved user decisions, and source reconciliation, model/action alignment, nullability checks, orphan preflight, retention review, and separate implementation authorization have been completed. Do not check until all conditions are satisfied.
- [ ] Owners approve review, upload, skill, theme, status, and delay checks.
- [ ] Engineering approves timestamp, UUID, and default behavior.
- [ ] Engineering separates integrity indexes from performance indexes.
- [ ] Every DML has a named approver, preflight counts, recovery plan, and
  separate migration identity.
- [ ] F0 remains on the isolated `fresh_rds` lineage with no unapproved DDL/DML.

## Files inspected and confirmation

Graphify navigation was followed by static inspection of the four available
reports listed above; `backend/app/models/__init__.py` and the model files;
relevant services and schemas including `user_service.py`, `auth_service.py`,
`audit_service.py`, `company_theme_service.py`, `tier_progression_service.py`,
`weekly_review_service.py`, `schedule_service.py`, `missed_schedule_service.py`,
and ION services; all standalone migration scripts listed above; the legacy
revision; and `backend/alembic_fresh_rds/`.

Only this decision-register document was created. No application code, model,
migration, configuration, or existing report was modified. No database,
network endpoint, application, migration command, AWS resource, or secret was
accessed.
