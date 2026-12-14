# GFO Phase 5H-A — Production Environment Readiness Audit

Audit date: 2026-12-14

Status: **READ-ONLY repository audit; production verification unavailable**

No Supabase or Render connection was established. No credentials, `.env` contents, connection URLs, production rows, SQL mutations, migrations, Alembic commands, deployments, or permission changes were performed.

## Executive decision

**NO-GO for production deployment of the Vishay site-aware release.**

The repository-side implementation is locally testable, but the following production facts are not proven:

- which Alembic lineage and concrete revision production uses;
- whether `public.alembic_version` exists and what it contains;
- whether the manually created Vishay objects exactly match the ORM contract;
- whether `engineer_site_transfer_requests` exists in production;
- which PostgreSQL role the Render runtime uses and whether it can execute required triggers/audit writes;
- whether existing production rows satisfy site, capability, and transfer invariants;
- whether the Render runtime provides shared durable storage for report sidecars.

## 1. Verified repository environment

### Runtime configuration

| Area | Repository evidence | Status |
|---|---|---|
| Backend runtime URL | `backend/app/config.py:9-12,59` loads required `DATABASE_URL` from environment or `backend/.env`; `.env` contents were not read. | VERIFIED source behavior; deployed value UNVERIFIED |
| SQLAlchemy runtime | `backend/app/database.py:15-25` creates one engine from `settings.DATABASE_URL`, with pooling and `pool_pre_ping`. | VERIFIED |
| Runtime role | No `SET ROLE`, `SET SESSION AUTHORIZATION`, or role-switching code was found. The role is therefore the PostgreSQL identity encoded in the deployed `DATABASE_URL`. | Role identity UNVERIFIED |
| Backend startup | `backend/Dockerfile:25` starts Uvicorn only. It does not run Alembic. | VERIFIED |
| Health check | `backend/Dockerfile:21-22` calls local `/api/health`. | VERIFIED |
| Frontend | `vercel.json` contains a Vite SPA rewrite only. | VERIFIED; deployed Vercel project settings UNVERIFIED |
| Render manifest | No `render.yaml`, Render command, or Render migration job definition is present in the repository. | NOT VERIFIED |
| CI/CD | No `.github` workflow or repository migration job definition was found. | NOT VERIFIED |

The application accepts a generic PostgreSQL URL. Supabase is not selected by a hard-coded provider switch; a Supabase endpoint would work only if the deployed `DATABASE_URL` is configured accordingly. That deployed value is not available to this audit.

## 2. Migration lineage

### Repository lineages

| Environment | Configuration | Repository revisions | Repository head | Production use |
|---|---|---|---|---|
| Legacy | `alembic.ini` → `backend/alembic` | `0001_add_engineer_account_fields` with no parent | `0001_add_engineer_account_fields` | UNVERIFIED |
| Fresh-RDS | `backend/alembic_fresh_rds.ini` → `backend/alembic_fresh_rds` | `f0_core` → `f1_tenant_settings` → `f2_operational` → `f3_audit_requests` → `f4_ion_upload` → `f5_integrity` → `f6_engineer_site_transfer` | `f6_engineer_site_transfer` | UNVERIFIED |

`backend/alembic_fresh_rds.ini:6-8` deliberately has no `sqlalchemy.url`. Its environment requires explicit `ORMP_FRESH_RDS_*` target and identity variables. `backend/alembic_fresh_rds/env.py:538-567,704-734,801-815,1085-1128` contains fail-closed checks for a single head, target identity, version state, catalog state, and applied revision.

The repository does not contain a sanitized production `alembic_version` snapshot. Therefore the actual production lineage and revision cannot be identified. No migration parent is safe to select from repository evidence alone.

### Critical lineage/schema issue

The fresh-RDS chain does not create the Vishay site tables or site columns. `f6_engineer_site_transfer.py:25-97` creates `engineer_site_transfer_requests` and references:

- `company_sites(company_id, site_id)`;
- `engineers(company_id, engineer_id)`;
- the existing `users` and `companies` tables.

The repository migrations do not create `company_sites`, `fab_wafer_capabilities`, `user_site_access`, `engineers.primary_site_id`, or `schedules.site_id`. Those are treated as manually created production objects from supplied project evidence, not as verified live objects. Applying `f6` to a database without those prerequisites would fail or be unsafe.

## 3. Schema compatibility findings

