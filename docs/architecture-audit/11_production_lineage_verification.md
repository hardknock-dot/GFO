# GFO — Phase 2: Production Database and Alembic Lineage Verification

Audit date: 2026-12-11. This is a strictly read-only repository audit. No `.env` contents, credentials, connection URLs, production database, Alembic upgrade/downgrade/stamp/revision command, or database mutation was executed.

## Executive conclusion

The repository contains two intentionally separate Alembic lineages:

| Environment | Configuration | Script directory | Repository head | Production use confirmed? |
|---|---|---|---|---|
| Legacy/local staging | Root `alembic.ini` + `backend/alembic/env.py` | `backend/alembic` | `0001_add_engineer_account_fields` | No; only local `ormp_staging` is permitted by the guard. |
| Fresh-RDS | `backend/alembic_fresh_rds.ini` + `backend/alembic_fresh_rds/env.py` | `backend/alembic_fresh_rds` | `f5_integrity` | No; intended for an explicitly authorized migration job. |
| Backend runtime | `backend/Dockerfile` + `backend/app/database.py` | None invoked at startup | Not applicable | Runtime starts Uvicorn only. |

The actual production Alembic revision is **UNVERIFIED**. No committed metadata snapshot contains a live `public.alembic_version` result, and this audit did not connect to Supabase or any other database.

## 1. Deployment configuration

### Backend runtime

`backend/Dockerfile` copies `app`, installs `requirements.txt`, and starts:

```text
uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}
```

There is no `alembic upgrade`, `stamp`, or migration command in the image `CMD`. `docs/deployment/aws-staging.md` explicitly describes database migrations as a separate deliberate deployment step. Therefore the running backend process does not select or execute an Alembic lineage at startup.

### Database URL loading

`backend/app/config.py` loads the required `DATABASE_URL` setting from environment variables or the backend-relative `.env` file. The `.env` file itself was not read. `backend/app/database.py` passes `settings.DATABASE_URL` to SQLAlchemy `create_engine` and uses it for normal API sessions.

Confirmed configuration:

- Runtime database variable: `DATABASE_URL`.
- Runtime SQLAlchemy engine: `backend/app/database.py:15`.
- Required secret/configuration variables include `JWT_SECRET_KEY`; values were not displayed.
- No provider-specific runtime variable such as `SUPABASE_URL` is required by application configuration.

The backend can connect to Supabase if `DATABASE_URL` is configured with a Supabase PostgreSQL endpoint, but the repository does not prove the value or provider of the deployed runtime URL. Supabase is referenced by tests, docs, and naming, not selected by a hard-coded runtime provider switch.

### Frontend and deployment files

`vercel.json` configures the Vite frontend SPA rewrite only. No backend migration workflow, Render manifest, GitHub Actions workflow, Docker Compose file, Procfile, or CI deployment script was found in the indexed repository. `docs/deployment/staging.env.example` documents runtime variables and a separate fresh-RDS migration-job variable set, but is not proof that a deployment platform actually uses them.

`backend/alembic.ini` is absent. The root `alembic.ini` is the only legacy configuration file; `backend/alembic_fresh_rds.ini` is the separate fresh-RDS configuration.

## 2. Migration histories

### Legacy lineage

`alembic.ini` sets `script_location = %(here)s/backend/alembic`. The installed repository Alembic traversal reports:

```text
0001_add_engineer_account_fields (head)
parent: <base>
```

`backend/alembic/versions/0001_add_engineer_account_fields.py` has:

- `revision = 0001_add_engineer_account_fields`
- `down_revision = None`
- no branch label
- three `users` column additions and the `ix_users_username` index
- no table creation

`backend/alembic/env.py` imports application settings and metadata, but `get_safe_database_url()` rejects any target except PostgreSQL on local `localhost`, `127.0.0.1`, or `::1` with database name `ormp_staging`. The online path performs a second runtime identity check before running migrations.

The legacy graph has one root and one head. No duplicate or disconnected revision exists in the legacy directory.

### Fresh-RDS lineage

`backend/alembic_fresh_rds.ini` points exclusively to `backend/alembic_fresh_rds` and intentionally has no `sqlalchemy.url`. `backend/alembic_fresh_rds/env.py` requires explicit runtime variables for the database URL, expected database/environment/endpoint/server/system identity, and deployment attestation.

