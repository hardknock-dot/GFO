# GFO Phase 5H-B — Production Reconciliation and Deployment Preparation

Audit date: 2026-12-14

Status: **Preparation only — production remains NO-GO**

This plan is based on repository evidence and the supplied manual Vishay schema contract. No production connection, SQL execution, migration, schema change, data modification, permission change, or deployment was performed.

## 1. Evidence classification

### Confirmed repository facts

- Runtime SQLAlchemy uses `DATABASE_URL` from `backend/app/config.py:9-12,59` and `backend/app/database.py:15-25`.
- The backend Docker image starts Uvicorn only (`backend/Dockerfile:25`); it does not run Alembic.
- The legacy Alembic environment is `backend/alembic` and has one revision: `0001_add_engineer_account_fields`.
- The fresh-RDS lineage is `f0_core` → `f1_tenant_settings` → `f2_operational` → `f3_audit_requests` → `f4_ion_upload` → `f5_integrity` → `f6_engineer_site_transfer`.
- `backend/alembic_fresh_rds.ini:6-8` intentionally has no URL and requires explicit `ORMP_FRESH_RDS_*` runner configuration.
- `f6_engineer_site_transfer.py:20-97` creates the transfer table, adds the engineer/company unique constraint, composite engineer/site foreign keys, status/distinct-site checks, ordinary indexes, and a partial unique pending-request index.
- The current ORM represents the manually introduced site objects and fields, including nullable `Engineer.primary_site_id`, nullable `Schedule.site_id`, and nullable integer `Schedule.wafer_size`.
- Reports currently use local files and adjacent ownership sidecars under `backend/app/temp_reports` (`backend/app/routers/upload.py:40-60,1284-3984`).
- The repository contains no Render deployment manifest, migration job definition, CI workflow, or proof of persistent/shared report storage.

### Unverified production assumptions

- The production provider may be Supabase, but the deployed `DATABASE_URL` was not available for verification.
- Production may use the legacy, fresh-RDS, or an externally/manual-managed schema lineage.
- The supplied manual Vishay objects may exist in production, but their live definitions, triggers, owners, privileges, and data were not queried.
- `engineer_site_transfer_requests` may not yet exist in production; the repository migration explicitly states it has not been applied to production.
- The Render service may have a persistent disk or shared object storage configured outside this repository; that configuration was not accessible.

## 2. Migration reconciliation

### Lineage map

| Lineage | Parent chain | Head | Safe production conclusion |
|---|---|---|---|
| Legacy | `0001_add_engineer_account_fields` | `0001_add_engineer_account_fields` | Only select if live `public.alembic_version` and schema evidence prove this lineage. |
| Fresh-RDS | `f0_core` → `f1_tenant_settings` → `f2_operational` → `f3_audit_requests` → `f4_ion_upload` → `f5_integrity` → `f6_engineer_site_transfer` | `f6_engineer_site_transfer` | Only select if live version, target identity, catalog, and manual-object prerequisites prove this lineage. |
| Manual/external | Not represented by repository Alembic history | Unknown | Must be treated as a separate lineage until reconciled. |

No production parent revision is selected by this plan.

### Manual Vishay objects absent from both Alembic lineages

The following are not created by the legacy migration and are absent from `f0`–`f5`:

- `company_sites`;
- `fab_wafer_capabilities`;
- `user_site_access`;
- `engineers.primary_site_id`;
- `schedules.site_id`;
- the manually established `schedules.wafer_size` integer definition;
- associated site validation/audit triggers and indexes.

`f6` also does not create these prerequisites. It only references `company_sites` and relies on the composite uniqueness of `engineers(company_id, engineer_id)`.

### `f6` dependency map

Before any authorized execution could be considered, live verification must prove:

```text
companies
  └── engineers(company_id, engineer_id) + uq_engineers_company_engineer
       └── engineer_site_transfer_requests(company_id, engineer_id)

companies
  └── company_sites(company_id, site_id)
       ├── engineer_site_transfer_requests(company_id, source_site_id)
       └── engineer_site_transfer_requests(company_id, destination_site_id)

users
  ├── requested_by
  └── decided_by
```