The following comparison is repository-side only. “Supplied contract” means the manually established Vishay schema information provided in the project phases; it is not a live catalog result.

| Object/field | ORM / migration evidence | Supplied production contract | Readiness finding |
|---|---|---|---|
| `company_sites` | ORM: `backend/app/models/company_site.py:12-48`. No creator in either Alembic lineage. | UUID key, company/site identifiers, required code/name/country, nullable city, active flag, timestamps, named composite uniques. | ORM is aligned to supplied contract; live constraints, indexes, triggers, ownership, privileges UNVERIFIED. |
| `fab_wafer_capabilities` | ORM: `backend/app/models/fab_wafer_capability.py:12-31`. No creator in Alembic lineage. | UUID key, site, integer wafer size, created timestamp, `(site_id, wafer_size_mm)` unique, 200/300 check. | ORM is aligned to supplied contract; live object UNVERIFIED. |
| `user_site_access` | ORM: `backend/app/models/user_site_access.py:12-43`. No creator in Alembic lineage. | UUID key, user/site, READ/WRITE check, active flag, actor fields, unique `(user_id, site_id)`, RESTRICT FKs, existing audit/validation triggers. | ORM represents supplied fields; live trigger bodies and runtime insert privilege UNVERIFIED. |
| `engineers.primary_site_id` | ORM: `backend/app/models/engineer.py:13-40` uses nullable UUID and composite `(company_id, primary_site_id)` FK. | Nullable UUID with composite company/site relationship. | ORM aligned; live FK, nullability, indexes and existing values UNVERIFIED. |
| `schedules.site_id` | ORM: `backend/app/models/schedule.py:19-23` uses nullable UUID FK and index. | Nullable simple site FK; schedule validation remains database-owned. | ORM aligned to supplied contract; live trigger/FK behavior UNVERIFIED. |
| `schedules.wafer_size` | ORM declares nullable `Integer` at `schedule.py:33`. | Nullable PostgreSQL integer. | Potential lineage conflict: fresh `f2_operational.py:71-77` defines legacy `wafer_size` as `String(50)`. Manual production reconciliation is required before treating ORM and migration as compatible. |
| `engineer_site_transfer_requests` | ORM: `backend/app/models/engineer_site_transfer_request.py:23-115`; migration: `f6_engineer_site_transfer.py:25-97`. | UUID request, engineer/company/source/destination, effective date, requester/decision fields, status checks, distinct sites, one pending request per engineer, composite company FKs. | ORM and `f6` are substantially aligned. Live table, indexes, unique partial index, privileges and audit behavior UNVERIFIED. |

### Transfer-model details requiring live confirmation

- `f6` adds `uq_engineers_company_engineer` before creating the transfer table (`f6:20-24`). Its existence and compatibility with current production data are unknown.
- `status`, `requested_at`, `created_at`, and `updated_at` have application/ORM defaults or no default, but `f6` does not define server defaults (`f6:41-54`). The live defaults and timestamp semantics must be catalog-checked.
- The supplied production trigger inventory mentions site-access validation/audit triggers, not transfer-request triggers. Transfer audit behavior is therefore UNVERIFIED.

### Required read-only catalog verification

An authorized check must inspect `pg_catalog`/`information_schema` for each listed object and field, including:

1. `data_type`, `udt_name`, `is_nullable`, and `column_default`;
2. primary/foreign keys and `confdeltype` actions;
3. unique/check constraints and partial unique indexes;
4. all indexes and indexed column order;
5. trigger names, enabled state, and sanitized trigger/function definitions;
6. table owner and runtime-role privileges;
7. `public.alembic_version` existence, schema, and revision rows.

No such live result is present in the repository.

## 4. Runtime authorization and privileges

### Confirmed source behavior

- Runtime queries use the SQLAlchemy engine created from `DATABASE_URL`.
- No application code switches PostgreSQL roles.
- Site-access mutations derive actor IDs from the authenticated user and rely on the existing database trigger contract.
- Transfer approval uses application transaction/locking logic and updates engineer and request records atomically.
- Schedule and site operations use ordinary SQLAlchemy reads/writes; no repository grant statements establish PostgreSQL privileges.

### Unverified production requirements

The actual Render runtime role must be checked separately from any Supabase SQL Editor role. Required read-only privilege verification must establish whether the runtime role can:

| Operation | Required checks |
|---|---|
| Site reads | `SELECT` on `company_sites`, `fab_wafer_capabilities`, `user_site_access` as applicable. |
| Site-access mutations | `INSERT`/`UPDATE`/`DELETE` on `user_site_access`; permission to execute validation/audit trigger functions; ability to insert into `audit_logs` through the trigger path. |
| Transfer workflow | `SELECT`/`INSERT`/`UPDATE` on `engineer_site_transfer_requests`; `SELECT`/`UPDATE` on engineers; `SELECT` on companies/sites/users. |
| Schedule workflow | `SELECT`/`INSERT`/`UPDATE`/`DELETE` as required on schedules and dependent records. |
| Trigger execution | Trigger function execution and underlying audit-table insert privilege under the actual PostgreSQL security model. |

No production role name, grants, default privileges, RLS policy, trigger execution result, or audit insertion result was verified.

## 5. Production data integrity

No production records were read. The following checks remain mandatory and unresolved:

- engineers with non-null `primary_site_id` whose site is missing, inactive, or belongs to another company;
- schedules with non-null `site_id` whose site is missing, inactive, or belongs to another company/engineer company;
- Vishay sites without required wafer capabilities, especially VNL/VSIG 200mm and VSIG 300mm;
- duplicate `PENDING` transfer requests per engineer;
- transfer requests with mismatched company/source/destination relationships;
- user-site assignments for inactive or non-Vishay sites, users outside Vishay membership, or invalid READ/WRITE values;
- duplicate `(user_id, site_id)` assignments;
- audit-trigger failures or orphaned audit records;
- report ownership sidecars whose report file is absent, whose metadata is absent, expired, malformed, or references an invalid user/company/site;
- report files without sidecars and sidecars without report files.

These checks must be performed with sanitized aggregate counts and identifiers only as authorized. No automatic repair should be attempted as part of readiness verification.

## 6. Render deployment risks

Repository evidence does not establish the Render service plan, number of instances, persistent disk attachment, deployment hooks, or whether the backend filesystem is shared. The backend image runs Uvicorn only and creates report files under the relative path `backend/app/temp_reports` (`backend/app/routers/upload.py:40,1284-3984`).

The current report implementation writes:

- a temporary `.xlsx` report;
- an adjacent `.owner.json` sidecar containing creator, company, site scope, creation time, and expiry (`upload.py:41-60`).

This is safe only while the report and sidecar remain on the same durable, consistently addressed filesystem. Render deployments commonly involve ephemeral filesystems unless a persistent disk is explicitly configured; multiple instances can also have different local filesystems. A download routed to another instance may return 404 or, if storage handling diverges, create an ownership/availability inconsistency.

The repository contains no Render manifest proving persistent disk or shared storage. This is a deployment blocker for production report downloads.

## 7. Report storage recommendation

Before production deployment, replace local sidecar storage with one of the following approved designs:

1. durable object storage with private objects, short-lived signed download authorization, and database ownership metadata; or
2. a shared durable filesystem plus a durable ownership record and cleanup process.

The ownership record must retain creator, company, generation-time site scope, creation/expiry timestamps, report key, and deletion state. Download authorization must re-check current company/site access. Report bytes and metadata must not be exposed through a public bucket or guessed filename.

Do not select a provider or change deployment configuration in this audit.

## 8. Blockers and remediation order

1. Obtain an authorized, sanitized read-only production identity/catalog snapshot, including `current_user`, `session_user`, `current_database()`, server identity, schema, and `public.alembic_version`.
2. Confirm whether production is legacy, fresh-RDS, or externally/manual managed. Do not stamp either lineage.
3. Reconcile the manual Vishay objects against the ORM and the selected lineage, especially `schedules.wafer_size` type and prerequisites for `f6`.
4. Verify the actual Render runtime role and its table, sequence, trigger-function, and audit privileges; separately verify RLS policies if enabled.
5. Run sanitized production data-integrity count checks for site references, capabilities, assignments, pending transfers, and report metadata.
6. Approve a durable shared report-storage design and validate expiry/cleanup behavior across instances.
7. Only after those checks, prepare a reviewed deployment/migration procedure with an explicit concrete parent and rollback/forward-correction plan.

## 9. Final GO / NO-GO

**NO-GO.**

The repository implementation is not sufficient evidence of production readiness. The critical unknowns are external-state questions: live lineage, live schema, live data, runtime role privileges, and Render filesystem topology. No production changes were made, and no migration or database operation was executed.