| Revision | Parent | Branch label | Creates/changes |
|---|---|---|---|
| `f0_core` | `None` | `fresh_rds` | `companies`, `users`. |
| `f1_tenant_settings` | `f0_core` | none | `user_companies`, `company_settings`, `company_theme_settings`, related indexes. |
| `f2_operational` | `f1_tenant_settings` | none | `engineers`, `schedules`, `skills`, `visa_details`, `leaves`, `travel_arrangements`, `performances`, `missed_schedules`. |
| `f3_audit_requests` | `f2_operational` | none | `audit_logs`, `delete_requests`, `engineer_deletion_requests`, `engineer_status_change_requests`, `deployment_diary`, `review_tasks`. |
| `f4_ion_upload` | `f3_audit_requests` | none | `ion_skill_tools`, `ion_skill_experiences`, `ion_skill_assessments`, `bulk_uploads`. |
| `f5_integrity` | `f4_ion_upload` | none | Integrity change: drops `fk_users_engineer_id_engineers`; no table creation. |

The fresh-RDS graph has one connected root and one head: `f5_integrity`. Its environment rejects symbolic targets such as `head`, `heads`, `base`, and `current`; it requires a concrete approved target and explicit initial-empty or incremental predecessor authorization. It rejects legacy ancestry and verifies the applied version row after execution.

### Migration commands evidenced by the repository

No committed deployment script invokes Alembic. The configuration implies these commands, but they were **not executed** during this audit:

```text
# Legacy/local only, subject to backend/alembic/env.py safeguards
alembic -c alembic.ini upgrade <concrete legacy revision>

# Fresh-RDS only, through the deliberate authorized runner and its required attributes
alembic -c backend/alembic_fresh_rds.ini upgrade <concrete fresh-RDS revision>
```

The fresh-RDS environment does not accept a generic `upgrade head` policy. A future runner must provide its explicit target/approval attributes as required by `env.py`.

## 3. Database connection source and deployment certainty

| Question | Evidence | Status |
|---|---|---|
| What URL does the application use? | `settings.DATABASE_URL` → `create_engine(settings.DATABASE_URL)`. | CONFIRMED from source; value intentionally not inspected. |
| Is the deployed backend configured for Supabase? | No provider-specific switch; tests/docs mention Supabase; runtime accepts generic PostgreSQL URL. | UNVERIFIED. |
| Is the current local environment staging? | Legacy migration/runtime safeguards require `ormp_staging` only, but this does not prove the local `.env` value. | UNVERIFIED. |
| Is production using legacy Alembic? | No production command or live version metadata found. | UNVERIFIED. |
| Is production using fresh-RDS? | Separate fresh-RDS contract exists; no job manifest or live version metadata found. | UNVERIFIED. |
| Does backend startup migrate? | Docker `CMD` starts Uvicorn only. | CONFIRMED: no startup migration command. |

## 4. Table-by-table schema comparison

The supplied table list is treated as owner-supplied evidence, not proof of live database state. ORM facts are from `backend/app/models`; migration facts are from fresh-RDS revisions and static migration tests. Live production equality is not verifiable without an authorized read-only metadata snapshot.