Required preconditions include the two site rows for Vishay, matching composite keys, compatible user/company/engineer rows, and no duplicate data that would prevent `uq_engineers_company_engineer` or the partial pending-request index.

## 3. Repository-level `wafer_size` resolution

The repository has a real design conflict:

- ORM: `backend/app/models/schedule.py:33` declares nullable PostgreSQL `Integer`.
- Supplied manual contract: `schedules.wafer_size` is nullable integer.
- Fresh-RDS `f2_operational.py:71-77` defines the older field as nullable `String(50)`.

Recommended repository design:

1. Treat the Vishay production/manual contract and current ORM as authoritative for the feature: `Schedule.wafer_size` is nullable integer.
2. Preserve the existing free-text `fab_site`, `fab_city`, and `country` fields.
3. Do not silently alter the legacy migration or rewrite production data.
4. Prepare a separate, explicitly reviewed reconciliation migration only after live lineage and type evidence are confirmed.
5. Before any type correction, inventory non-numeric legacy values and define an approved conversion/exception policy. A blind `ALTER COLUMN ... USING` is not acceptable.
6. If production is confirmed to use the fresh-RDS `String(50)` definition, either retain a compatibility boundary until data is reconciled or prepare a reviewed forward migration; do not change the ORM back to string merely to hide the mismatch.

This is a design decision, not a production migration authorization.

## 4. Schema reconciliation matrix

| Object / column | ORM definition | Legacy migration | Fresh-RDS migration | Supplied manual contract | Expected production verification | Recommended correction if mismatch confirmed |
|---|---|---|---|---|---|---|
| `company_sites.site_id` | UUID PK (`company_site.py:15`) | None | None | UUID PK | Type, PK, owner, default | Reconcile manually; do not recreate. |
| `company_sites.company_id` | UUID, indexed FK (`company_site.py:17-21`) | None | None | UUID NOT NULL to companies | FK action, index, privilege | Add only through approved reconciliation if absent. |
| `company_sites.site_code/site_name/country` | VARCHAR lengths, required | None | None | code 30, name 150, country 100, required | Exact lengths/nullability | Correct only after catalog comparison. |
| `company_sites.city/is_active/created_at/updated_at` | Nullable city, active flag, timestamp defaults | None | None | Established nullable/default contract | Defaults and timestamp type | Align ORM or prepare forward reconciliation; never assume. |
| `company_sites` unique/index objects | Named composite uniques and company index (`company_site.py:46-48`) | None | None | `uq_company_sites_company_code`, `uq_company_sites_company_site`, company index | Exact names/columns/partialness | Preserve existing names; add only if confirmed absent and approved. |
| `fab_wafer_capabilities.site_id` | UUID FK/index | None | None | Required site FK | FK action, index | Reconcile only if missing. |
| `fab_wafer_capabilities.wafer_size_mm` | Required integer with 200/300 check | None | None | Required integer, `IN (200,300)` | Type/check/index | Correct constraint/type only after live verification. |
| `fab_wafer_capabilities` uniqueness | Named unique `(site_id, wafer_size_mm)` | None | None | `uq_fab_wafer_capabilities_site_size` | Exact constraint | Preserve existing object; no duplicate creation. |
| `user_site_access.user_id/site_id` | Required UUID FKs/indexes | None | None | Required, RESTRICT actions | FK actions, RLS, grants | Reconcile against live trigger/RLS behavior. |
| `user_site_access.access_level` | VARCHAR/check (`user_site_access.py:42-43`) | None | None | VARCHAR(10), READ/WRITE check | Type/check/default | Preserve trigger semantics; do not add app-side duplicate audit writes. |
| `user_site_access.is_active/actors/timestamps` | ORM fields and defaults (`user_site_access.py:24-40`) | None | None | Established actor/timestamp contract | Defaults, nullability, FK actions | Align only through approved reconciliation. |
| `user_site_access` unique/index/trigger objects | ORM unique `(user_id, site_id)`; triggers not in repo | None | None | `uq_user_site_access`, validation/audit triggers | Exact indexes, trigger definitions, function security | Confirm trigger writes and runtime privileges before deployment. |
| `engineers.primary_site_id` | Nullable UUID composite FK (`engineer.py:13-40`) | None | None | Nullable UUID composite FK | FK action, index, orphan count | Add/reconcile only after checking invalid references. |
| `schedules.site_id` | Nullable UUID FK/index (`schedule.py:19-23`) | None | `f2` has no site field | Nullable site FK and validation trigger | FK, trigger, nullability, orphan count | Add/reconcile only if absent; preserve historical schedules. |
| `schedules.wafer_size` | Nullable integer (`schedule.py:33`) | None | `f2` nullable `String(50)` (`f2:71-77`) | Nullable integer | Live type and non-numeric data count | Use reviewed forward conversion or compatibility plan; never blind-cast. |
| `engineer_site_transfer_requests` core fields | ORM fields `engineer_site_transfer_request.py:23-57` | None | `f6:25-55` | Proposed transfer-request contract | Table, types, nullability, defaults | Verify existence; execute only under separately approved lineage plan. |
| Transfer composite FKs/checks | ORM `:78-104` | None | `f6:56-85` | Company/site consistency, distinct sites, valid statuses | Constraint names/actions/check definitions | Preserve existing objects; reconcile drift explicitly. |
| Transfer indexes | ORM `:105-114` | None | `f6:87-97` | Pending uniqueness and lookup indexes | Exact index predicates and names | Verify duplicate pending rows before any creation. |

