# Part B2.1 — ORMP schema decision preparation

Status: design and source-reconciliation report only. No database was contacted, no SQL was generated or executed, no migration was run, and no application source was changed for this report.

## Evidence classification

- **Verified from source**: directly present in the current repository.
- **Inferred**: derived from multiple source locations, but not proven against a live database.
- **Recommendation**: proposed design for the fresh RDS staging database.
- **Requires product approval**: changes behavior, authorization, retention, or compatibility.
- **Requires live DB verification**: cannot be established from source.

## 1. Repository and migration facts

### Alembic

Verified:

- `alembic.ini`: `script_location = %(here)s/backend/alembic`.
- `backend/alembic/versions/0001_add_engineer_account_fields.py`: the only revision visible in the repository. `revision = '0001_add_engineer_account_fields'`, `down_revision = None`.
- `0001_add_engineer_account_fields.upgrade()` adds `users.username` (`VARCHAR(100)`, nullable), regular unique index `ix_users_username`, `users.must_change_password` (`BOOLEAN`, non-null, server default `false`), and `users.temp_password_expires_at` (`TIMESTAMP`, nullable).
- `backend/alembic/env.py:get_safe_database_url()` permits only local hosts and database `ormp_staging`; `run_migrations_online()` independently checks `current_database()` and `inet_server_addr()` and rejects another database.
- `backend/requirements.txt` pins `alembic==1.20.0`.

No revision history proves that any live database has applied `0001` or any standalone script. That state requires the approved read-only inspector and a separately authorized target.

### Standalone migration inventory

| File/function | Schema effect | Data/authorization effect | Reconciliation concern |
|---|---|---|---|
| `backend/app/migrate_portal.py:migrate()` | Adds `users.engineer_id` → `engineers`, `schedules.owner_id` → `users`, `visa_details.owner_id` → `users`; creates three indexes; adds `visa_details.comments`. Uses `IF NOT EXISTS`. | None. | These objects may already exist, may differ in FK action/index definition, or may be absent. |
| `backend/app/migrate_fk_ondelete.py:fix_fk_constraints()` | Drops/recreates `schedules_owner_id_fkey` and `visa_details_owner_id_fkey` with `ON DELETE SET NULL`. | Changes deletion behavior. | Must not be replayed without inspecting existing constraint names/actions and product approval. |
| `backend/app/migrate_settings.py:run_migration()` | Creates `company_settings`; adds `users.avatar_url` and `users.goes_by`. | Inserts default settings for companies without a settings row and commits. | Seed is a data migration; concurrent/repeated execution and existing values require review. |
| `backend/app/migrate_v2.py:run_migrations()` | Calls `Base.metadata.create_all(bind=engine)`; creates `audit_logs` and `delete_requests` with indexes. The explicit audit DDL uses JSONB. | Maps `Global Admin`→`Main Admin`, `Company Admin`→`Manager`, `Resource Manager`→`Ops Executive`, `Field Engineer`→`Engineer`. | Broad `create_all` is not a controlled baseline; role mapping changes authorization and needs approval. |
| `backend/app/migrate_v2_multitenant.py:migrate_multitenant()` | Calls `Base.metadata.create_all(bind=engine)`. | Inserts missing `user_companies` rows for non-null `users.company_id`; commits. | Data backfill and broad DDL; current applied state is unknown. |
| `backend/app/migrate_review_tasks.py:run_migrations()` | Adds account fields with `IF NOT EXISTS`; creates partial unique `idx_users_username`; widens `engineers.level` to `VARCHAR(100)`; creates `review_tasks` and indexes. | None. | Duplicates `0001` account-field operations and conflicts with the model’s `String(20)` declaration. |

Part A removed the former startup DDL/DML block from `backend/app/main.py`; that block had included `Base.metadata.create_all`, schedule comment fields/backfill, deletion/account fields, indexes, delay validation, and a theme constraint. Those operations now need explicit inventory reconciliation, not automatic replay.

## 2. Model inventory and model/migration mismatches