| Supplied table | ORM model | Repository migration creator | Comparison status |
|---|---|---|---|
| `audit_logs` | `AuditLog` | `f3_audit_requests` | ORM and migration both define it; JSON old/new values match repository contract. Live state UNVERIFIED. |
| `bulk_uploads` | `BulkUpload` | `f4_ion_upload` | ORM/migration present; company/uploader FKs are defined in migration and ORM. Live state UNVERIFIED. |
| `companies` | `Company` | `f0_core` | ORM/migration present; UUID key and company fields align. Live state UNVERIFIED. |
| `countries` | No model found | No fresh-RDS creator found | Supplied-only; absent from repository ORM/fresh lineage. Live presence UNVERIFIED. |
| `delete_requests` | `DeleteRequest` | `f3_audit_requests` | Present; polymorphic `entity_id` has no target FK by design. Live state UNVERIFIED. |
| `engineers` | `Engineer` | `f2_operational` | Present; ORM `company_id` lacks FK despite migration contract evidence. Live state UNVERIFIED. |
| `engineer_deletion_requests` | `EngineerDeletionRequest` | `f3_audit_requests` | Present; request/reviewer/company FK actions are represented. Live state UNVERIFIED. |
| `engineer_status_change_requests` | `EngineerStatusChangeRequest` | `f3_audit_requests` | Present; status fields are strings, not database enums. Live state UNVERIFIED. |
| `leaves` | `Leave` | `f2_operational` | Present; ORM `engineer_id` lacks FK while owner FK exists. Live state UNVERIFIED. |
| `missed_schedules` | `MissedSchedule` | `f2_operational` | Present; schedule RESTRICT and owner SET NULL contract. Live state UNVERIFIED. |
| `performances` | `Performance` | `f2_operational` | Present; ORM `schedule_id` lacks FK while owner FK exists. Live state UNVERIFIED. |
| `regions` | No model found | No fresh-RDS creator found | Supplied-only; absent from repository ORM/fresh lineage. Live presence UNVERIFIED. |
| `review_tasks` | `ReviewTask` | `f3_audit_requests` | Present; company/engineer/reviewer relationships in repository. Live state UNVERIFIED. |
| `schedules` | `Schedule` | `f2_operational` | Present; free-text country/city/site and nullable status. Live state UNVERIFIED. |
| `skills` | `Skill` | `f2_operational` | Present; free-text fab/wafer fields; ORM engineer FK absent. Live state UNVERIFIED. |
| `travel_arrangements` | `Travel` | `f2_operational` | Present; schedule RESTRICT and owner SET NULL. Live state UNVERIFIED. |
| `user_companies` | `UserCompany` | `f1_tenant_settings` | Present; indexed FKs and unique `(user_id, company_id)`. Live state UNVERIFIED. |
| `users` | `User` | `f0_core` plus legacy `0001` changes | Present; fresh lineage includes `engineer_id`; legacy adds account columns only. Live state UNVERIFIED. |
| `visa_details` | `Visa` | `f2_operational` | Present; engineer RESTRICT and owner SET NULL. Live state UNVERIFIED. |
| `company_settings` | `CompanySettings` | `f1_tenant_settings` | Present; unique company FK with CASCADE. Live state UNVERIFIED. |
| `deployment_diary` | `DeploymentDiary` | `f3_audit_requests` | Present; engineer/company FKs and nullable schedule SET NULL. Live state UNVERIFIED. |
| `company_theme_settings` | `CompanyThemeSettings` | `f1_tenant_settings` | Present; unique company FK with CASCADE in model. Live state UNVERIFIED. |
| `ion_skill_experiences` | `IonSkillExperience` | `f4_ion_upload` | Present; engineer CASCADE and company RESTRICT. Live state UNVERIFIED. |
| `ion_skill_tools` | `IonSkillTool` | `f4_ion_upload` | Present; unique tool name. Live state UNVERIFIED. |
| `ion_skill_assessments` | `IonSkillAssessment` | `f4_ion_upload` | Present; unique experience/tool and skill-level check. Live state UNVERIFIED. |

The supplied list has 25 names when counted literally, not 21: it includes the original core list plus `company_settings`, `deployment_diary`, `company_theme_settings`, `engineer_status_change_requests`, and the three ION tables as separate entries. The repository has 23 matching named ORM tables; `countries` and `regions` remain unmatched. This count discrepancy is a documentation discrepancy, not a live-schema conclusion.

Existing repository schema documentation under `docs/database/` and static tests under `backend/tools/` provide contract evidence, not a live snapshot. `backend/tools/inspect_db_metadata.py` is a read-only inspector with mock tests; no collected production result is committed.

## 5. Integrity conventions relevant to Vishay tables

### UUIDs

Models use PostgreSQL `UUID` columns. Some service-created IDs use application-side `uuid.uuid4()`/`uuid4()` defaults; not all primary keys declare a model default. The proposed site/assignment/capability/qualification models should use one explicit, reviewed UUID generation convention consistently with the selected migration lineage.

### Timestamps

The dominant convention is nullable or non-null `DateTime` with Python `datetime.utcnow` defaults and `onupdate=datetime.utcnow`; timezone-aware server timestamps are not the established model convention. Business assignment dates are `Date` values. New tables should document whether timestamps are required and preserve the existing UTC-naive convention unless a separate decision changes it.

### Foreign keys and delete actions

The repository uses explicit FK strings with actions such as `CASCADE`, `RESTRICT`, `SET NULL`, and migration-defined `NO ACTION`. New Vishay relationships should use explicit named constraints and avoid cascading away assignment history. Recommended baseline: company/site ownership `RESTRICT` or controlled `CASCADE` only where deletion is explicitly allowed; engineer/site references `RESTRICT`; approval/verifier users `SET NULL`; schedule/site `SET NULL` for historical compatibility if sites may be retired.

