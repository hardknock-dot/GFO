# GFO / ORMP — Phase 3: Production Database Reconciliation

Audit date: 2026-12-11

Decision: **NO-GO**

This report is strictly repository-based. No production or Supabase connection, metadata query, migration, DDL, DML, or environment-secret inspection was performed.

## 1. Executive summary

The repository contains two separate Alembic environments:

- Legacy: root `alembic.ini` → `backend/alembic`, head `0001_add_engineer_account_fields`.
- Fresh-RDS: `backend/alembic_fresh_rds.ini` → `backend/alembic_fresh_rds`, head `f5_integrity`.

The repository does not prove which lineage is deployed to production. It also does not contain a sanitized production metadata snapshot, a committed deployment attestation, or an accessible external migration-job definition. Consequently, the production `public.alembic_version` row, live schema, PostgreSQL provider, and current database identity remain unverified.

No Vishay schema objects are present in the repository ORM or migration definitions. The five planned objects and the planned nullable engineer/schedule columns require a verified production parent before implementation.

The safe decision is **NO-GO** until authorized read-only metadata and deployment evidence establish the production target and lineage.

## 2. Evidence classification

- **VERIFIED**: facts directly present in repository files or static tests.
- **UNVERIFIED**: claims requiring deployment or database evidence not present here.
- **INFERRED**: behavior suggested by configuration but not proof of deployed behavior.
- **NOT ACCESSIBLE**: production state or external configuration unavailable to this audit.

No credentials, connection strings, tokens, personal records, or production rows were read or included.

## 3. Deployment configuration findings

### Frontend

`vercel.json` contains Vite SPA rewrites to `/index.html`.

Status: **VERIFIED repository configuration; deployed provider UNVERIFIED**.

### Backend

`backend/Dockerfile`:

- Copies `app` and installs `requirements.txt`.
- Starts Uvicorn with `app.main:app`.
- Healthchecks `/api/health`.
- Does not run Alembic or any migration script at startup.
- Does not copy the Alembic directories into the image as defined.

Status: **VERIFIED**.

The actual production backend provider is not established. No `render.yaml` or equivalent Render deployment manifest was found in the repository. No repository CI/CD workflow or migration-job manifest was found that proves an external migration execution path.

Status: **VERIFIED absent from repository; external configuration NOT ACCESSIBLE**.

### Runtime database configuration

`backend/app/config.py` loads required `DATABASE_URL` and `JWT_SECRET_KEY` settings from environment variables or the backend-relative `.env` file. `.env` contents were not read.

`backend/app/database.py:15-25` creates the runtime SQLAlchemy engine from `settings.DATABASE_URL` with pooling and PostgreSQL-oriented connection arguments.

Status: **VERIFIED source behavior; deployed value and provider UNVERIFIED**.

Supabase references in tests, comments, and documentation do not prove that production uses Supabase.

## 4. Production database identity

No authorized production metadata access was available. Therefore the following are **NOT ACCESSIBLE / UNVERIFIED**:

- Provider classification.
- Database name or sanitized identifier.
- Host or endpoint identity.
- PostgreSQL cluster/system identity.
- Current schema list.
- Production versus staging classification.
- Runtime database role.
- Existing database extensions.
- External deployment or migration-job identity.

The repository’s local staging guard in `backend/alembic/env.py` proves only what that guard would accept for a local target. It is not evidence about production.

## 5. Live Alembic revision and lineage

`public.alembic_version` was not queried.

The following are therefore unverified:

- Whether `public.alembic_version` exists in production.
- Which revision rows it contains.
- Whether it has one row or multiple rows.
- Whether the recorded revision belongs to either repository history.
- Whether production has a custom or drifted schema.

No live production migration parent can be selected safely.

## 6. Repository migration histories

### Legacy lineage

Files:

- `alembic.ini`
- `backend/alembic/env.py`
- `backend/alembic/versions/0001_add_engineer_account_fields.py`

Repository facts:

- `alembic.ini` points to `backend/alembic`.
- The configuration contains a placeholder `sqlalchemy.url`; the legacy `env.py` loads the application settings instead.
- `0001_add_engineer_account_fields` has no parent and no branch label.
- Current repository head: `0001_add_engineer_account_fields`.
- `backend/alembic/env.py` requires the local `ormp_staging` target and performs local identity checks.

Status: **VERIFIED repository lineage; production use UNVERIFIED**.

There is no `backend/alembic.ini` in the repository. The legacy configuration is the root `alembic.ini`.

### Fresh-RDS lineage

Files:

- `backend/alembic_fresh_rds.ini`
- `backend/alembic_fresh_rds/env.py`
- `backend/alembic_fresh_rds/versions/`

Verified chain:

```text
f0_core [branch label: fresh_rds]
  → f1_tenant_settings
  → f2_operational
  → f3_audit_requests
  → f4_ion_upload
  → f5_integrity
```

Current repository head: `f5_integrity`.

`backend/alembic_fresh_rds.ini` deliberately has no `sqlalchemy.url`. Its environment requires an explicitly supplied `ORMP_FRESH_RDS_DATABASE_URL` and separate target/identity authorization values. It uses `public.alembic_version` and contains fail-closed checks for target identity, version state, script directory, baseline, ancestry, catalog state, and a single connected head.

Status: **VERIFIED repository lineage; production use UNVERIFIED**.

The histories must not be merged or mixed.

## 7. Repository schema inventory and ORM comparison

Because live metadata was unavailable, the following is a repository inventory only. It is not a statement about the production database.