The following is the current SQLAlchemy model inventory, verified from `backend/app/models/` and model registration in `backend/app/models/__init__.py`. `PY` means an ORM-side Python default; it is not a database server default.

| Table | Model facts relevant to baseline design |
|---|---|
| `companies` | `company_id` PK; `company_name`, `short_name`, `logo` required; `is_active` Python default `True`; timestamps nullable. |
| `users` | UUID PK; nullable `company_id`; nullable FK `engineer_id`; required `full_name`, `email`, `password_hash`, `role`; nullable unique `username`; `is_active` Python default `True`; `must_change_password` non-null Python default `False` and server default `false`; temporary-password timestamp nullable. |
| `engineers` | UUID PK; required `company_id`, `engineer_name`, `orbit_id`; `level` is nullable `String(20)`; mapped legacy names include `lam_id`, `primary_tool_type`, and `lam_experience`. `company_id` has no model FK. |
| `user_companies` | UUID PK; required FKs to `users` and `companies`, both `CASCADE`; indexed foreign-key columns; unique pair `uq_user_company`. |
| `company_settings` | UUID PK; unique required FK to `companies` with `CASCADE`; boolean settings and visa-days Python defaults. |
| `company_theme_settings` | UUID PK; unique required FK to `companies`; `theme_key` required, Python default `default`; no explicit delete action. |
| `audit_logs` | UUID PK; required `user_id`, nullable `company_id`; action/entity strings; nullable JSON `old_values`/`new_values`; timestamps Python default. No model FKs. |
| `bulk_uploads` | UUID PK; required company/uploader IDs, file/status/counter fields; Python counter defaults; no model FKs. |
| `delete_requests` | UUID PK; required requester/company/entity/reason/status; status Python default `PENDING`; no model FKs. |
| `engineer_deletion_requests` | Required company/requester FKs with `CASCADE`; engineer/reviewer FKs with `SET NULL`; status default `PENDING`. |
| `engineer_status_change_requests` | Same FK pattern; current status Python default `Active`, request status default `PENDING`. |
| `deployment_diary` | Required engineer/company FKs; nullable schedule FK; default delete action. |
| `review_tasks` | Required company/engineer FKs with `CASCADE`; nullable reviewer FK with `SET NULL`; status default `PENDING`; task type and tier fields. |
| `ion_skill_tools` | UUID PK; unique required tool name; active/order Python defaults. |
| `ion_skill_experiences` | Required engineer/company FKs with `CASCADE`; dates/notes. |
| `ion_skill_assessments` | Required experience/engineer/company/tool FKs; tool `RESTRICT`; skill range check `1..4`; unique `(experience_id, tool_id)`. |
| `schedules` | Required `engineer_id` without model FK; nullable senior-engineer FK and owner-user FK, both `SET NULL`; required support/country/start date; nullable status/comment fields. |
| `visa_details` | Required `engineer_id` without model FK; nullable owner-user FK `SET NULL`; required country; nullable comments and comment status. |
| `leaves` | Required engineer ID and nullable owner ID, with no model FKs. |
| `skills` | Required engineer ID, with no model FK. |
| `travel_arrangements` | Required schedule ID and nullable owner ID, with no model FKs. |
| `performances` | Required schedule ID and nullable owner ID, with no model FKs. |
| `missed_schedules` | Required schedule ID and nullable owner ID, with no model FKs; delay fields have no model check. |

### Confirmed mismatches and duplicate operations

1. `engineers.level` is `String(20)` in `backend/app/models/engineer.py`, while `backend/app/migrate_review_tasks.py:run_migrations()` alters it to `VARCHAR(100)`. `backend/app/services/tier_progression_service.py` also contains tier labels longer than 20 characters. This is unresolved; see the decision matrix.
2. `audit_logs.old_values` and `new_values` are SQLAlchemy `JSON` in `backend/app/models/audit_log.py`; `migrate_v2.py` explicitly creates them as JSONB. The target PostgreSQL type must be approved and aligned with the model/migration.
3. Account fields and the regular `ix_users_username` operation occur in `0001`; account fields also occur in `migrate_review_tasks.py`. The latter additionally creates a partial unique username index. The two index definitions are not equivalent and must not both be blindly applied.
4. `migrate_v2.py` and `migrate_v2_multitenant.py` both invoke `Base.metadata.create_all`; neither is a safe substitute for an explicit Alembic baseline.
5. Startup-only operations removed in Part A have no current Alembic revision in the visible history: schedule comment fields/backfill, deletion engineer ID, engineer avatar, missed-schedule delay fields/check, and theme constraint/index operations. Their actual target presence remains a live-database question.