## 5. Render and application deployment assessment

### Confirmed startup contract

- `backend/Dockerfile:25` launches `uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}`.
- `backend/Dockerfile:21-22` health-checks `/api/health` over loopback.
- `DATABASE_URL` and `JWT_SECRET_KEY` are required settings (`backend/app/config.py:12,26`).
- Alembic is not run during application startup.
- The report implementation writes `.xlsx` files and `.owner.json` metadata to a local relative directory.

### Deployment assumptions requiring evidence

- Render start/build commands and service type are not committed.
- Persistent disks, multi-instance routing, filesystem sharing, backup policy, and cleanup scheduling are unknown.
- Environment variables may be configured in Render, but their presence and values were not inspected.
- Health-check success proves process liveness, not database schema compatibility, runtime grants, or site authorization correctness.

## 6. Deployment-compatible report storage interface

Do not choose a provider yet. Define an abstraction with these operations:

```text
create_report(owner, company, generation_site_scope, bytes, created_at, expires_at)
  -> opaque_report_id

get_report_metadata(opaque_report_id)
  -> owner, company, generation_site_scope, created_at, expires_at, storage_key, status

open_private_report(storage_key)
delete_report(storage_key)
mark_expired(opaque_report_id)
```

Required properties:

- opaque random report ID unrelated to filesystem names;
- private report bytes;
- durable ownership metadata;
- current company/site authorization check at download time;
- expiry and cleanup state;
- atomic metadata/file creation or a recoverable pending state;
- no public directory listing;
- no credentials or report contents in logs;
- support for multiple backend instances.

The current local sidecar implementation is a development-compatible adapter, not a production storage guarantee.

## 7. Deployment checklists

### Database verification

- [ ] Obtain sanitized identity: `current_user`, `session_user`, `current_database()`, server/cluster identity.
- [ ] Confirm the schema and `public.alembic_version` location.
- [ ] Read version rows and map to exactly one repository lineage.
- [ ] Verify all manual Vishay objects, types, constraints, indexes, triggers, owners, privileges, and RLS policies.
- [ ] Verify `engineer_site_transfer_requests` existence and exact definition.
- [ ] Verify `schedules.wafer_size` type and non-numeric data count.
- [ ] Record evidence artifact and query timestamp without exporting application records.

### Runtime role verification

- [ ] Identify the actual role used by the Render `DATABASE_URL`.
- [ ] Verify SELECT/INSERT/UPDATE/DELETE privileges for required tables.
- [ ] Verify sequence/default privileges where UUID or generated values require them.
- [ ] Verify trigger-function execution and audit-log insertion path.
- [ ] Verify RLS policies, if enabled, under the runtime role.
- [ ] Do not substitute SQL Editor privileges for runtime-role evidence.