| Area | Repository evidence | Production status |
|---|---|---|
| `companies` | ORM `Company`; created by fresh-RDS `f0_core`. | NOT ACCESSIBLE |
| `users` | ORM `User`; nullable `company_id`, nullable `engineer_id`, role and active fields. | NOT ACCESSIBLE |
| `user_companies` | ORM `UserCompany`; unique `(user_id, company_id)`, cascading FKs. | NOT ACCESSIBLE |
| `engineers` | ORM `Engineer`; company-scoped, no `primary_site_id`. | NOT ACCESSIBLE |
| `schedules` | ORM `Schedule`; engineer-scoped, free-text `fab_site`, no `site_id` or `wafer_size`. | NOT ACCESSIBLE |
| `skills` | ORM `Skill`; generic/free-text qualification-adjacent fields. | NOT ACCESSIBLE |
| `audit_logs` | ORM `AuditLog`; JSON old/new values and nullable company/entity IDs. | NOT ACCESSIBLE |
| `countries` | No repository ORM model or fresh-RDS creator found. | NOT ACCESSIBLE |
| `regions` | No repository ORM model or fresh-RDS creator found. | NOT ACCESSIBLE |
| ION tables | ORM and fresh-RDS `f4_ion_upload` definitions exist. | NOT ACCESSIBLE |
| Vishay site tables | No repository ORM or migration definitions found. | NOT ACCESSIBLE |

Relevant repository-only differences and limitations:

- `Engineer` has no site FK or primary-site field.
- `Schedule` has no site FK or wafer-size field, although generic text fields exist in the current model/migration history.
- Existing `fab_site` is free text and must not be treated as a stable site identifier.
- Generic `skills` data must not be assumed to represent the planned Vishay skill matrix.
- `countries` and `regions` may exist in production even though they are absent from the repository contract.
- ORM and migration definitions cannot establish live drift without metadata comparison.

## 8. Vishay enhancement compatibility

The requested architecture is compatible in principle only after lineage and live schema verification.

Planned new tables:

1. `company_sites`
2. `fab_wafer_capabilities`
3. `engineer_site_assignments`
4. `user_site_access`
5. `vishay_skill_matrix`

Planned nullable changes:

- `engineers.primary_site_id`
- `schedules.site_id`
- `schedules.wafer_size`

The repository currently has none of these definitions. A future implementation must preserve the single Vishay company and represent VNL and VSIG as sites, not companies.

Compatibility requirements:

- Keep existing LAM and Axcelis company authorization unchanged.
- Keep Axcelis ION authorization tied to its existing company scope.
- Keep generic `skills` separate from `vishay_skill_matrix`.
- Treat engineer primary site and schedule site as separate concepts.
- Authorize a schedule using its own site; do not infer it from the engineer’s primary site.
- Require source and destination authorization for permanent engineer transfers.
- Apply all site checks in backend queries and object-level guards; frontend selection is not security.

## 9. Risks and unresolved questions

1. Applying `f5_integrity` or `0001_add_engineer_account_fields` without a live version row could target the wrong lineage.
2. The production database may contain a custom or externally managed schema.
3. `countries` and `regions` could be production-only reference tables.
4. The runtime role’s privileges on `audit_logs`, future site tables, and triggers are unknown.
5. Existing production may have objects not represented in either repository lineage.
6. A missing `site_id` backfill for existing Vishay engineers and schedules could deny access or produce unsafe implicit access.
7. Free-text historical `fab_site` values cannot safely be converted without an approved mapping.
8. Existing aliases such as `Global Admin`, `Company Admin`, `Resource Manager`, and `Field Engineer` must remain compatible unless separately approved.

Required evidence before implementation:

- Authorized read-only identity metadata from the actual production target.
- `public.alembic_version` existence and revision rows.
- Full sanitized catalog inventory for tables, columns, types, nullability, defaults, keys, constraints, indexes, checks, extensions, triggers, and relevant privileges.
- Explicit inspection of `companies`, `users`, `user_companies`, `engineers`, `schedules`, `skills`, `audit_logs`, `countries`, and `regions`.
- External deployment and migration-job attestation if those systems are outside the repository.

## 10. Recommended migration strategy

1. Do not run either migration environment against production yet.
2. Obtain an authorized, read-only metadata snapshot from the actual production target.
3. Verify database identity independently before reading schema metadata.
4. Read only `public.alembic_version` and PostgreSQL catalog metadata; do not export rows.
5. Compare the live schema to both repository histories and ORM definitions.
6. Select a parent only after the live revision and ancestry are confirmed.
7. If fresh-RDS is confirmed, the expected parent for a new Vishay revision would be `f5_integrity`, subject to live validation.
8. If the legacy lineage is confirmed, its repository head is `0001_add_engineer_account_fields`, but its local-only environment is not evidence that it is suitable for production.
9. Never mix the legacy and fresh-RDS histories.
10. Before any Vishay migration, approve site mapping, nullable backfill policy, trigger/privilege behavior, authorization tests, and rollback/forward-correction procedures.

## 11. Explicit go/no-go decision

**NO-GO.** Production lineage and schema are not sufficiently verified to select a migration parent or implement the Vishay enhancement.

This decision is based on missing authorized production evidence, not on an assumption that either lineage is wrong.

## 12. Safety confirmation

- No production or Supabase connection was established.
- No database records were read.
- No credentials, connection URLs, tokens, or secret values were displayed.
- No migration, upgrade, downgrade, stamp, revision, seed, schema creation, DDL, or DML command was executed.
- No application code or migration file was modified.
- Only the requested Markdown report was updated.