## 3. Decisions requiring approval or baseline verification

### Username uniqueness and normalization

Verified:

- `backend/app/services/user_service.py:normalize_name_for_username()` lowercases, removes apostrophes, converts non-alphanumeric runs to periods, and falls back to `user`.
- `generate_unique_username()` checks `func.lower(User.username) == candidate.lower()` and appends a numeric suffix.
- `create_user_account()` performs the same case-insensitive check for a supplied username and stores it as supplied after trimming.
- `backend/app/routers/auth.py:login()` authenticates by exact `User.email`, not username.

Recommendation: store generated usernames lower-case and use a PostgreSQL partial unique index on `lower(username)` where `username IS NOT NULL`, after checking existing case-folded duplicates. Keep `username` nullable unless the product requires it for every account. This is a recommendation, not an approved behavior change. Product approval is required for changing supplied username casing, legacy collisions, or the login identifier.

Required live verification: count null usernames, case-insensitive duplicates, values longer than 100, and values that collide after normalization.

### Engineer level

Verified:

- `EngineerCreate` and `EngineerUpdate` accept free-form nullable `level` with no length or enumeration validator (`backend/app/schemas/engineer.py`).
- `tier_progression_service.py` defines five canonical labels, including `Level 4 - Master Technical Lead`, and writes a proposed tier to `Engineer.level` in `process_tier_review_task()` when approval is enabled.
- The evaluation feature is currently gated by `TIER_PROGRESSION_EVALUATION_ENABLED = False`.

Options requiring product approval:

1. Keep `VARCHAR(20)` and restrict labels/values to fit it; this conflicts with the defined tier labels.
2. Widen to `VARCHAR(100)` and retain free-form/legacy values, with a later normalization policy.
3. Introduce a separate approved level reference/enum and migrate existing values; this is a larger product and data change.

No option is selected silently. Before widening or constraining, inspect actual values and confirm whether legacy labels must remain readable.

### Audit JSON versus JSONB

Verified: `audit_service.py:sanitize_values()` stores sanitized dictionaries/lists and `get_audit_logs()` filters audit columns, action/entity/description, user name, and email; it does not filter `old_values` or `new_values`.

Options requiring approval:

- Keep JSON for exact current model alignment and compatibility.
- Standardize on PostgreSQL JSONB for native indexing/queryability and align the model and Alembic definition.

Recommendation: use JSONB only if the product wants future structural queries or indexing; otherwise retain JSON and avoid an unnecessary type migration. In either case, preserve `sanitize_values()` behavior and verify serialization against representative non-sensitive payload shapes.

### Canonical roles and authorization

Verified canonical constants in `backend/app/services/auth_service.py` are `Main Admin`, `Manager`, `Ops Executive`, `Engineer`, `Viewer`, and `Client`. Compatibility aliases remain in the same file and `backend/app/services/user_service.py`: `Global Admin`, `Company Admin`, `Resource Manager`, `Field Engineer`, plus `CLIENT` handling. `migrate_v2.py` contains a historical role mapping. `admin_service.py` still counts legacy aliases.

Recommendation: treat the first six as the proposed canonical vocabulary and retain aliases only through an explicitly approved compatibility migration. Do not add a database enum/check constraint until product confirms whether clients or existing data still send aliases. Role mapping changes authorization and therefore requires product-owner and security approval.

### Tenant model

Verified:

- `users.company_id` is read and written by `user_service.py:create_user_account()`, login responses, admin updates, and many service queries.
- `user_companies` is read by `auth_service.py:get_user_authorized_company_ids()`; for non-main admins it is combined with `users.company_id`, while main admins receive all active companies.
- `auth_service.py:enforce_company_isolation()` is the application authorization boundary.

Recommendation: use `user_companies` as the multi-company authorization set and retain `users.company_id` as primary/default or legacy compatibility until a product-approved deprecation and backfill exist. Do not remove or make `users.company_id` non-null in this phase. A database RLS design is not present in source and would require a separate security decision.

### Tables to include in fresh staging

Verified application usage requires the following groups if their current routers/features are deployed: core identity/company tables; operational tables (`engineers`, `schedules`, `skills`, `visa_details`, `leaves`, `travel_arrangements`, `performances`, `missed_schedules`); `audit_logs`; `delete_requests`; `company_settings`; `company_theme_settings`; `bulk_uploads`; `user_companies`; request tables; and ION tables (`ion_skill_tools`, `ion_skill_experiences`, `ion_skill_assessments`). `review_tasks` is registered and used by review/tier services and the current feature routes, although tier evaluation is gated.

Final inclusion is a deployment-scope decision. Excluding a table that an enabled router imports or queries is not safe. Product must confirm whether gated or unfinished features are included in the staging release.

## 4. Constraints, statuses, and themes

Verified source values and checks:

- `missed_schedules.delay_responsible` was constrained by the removed startup block to `NULL`, `Engineer`, or `Operations Team`; the model itself does not declare the check.
- `backend/app/schemas/company_theme.py:ALLOWED_THEME_KEYS` defines `lam`, `axcelis`, `vishay`, `default`, `cobalt`, `emerald`, `copper`, and `amethyst`; `company_theme_service.py:get_or_create_company_theme()` falls back to `default` or an initial company map.
- `ReviewTask.status` comments and `tier_progression_service.py:process_tier_review_task()` use `PENDING`, `APPROVED`, `REJECTED`, and `DEFERRED`.
- Deletion/status-request models use `PENDING`, and service paths include approval/rejection workflows. Exact live values and historical case variants still require baseline verification.
- Engineer and schedule statuses are free-form strings in the models and are assigned across routers/services; no single database enum is verified.

Recommendation: do not add status/theme checks until product approves the closed vocabulary and a baseline shows no out-of-vocabulary values. If approved, use a separate revision per constraint family and a preflight data check; do not hide coercion in a schema migration.

## 5. Foreign-key decision matrix

Already present and source-verified: `user_companies`, `company_settings`, `company_theme_settings`, `deployment_diary`, request tables, `review_tasks`, ION tables, `users.engineer_id`, `schedules.senior_engineer_id`, `schedules.owner_id`, and `visa_details.owner_id` (the latter three were also created by `migrate_portal.py` in some histories).

Application-enforced relationships without model FKs include:

| Relationship | Evidence / risk | Recommendation |
|---|---|---|
| `users.company_id` → `companies` | Used as primary scope; nullable for main-admin/all-company behavior. | Consider FK with `SET NULL`/`NO ACTION` only after orphan count and deletion policy approval. |
| `engineers.company_id` → `companies` | Every authorization helper derives engineer scope from it; model has no FK. | Add only after orphan check; choose delete behavior with product approval. |
| `schedules.engineer_id` → `engineers` | Used by schedule authorization; engineer deletion services perform manual cleanup. | Baseline orphans first; FK/delete action must match manual deletion semantics. |
| `visa_details.engineer_id`, `leaves.engineer_id`, `skills.engineer_id` → `engineers` | Authorization follows these IDs; no model FKs. | Add only after orphan checks and retention/deletion approval. |
| `missed_schedules.schedule_id`, `performances.schedule_id`, `travel_arrangements.schedule_id` → `schedules` | Services traverse these relationships for authorization and reporting. | Baseline orphans; likely `NO ACTION` or explicit archival behavior, not assumed cascade. |
| `owner_id` columns → `users` | Some owner FKs already use `SET NULL`; others are absent. | Standardize only after owner deletion semantics are approved. |
| `audit_logs.user_id/company_id` → `users/companies` | Audit retention may need to survive user/company deletion. | Prefer retention-preserving behavior, but require compliance/product approval. |
| `bulk_uploads` and `delete_requests` ownership IDs | Operational/audit history, currently no model FKs in several cases. | Add only after retention and orphan baseline review. |