### Report storage

- [ ] Choose and approve a durable multi-instance storage adapter.
- [ ] Store ownership metadata durably with generation site scope and expiry.
- [ ] Confirm private access and download-time authorization.
- [ ] Test expiry, cleanup, missing metadata, missing bytes, and cross-instance download.
- [ ] Define retention, backup, and incident cleanup procedures.

### Backend deployment

- [ ] Confirm Render build/start/health-check settings.
- [ ] Configure only approved runtime secrets through Render secret management.
- [ ] Confirm no startup migration command is present.
- [ ] Run startup/import checks in a non-production environment.
- [ ] Confirm runtime logs do not emit credentials, URLs, report contents, or sensitive database errors.
- [ ] Perform smoke tests against an isolated database matching the verified schema.

### Frontend deployment

- [ ] Confirm Vercel build uses the intended backend API origin.
- [ ] Confirm no frontend secret is required for database access.
- [ ] Verify site selection is presentation-only and backend authorization remains authoritative.
- [ ] Verify Vishay site access, transfer, schedule, report, and upload error states.
- [ ] Confirm LAM/Axcelis routes and company selection remain unchanged.

### Vishay role/site smoke tests

- [ ] Main/Global Admin sees authorized Vishay sites and both-site records.
- [ ] Manager/Company Admin sees both Vishay sites with intended write access.
- [ ] Client and Viewer are read-only.
- [ ] Fab Manager/Ops Executive see only explicitly assigned active sites.
- [ ] VNL cannot read or mutate VSIG-only records; VSIG cannot read or mutate VNL-only records.
- [ ] Empty site scope returns no Vishay operational records.
- [ ] Schedule site authorization is independent of engineer primary site.
- [ ] Pending transfers do not change access; approved transfers do not rewrite history.
- [ ] Upload rows and generated reports enforce current site scope.

### Rollback and forward correction

- [ ] Take an approved backup/snapshot before any production DDL.
- [ ] Confirm the concrete current revision and selected lineage first.
- [ ] Generate and review SQL offline; do not use symbolic `head`.
- [ ] Prefer additive, nullable, non-destructive changes.
- [ ] Define forward correction for type/data mismatches before execution.
- [ ] Define how manually created objects are adopted without duplicate creation.
- [ ] Define application rollback compatibility; do not downgrade across manually owned objects without an ownership plan.
- [ ] Record post-change catalog evidence and version state.

## 8. Exact evidence required before deployment

The release cannot move to GO until the following sanitized evidence exists:

1. Authorized production identity and `public.alembic_version` snapshot.
2. Deployment record proving the Render service, command, environment, and runtime role source.
3. Full catalog matrix for the seven required Vishay objects/field groups and transfer table.
4. Runtime-role grants/RLS/trigger execution evidence.
5. Aggregate data-integrity report covering invalid references, inactive assignments, missing capabilities, duplicate pending transfers, and report orphan counts.
6. Approved report-storage design and multi-instance/expiry test results.
7. Reviewed migration/reconciliation SQL and explicit concrete parent, if any database change is approved.
8. Staging smoke-test evidence for all Vishay roles/sites plus LAM/Axcelis regression evidence.

## 9. GO / NO-GO criteria

### GO only if all are true

- One production lineage is proven by live version/schema evidence.
- No unresolved ORM/manual/live schema mismatch remains, or a reviewed forward correction is approved.
- Runtime role privileges and trigger/audit behavior are proven.
- Data-integrity counts are zero or have approved remediation decisions.
- Report files and ownership metadata are durable, private, and multi-instance safe.
- Render/Vercel configuration is evidenced and smoke-tested.
- Rollback/forward-correction procedures are approved.

### Current decision

**NO-GO. Do not deploy, stamp, upgrade, seed, or modify production.**

The plan intentionally does not select a production migration parent or claim that the release is deployment-ready.