### Unique/index/check conventions

Examples include `uq_user_company`, `ion_skill_assessments_unique_tool_per_experience`, `ion_skill_assessments_level_check`, and indexed `user_companies` foreign keys. Status and role values are generally strings with application aliases, not database enums. New site design should add unique `(company_id, site_code)`, unique `(site_id, wafer_size)`, indexes for company/site and engineer/date lookups, date-order checks, and controlled assignment/status checks.

### Transactions and safeguards

Application services commonly create/update, call `db.commit()`, and call `db.rollback()` on errors. The legacy Alembic environment uses a transaction around `context.run_migrations()` after local identity checks. Fresh-RDS adds fail-closed target validation, database identity checks, catalog inventory checks, explicit predecessor validation, and post-run version verification. The new Vishay migration procedure should preserve those safeguards and use a single reviewed transaction per migration revision.

## 6. Recommended parent revision by target

| Target | Recommended parent | Reason |
|---|---|---|
| Existing legacy/local staging database | `0001_add_engineer_account_fields` | It is the only legacy head. Confirm the target is local `ormp_staging`; do not use this path for production based on current source. |
| Fresh-RDS database at current repository state | `f5_integrity` | It is the sole fresh-RDS head and the end of the connected `f0_core → … → f5_integrity` chain. |
| Unknown production database | **No safe parent can be selected** | First obtain an authorized read-only version/schema snapshot. |
| Fresh empty database | `f0_core` as the baseline, then the reviewed chain to `f5_integrity` | Only under the explicit initial-empty contract; do not stamp or infer state. |

Do not create a cross-lineage migration whose `down_revision` is `0001_add_engineer_account_fields` while using the fresh-RDS script directory, or vice versa.

## 7. Risks of the wrong lineage

- Applying the legacy path to a fresh-RDS database can omit the complete core/tenant/operational/audit schema and bypass fresh-RDS identity safeguards.
- Applying the fresh-RDS path to a legacy production database can fail closed, reject legacy ancestry, or imply a baseline that does not describe existing data.
- Treating `f5_integrity` as a universal production head is unsafe because it belongs only to the isolated fresh-RDS script directory.
- Replaying standalone scripts under `backend/app/migrate_*.py` is not equivalent to Alembic history; repository documentation identifies prior `create_all`, DDL, DML, and FK-repair scripts with possible drift.
- Assuming Supabase from test names or documentation can produce a false production conclusion; the runtime source is a generic `DATABASE_URL`.

## 8. Recommended execution procedure (future, not performed)

1. Obtain an approved read-only metadata export from the actual deployment target: database identity, `public.alembic_version`, table/column metadata, constraints, indexes, and relevant extensions.
2. Confirm the target identity independently before reading metadata; do not print the URL or secrets.
3. Match the observed version row and schema objects to exactly one repository lineage.
4. If no trustworthy version row exists, stop and perform a schema reconciliation; do not stamp a revision as a shortcut.
5. For a fresh-RDS target, use the explicit fresh-RDS runner variables and concrete approved target required by `backend/alembic_fresh_rds/env.py`; preserve initial-empty/incremental predecessor authorization.
6. For a legacy/local target, use only the root Alembic configuration and its local-staging guard; do not use it as proof of production compatibility.
7. Build the Vishay revision from the verified concrete parent, add new tables before nullable compatibility columns, and run migration-contract tests in an isolated environment.
8. Review generated SQL and a backup/rollback plan before any production execution. This audit did not generate or execute SQL.

## 9. Is a live read-only Supabase metadata check required?

**Yes.** It remains required to answer the central production question. The repository proves configuration contracts and expected migration definitions, but not the deployed database provider, current Alembic version, actual table set, actual column types/nullability, indexes, constraints, or historical drift. The live check must be authorized, read-only, identity-verified, and must return sanitized metadata only.

## 10. Explicit safety confirmation

- No production or Supabase connection was established.
- No database write, DDL, DML, Alembic upgrade, downgrade, stamp, or revision command was executed.
- No `.env` contents, database URL, password, JWT secret, API key, or token was displayed.
- No application code, model, migration, deployment configuration, or database was changed.
- Only this Markdown report was created for Phase 2.