No FK should be added by assumption. Every candidate requires aggregate orphan counts and a chosen delete action before implementation.

## 6. Defaults, timestamps, UUIDs, and indexes

Verified:

- Most defaults are Python/ORM defaults (`uuid.uuid4`, `datetime.utcnow`, booleans, counters, statuses). Only `users.must_change_password` visibly has a server default in the model.
- Timestamps use naive `DateTime` and ORM `onupdate`; no database trigger or timezone-aware type is declared in source.
- UUIDs are generally generated by the application; source contains no `gen_random_uuid()`, `uuid-ossp`, or other UUID extension DDL.
- Existing explicit index definitions are limited to model indexes/uniques, plus standalone-script indexes. `0001` has a regular unique `ix_users_username`; the standalone review-task script has a partial unique username index.

Recommendation: retain current nullability and Python-default semantics for the first baseline unless product approves server-default/timezone changes. If database-side defaults are desired, introduce them deliberately and test direct SQL writers. Do not assume extensions or database triggers exist.

Query-driven index recommendations (not current schema facts):

- `users`: case-insensitive email lookup (the unique email index may not cover `lower(email)`), role/company filtering, and approved case-insensitive username uniqueness.
- `engineers`: `company_id`, `orbit_id`, email, and approved level/status filters.
- `schedules`: engineer/date/status/owner access patterns.
- Operational child tables: foreign-key columns used by authorization and reporting.
- `audit_logs`: company/time, entity, action, and user filters.
- `review_tasks`: company/engineer/status/task type.
- ION tables: company/engineer/tool relationships.

Index selection must be confirmed against query plans and representative staging data. The model metadata alone is not a workload benchmark.

## 7. `create_all()` scope and baseline strategy

Verified: `migrate_v2.py:run_migrations()` and `migrate_v2_multitenant.py:migrate_multitenant()` call `Base.metadata.create_all(bind=engine)`. Because `Base.metadata` is populated by imported model modules, the call can create every currently registered table in that metadata at execution time; source inspection cannot prove which modules were registered in each historical invocation without executing it. It is therefore not a reliable historical schema record.

For an existing database, do not run a fresh branch from revision zero blindly. First collect, using the approved read-only inspector, the `alembic_version` value if present, table/column/type/default/nullability metadata, constraints, indexes, and the allowlisted aggregate counts. Compare that report with each standalone effect and the proposed canonical schema.

If the database has no trusted Alembic version but its schema matches a reviewed canonical baseline, use an explicit baseline/stamp procedure approved by the owner; do not replay DDL merely because a revision is absent. If the schema is mixed or uncertain, create additive, preflighted reconciliation revisions in a rehearsal database and stop on conflicts. Never use `upgrade heads` as a shortcut when multiple heads or a legacy branch may exist.

The existing `backend/alembic/env.py` local/staging guard must remain unchanged for local staging. A future AWS migration runner must be a separately authorized deployment mechanism with an explicit target-identity check; relaxing the local guard is not part of this design.

## 8. Proposed Alembic dependency order

This is a design order, not an instruction to create or execute revisions.

1. Preserve `0001_add_engineer_account_fields` unchanged as the historical root.
2. Establish a reviewed canonical fresh-RDS baseline branch that explicitly creates the approved core schema and includes only approved account-field definitions. It must not silently depend on standalone scripts.
3. Add additive schema revisions in dependency order: companies/identity; tenant junction and settings; engineers/operational tables; audit/delete/request tables; ION/review tables; approved indexes and constraints.
4. Add separate data revisions only after schema revisions and preflight checks: role mapping, `user_companies` backfill, settings seeding, schedule comment backfill, username normalization, or any engineer-level conversion. Each must be separately reviewable and product-approved.
5. Add optional FK/check/index hardening revisions only after the metadata/orphan report and delete semantics are approved.
6. Keep legacy and canonical histories separate until their post-states are proven equivalent. A merge revision is not justified from repository source alone; it would require a reviewed mapping of duplicate operations and a known applied revision state.

The exact revision identifiers and branch syntax should be chosen when implementation starts after the live baseline. Alembic revision files must not be rewritten to manufacture a history that was not observed.

## 9. Product and authorization decisions

The following require company/product-owner approval before migration implementation:

1. Username requiredness, case-folding, supplied-name normalization, collision policy, and whether login may ever use username.
2. `engineers.level`: keep 20, widen to 100, or replace with a controlled reference/enum; treatment of legacy values.
3. JSON versus JSONB for audit payloads and whether payload querying/indexing is a requirement.
4. Canonical roles, legacy alias retention, role mapping, and authorization compatibility period.
5. Whether `user_companies` is the authoritative membership model and what `users.company_id` means going forward.
6. Which gated/unfinished features and tables are in the first AWS staging release.
7. Status/theme vocabularies and whether database checks are desired.
8. FK addition and every `ON DELETE` action, especially for audit/history rows and engineer/schedule children.
9. Timestamp timezone policy, server-default policy, UUID generation policy, and required direct-SQL behavior.
10. Data migrations that alter roles, ownership, company membership, usernames, settings, schedule comments, or engineer levels.
11. Production migration authorization: named approver, change ticket, backup/restore evidence, rehearsal requirement, maintenance window, and rollback authority.

## 10. Questions not answerable from repository source

- Which standalone scripts, Alembic revisions, or startup statements have actually run against Supabase or any other database?
- What is the live schema, index/constraint definition, `alembic_version`, row count, orphan count, duplicate count, or data distribution?
- Which database objects were created by historical `create_all()` calls?
- What are the company-approved role, engineer-level, status, theme, retention, and delete policies?
- Is the target deployment expected to include all currently registered routers/features, including review, ION, and bulk-upload paths?
- What is the approved AWS database identity, endpoint/role policy, backup/restore procedure, and migration approver?
- Does the target require database RLS, audit immutability, or compliance-specific retention? No such database policies are declared in the repository.

## 11. Proposed Part B3 sequence

1. Obtain written approval for the product decisions above and define the fresh-RDS feature scope.
2. Provision no resources as part of this report; when authorized, create an isolated RDS staging target and a dedicated read-only inspection credential.
3. Run the already-designed inspector only against that explicitly approved target; store a redacted schema/aggregate report separately from application logs.
4. Reconcile the report against the inventory in this document, especially `users.username`, `engineers.level`, audit JSON type, duplicate indexes, startup-only changes, and orphan FKs.
5. Design additive Alembic revisions with preflight checks and separate data revisions. Preserve existing revision files.
6. Rehearse on a disposable database snapshot/clone and verify application compatibility, rollback/restore, and authorization behavior.
7. Review the exact migration target and command with the named approver. Keep `backend/alembic/env.py` local protection unchanged.
8. Apply to AWS staging as an explicit deployment step, inspect again, then promote only after acceptance criteria and backup evidence are met.

## Source files inspected

This report was based on direct static inspection of: `alembic.ini`; `backend/alembic/env.py`; `backend/alembic/versions/0001_add_engineer_account_fields.py`; `backend/app/database.py`; `backend/app/config.py`; `backend/app/main.py`; all six standalone migration scripts under `backend/app/migrate_*.py`; all model files under `backend/app/models/`; `backend/app/services/user_service.py`, `auth_service.py`, `audit_service.py`, `company_theme_service.py`, and `tier_progression_service.py`; relevant routers and schemas; `backend/requirements.txt`; frontend role/theme files; and the Part B1 inspector source. Graphify was used for repository navigation before these source reads.

No files other than this report were modified. No database, network endpoint, application, migration, or migration script was contacted or executed.
