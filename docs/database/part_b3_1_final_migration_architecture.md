# Part B3.1 — Final ORMP fresh-RDS migration architecture

Status: implementation-ready specification for Part B4. Documentation only. No migration files, runner, application files, or configuration files were created or modified by this task.

## 1. Final decisions

1. The legacy lineage remains in `backend/alembic/` and keeps `backend/alembic/versions/0001_add_engineer_account_fields.py` unchanged.
2. The fresh-RDS lineage uses a separate future script directory: `backend/alembic_fresh_rds/versions/`.
3. F0 is the first real structural revision. It creates `companies` and `users`; there is no empty placeholder root.
4. F0 does not depend on legacy `0001` and contains the approved final account fields directly.
5. The fresh lineage uses the standard `alembic_version` table. The RDS database is separate, so a fresh-RDS-specific version table is unnecessary and would reduce standard Alembic compatibility.
6. The fresh lineage has one approved head. Releases target a concrete fresh-RDS revision, never generic `head` or `heads`.
7. Schema creation, integrity hardening, optional performance indexes, and data changes are separate migration classes.
8. No unresolved product decision is silently encoded. The choices listed in Section 10 remain release blockers until approved.

## 2. Final future directory layout

The following is the proposed Part B4 layout; it is not created in Part B3.1:

```text
backend/
  alembic.ini                         # existing legacy configuration; unchanged
  alembic/
    env.py                            # existing local-only environment; unchanged
    versions/
      0001_add_engineer_account_fields.py  # legacy root; unchanged
  alembic_fresh_rds.ini               # future fresh-RDS configuration
  alembic_fresh_rds/
    env.py                            # future isolated environment
    script.py.mako                    # future standard template copy
    versions/
      <F0_revision>_fresh_core.py
      <F1_revision>_fresh_tenant_settings.py
      <F2_revision>_fresh_operational.py
      <F3_revision>_fresh_audit_requests.py
      <F4_revision>_fresh_ion_upload.py
      <F5_revision>_fresh_integrity.py
      <P1_revision>_fresh_performance_indexes.py  # optional, after F5
      <D_revision>_approved_data_change.py         # separately approved
```

Revision IDs are deliberately placeholders. Part B4 must choose them without editing or renaming existing revisions.

### Template decision

The current `backend/alembic/script.py.mako` already contains `revision`, `down_revision`, `branch_labels`, and `depends_on`. The installed Alembic generic template provides the same required fields. A separate physical `backend/alembic_fresh_rds/script.py.mako` is required by a separate script directory, but no custom template behavior is necessary. Part B4 should copy the standard template and retain the branch-label fields; it must not add application imports or execution logic.

## 3. Final revision graph

```mermaid
flowchart LR
    LegacyRoot[backend/alembic/versions/0001_add_engineer_account_fields.py\nlegacy root, unchanged] --> LegacyHead[legacy head]

    F0[F0 fresh core\ncompanies + users\ndown_revision=None\nbranch_labels=fresh_rds] --> F1[F1 fresh tenant/settings\nuser_companies + settings + themes]
    F1 --> F2[F2 fresh operational\nengineers + operational tables]
    F2 --> F3[F3 fresh audit/requests\naudit + deletion + review tables]
    F3 --> F4[F4 fresh ION/upload\nION tables + bulk_uploads]
    F4 --> F5[F5 fresh integrity\napproved FKs/checks/unique indexes]
    F5 --> P1[P1 optional performance indexes]
    F5 --> D1[D approved data revision\nonly after approval]
    D1 --> FreshHead[fresh-RDS release head]
    P1 --> FreshHead
```

The graph is conceptual. The future repository must maintain one actual fresh-RDS head: if P1 and D1 are both introduced as parallel branches, they must be serialized or joined by a reviewed merge before release. The legacy graph is not an ancestor of F0.

## 4. F0–F5 responsibilities

All revisions below use explicit Alembic operations. None may call `Base.metadata.create_all()`, import `backend.app.main`, import the legacy environment, or perform unapproved DML.

### F0 — fresh core: companies and users

Purpose: establish the identity and tenant parent tables on an empty database.

Creates:

- `companies`: UUID PK; required company names/short name/logo; approved active flag and timestamp behavior.
- `users`: UUID PK; required identity/password/role fields; nullable `company_id`; nullable `engineer_id`; approved account fields `username`, `must_change_password`, and `temp_password_expires_at`; email uniqueness and approved timestamp/default behavior.

Preceding tables: none. `down_revision = None`.

Foreign keys and constraints:

- Include `users.company_id → companies.company_id` only if the product-approved delete behavior is known. Because `company_id` is nullable for all-company/main-admin behavior, it must not become non-null.
- Create no `users.engineer_id` FK in F0 because `engineers` is created in F2. Create the nullable column in F0 and add the FK only in F5 if approved.
- Apply only approved identity uniqueness. The case-insensitive username index remains unresolved until duplicate/normalization policy is approved; do not reproduce legacy `ix_users_username` blindly.

Indexes: PKs and approved email/identity uniqueness only. Query-performance indexes are excluded.

Data: none. No role mapping, username normalization, seed user, or password creation.

Downgrade/recovery: dropping F0 destroys every dependent table and is not an operational rollback for a populated database. The runner must treat downgrade as unavailable after data exists and use backup/restore or forward correction.

### F1 — fresh tenant relationships and company settings

Purpose: establish multi-company membership and company-level configuration.

Creates:

- `user_companies`: UUID PK, required FKs to `users` and `companies`, both with approved `CASCADE` behavior, indexes on both FK columns, and unique pair `uq_user_company`.
- `company_settings`: UUID PK, unique required FK to `companies` with approved `CASCADE`, settings columns and current ORM-default semantics.
- `company_theme_settings`: UUID PK, unique required FK to `companies`, theme key and timestamps.

Preceding tables: F0.

Constraints/indexes: only the model-defined uniqueness and FK support indexes. The closed theme vocabulary remains deferred unless approved and preflighted.

Data: no settings seed and no theme seed. The historical `migrate_settings.py:run_migration()` seed is a separate approved data revision.

Downgrade/recovery: removing settings or membership tables can remove authorization/configuration data; no downgrade is permitted after use without a tested restore plan.

### F2 — fresh engineers and operational tables

Purpose: create the primary operational domain.

Creates:

- `engineers`
- `schedules`
- `skills`
- `visa_details`
- `leaves`
- `travel_arrangements`
- `performances`
- `missed_schedules`

Preceding tables: F0; F1 is required if company settings/tenant objects are part of the same release, but the operational table DDL depends structurally on companies/users/engineers as applicable.

Foreign keys:

- Include model-declared FKs: `schedules.senior_engineer_id → engineers` with approved `SET NULL`, `schedules.owner_id → users` with approved `SET NULL`, and `visa_details.owner_id → users` with approved `SET NULL`.
- Do not add missing `engineer_id`/`schedule_id`/owner FKs merely because the columns exist. Those relationships are application-enforced and require orphan counts and delete-policy approval.
- `engineers.company_id` remains without a new FK until F5 approval and orphan verification.

Constraints: preserve current nullability and free-form status behavior. Do not add the historical delay check or theme-related operations here.

Indexes: PKs and indexes required to support declared unique/FK constraints only. Optional query indexes are excluded.

Data: none. No schedule comment backfill, owner backfill, or engineer-level normalization.

Level decision: use the product-approved type. The current model says `String(20)` while the historical script widens to `VARCHAR(100)` and tier labels exceed 20 characters. F2 cannot be finalized until this is approved.

Downgrade/recovery: operational tables may contain business records and relationships. Recovery is snapshot/restore or forward correction, not blind downgrade.

### F3 — fresh audit, deletion, and review/request tables

Purpose: create audit/history and approval workflows required by enabled application features.

Creates:

- `audit_logs`
- `delete_requests`
- `engineer_deletion_requests`
- `engineer_status_change_requests`
- `deployment_diary`
- `review_tasks`

Preceding tables: F0 and F2; F1 is required for company-scoped workflows.

Foreign keys: include the model-declared request, diary, and review-task FKs with their explicitly approved `CASCADE`, `SET NULL`, or default actions. Do not add audit FKs until retention/deletion semantics are approved.

Constraints: preserve the model-defined review-task unique/field behavior. Review statuses (`PENDING`, `APPROVED`, `REJECTED`, `DEFERRED`) remain application vocabulary until a product-approved database check exists.

Audit type: the model uses SQLAlchemy `JSON`; historical standalone DDL used JSONB. This remains a release-blocking decision. The F3 migration and model must use the same approved type.

Indexes: PKs and required uniqueness/FK support only. Add audit time/company/action indexes later if workload evidence supports them.

Data: no role mapping, deletion-request seeding, audit backfill, or review-task generation.

Downgrade/recovery: audit/history loss is not an acceptable routine downgrade. Preserve backup and recovery procedures before applying F3.

### F4 — fresh ION skill and bulk-upload tables

Purpose: create remaining feature tables after their referenced identity/engineer/company objects exist.

Creates:

- `ion_skill_tools`
- `ion_skill_experiences`
- `ion_skill_assessments`
- `bulk_uploads`

Preceding tables: F0 and F2; F1/F3 are required if the deployed feature scope uses tenant settings/audit workflows.

Foreign keys and constraints:

- Preserve ION FKs and `ion_skill_assessments_unique_tool_per_experience`.
- Preserve the `skill_level >= 1 AND skill_level <= 4` check.
- Apply bulk-upload ownership FKs only after approval; the current model does not declare them consistently.

Indexes: PKs, model-defined unique/index support, and required FK support only.

Data: no upload-history import, counter correction, or file migration.

Downgrade/recovery: do not drop feature tables once records or uploaded-file references exist without a tested restore/retention plan.

### F5 — approved integrity hardening

Purpose: apply only constraints that require all structural tables and a live preflight.

Candidate operations, each separately reviewable:

- approved case-insensitive unique username index, likely partial for nullable usernames;
- approved FKs for `users.company_id`, `users.engineer_id`, `engineers.company_id`, operational `engineer_id`/`schedule_id`, owner IDs, audit ownership, bulk-upload ownership, and request ownership;
- approved `ON DELETE` behavior;
- approved missed-schedule delay check;
- approved theme/status checks;
- approved `engineers.level` type/length change if not settled in F2.

Preceding tables: F0–F4.

Preflight: each operation must first verify duplicates, invalid values, or orphans and fail without partial coercion. Existing invalid data must be repaired by a separately approved data revision before the constraint is applied.

Indexes: integrity indexes only—PK, unique, and indexes required by approved FK/constraint policy. Optional performance indexes are not part of F5.

Data: excluded. F5 may read/preflight but must not silently rewrite rows.

Downgrade/recovery: constraint removal can weaken integrity and is not a routine recovery action. Prefer forward correction or restore.

## 5. Integrity versus performance indexes

### Required integrity indexes

Include in the structural or F5 revision when required for correctness:

- primary-key indexes;
- approved unique email index;
- approved unique `(user_id, company_id)` index;
- model-defined unique company settings/theme indexes;
- model-defined unique ION tool and experience/tool indexes;
- approved partial unique case-insensitive username index;
- indexes required by an approved FK policy where PostgreSQL workload/locking review confirms they are necessary.

These indexes are part of correctness and require the same release approval as their constraints.

### Optional performance indexes

Place in a later `P1` revision after F5 and after query-plan evidence. Candidates include company/tenant filters, engineer/schedule ownership and dates, audit time/company/entity, review-task status, and ION relationship lookups. They must not be used to mask an unresolved FK or uniqueness decision.

## 6. Future Alembic environment and configuration

### `backend/alembic_fresh_rds.ini`

Proposed settings:

- `script_location = %(here)s/backend/alembic_fresh_rds`
- no committed production connection URL;
- target URL supplied explicitly by the future authorized runner through a protected runtime mechanism such as `ORMP_FRESH_RDS_DATABASE_URL`;
- no fallback to `backend/alembic`, application settings, local `ormp_staging`, or `.env` values;
- logging configured so URLs, usernames, passwords, and driver exception text are not emitted.

The exact environment variable name is a future implementation decision; its value must never be committed, printed, or passed as a command-line argument visible in process listings.

### `backend/alembic_fresh_rds/env.py`

The future file must be standalone and must not import:

- `backend/alembic/env.py`;
- `backend.app.main`;
- `backend.app.database`;
- FastAPI routers/services;
- standalone migration scripts.

It may import Alembic/SQLAlchemy primitives and a future migration-local metadata declaration only if that declaration is strictly for migration support. Revisions must use explicit `op.create_table`, `op.add_column`, `op.create_index`, `op.create_foreign_key`, `op.create_check_constraint`, and corresponding explicit downgrade operations. It must never call `Base.metadata.create_all()`.

Required fail-closed checks:

1. Explicit target URL is present; missing configuration aborts.
2. Target URL is PostgreSQL and is not obtained from a legacy fallback.
3. Expected database name, environment, server/cluster identity, and centrally approved deployment identity are separately supplied and verified before migration inspection/application.
4. Unexpected target identity aborts before migration queries.
5. The selected script location is the fresh-RDS directory.
6. The current version table and revision ancestry pass the policy in Section 7.

The future AWS target identity is intentionally not invented here. It must be supplied by the authorized deployment owner and verified using an approved independent identity mechanism; `cluster_name` alone is insufficient.

### `backend/alembic_fresh_rds/script.py.mako`

Use a verbatim standard Alembic template copy containing `branch_labels` and `depends_on`. No custom import or runtime behavior is necessary. Its physical presence is required by the separate script directory, but it is not a security boundary.

### `backend/alembic_fresh_rds/versions/`

Contains only the fresh-RDS revisions. The baseline F0 has `down_revision = None` and `branch_labels = ("fresh_rds",)`. Every later revision must point to the immediately preceding approved fresh-RDS revision, unless a reviewed merge is explicitly authorized.

## 7. Version-table policy

### Standard table

Retain the standard `alembic_version` table. The target is a separate RDS database, so it does not share version state with the legacy environment. Standard Alembic tooling remains compatible, and the runner can inspect the normal version state without custom version-table behavior.

### Runner validation

Before applying a release, the future wrapper must:

1. Confirm the target database identity before reading migration state.
2. Read all rows from `alembic_version` using the fresh-RDS environment.
3. Verify every recorded revision resolves in the fresh-RDS script directory and belongs to the `fresh_rds` ancestry.
4. Require zero rows only for an explicitly verified empty new database.
5. Require exactly one row for a linear fresh-RDS database after F0. Multiple rows are not expected for the approved linear lineage.
6. Require the row to equal the approved predecessor for an incremental release, or a reviewed exact target state for a controlled rerun.

### Failure behavior

- Legacy `0001_add_engineer_account_fields` found: abort. Do not delete the row, stamp over it, or apply fresh-RDS revisions.
- Unknown revision: abort and preserve the database for investigation.
- Multiple version rows: abort; do not select one by ordering.
- Empty version table with non-empty/unverified schema: abort. Do not blindly stamp or rerun F0.
- Existing schema already matching the reviewed baseline but no version row: only a separately approved metadata comparison may authorize `stamp`; stamping is not schema creation.
- Unexpected fresh branch/head: abort until the graph is repaired and re-reviewed.

## 8. Exact future target-selection policy

The deployment wrapper must enforce all of the following:

1. The only approved script location is `backend/alembic_fresh_rds`.
2. The target must be a concrete reviewed revision ID from the fresh-RDS lineage.
3. The target must resolve to the expected branch label `fresh_rds` and have no legacy ancestry.
4. The script directory must contain exactly one fresh-RDS head at release time.
5. `head`, `heads`, `base`, branch-unqualified symbolic targets, and target lists are rejected.
6. `upgrade heads` is rejected even if Alembic would accept it.
7. The current `alembic_version` must be empty only for a verified empty database, or equal the exact approved predecessor for an incremental release.
8. The expected database identity and deployment identity must be present and independently verified.
9. A named approver must authorize the exact target after offline SQL review and backup/snapshot confirmation.
10. The wrapper must record the selected target and resulting version without recording credentials or raw connection URLs.

No live RDS identity, endpoint, ARN, or cluster identifier is assumed by this design.

## 9. PostgreSQL transactional considerations

- Ordinary PostgreSQL DDL in the fresh baseline should run in Alembic’s normal transaction so a failed structural revision rolls back as one unit where PostgreSQL permits.
- Keep each revision reasonably bounded; acquire the migration lock before the transaction begins, and configure reviewed statement/lock timeouts in the future runner.
- Do not use `CREATE INDEX CONCURRENTLY` for F0–F5 integrity indexes on an empty new database. It cannot run inside a normal transaction and would weaken atomicity.
- If a later `P1` performance revision requires `CREATE INDEX CONCURRENTLY`, isolate it in a separate explicitly reviewed revision using Alembic’s supported autocommit block, with a runner that verifies no active transaction, handles partial-index cleanup, and treats failure as a separate recovery event.
- Unique/integrity indexes must not be made concurrent merely for convenience; correctness and atomic failure take precedence.
- Foreign-key additions should use preflight orphan checks. PostgreSQL `NOT VALID`/later validation is an option only if approved for the specific deployment and documented in the revision; it must not hide invalid data.
- Downgrade is not the primary recovery plan for data or authorization changes. Use tested snapshot restore or a forward correction after incident review.

## 10. Security and target-identity safeguards

The future runner/environment must:

- receive target credentials through protected runtime injection;
- reject missing expected database identity, environment, and independently approved server/deployment identity;
- treat PostgreSQL `system_identifier` as cluster identity only, not proof of endpoint or primary/replica role;
- treat mutable `cluster_name` as supplementary unless centrally controlled and uniquely assigned;
- verify an additional approved deployment identity before migration queries;
- avoid printing URLs, credentials, driver exceptions, SQL containing secrets, or raw metadata expressions;
- never import application startup or application database configuration;
- never fall back to local `ormp_staging`;
- acquire a single-run migration lock and require manual authorization;
- perform a redacted post-migration metadata/aggregate inspection.

Existing safeguards remain unchanged:

- `backend/alembic/env.py:get_safe_database_url()`;
- `backend/alembic/env.py:run_migrations_online()`;
- `backend/app/database.py:verify_local_staging_database()`;
- Part A application startup behavior in `backend/app/main.py`.

The future AWS path is a separate authorized execution design; it must not weaken the local-only environment or runtime guard.

## 11. Remaining approval requirements

Part B4 cannot finalize executable revisions until the company approves:

1. Username nullability, case-folded uniqueness, supplied-name normalization, and collision handling.
2. `engineers.level`: retain `VARCHAR(20)`, widen to `VARCHAR(100)`, or adopt another approved representation.
3. Audit `JSON` versus `JSONB`.
4. Canonical roles, legacy aliases, role mapping, and authorization compatibility.
5. Meaning and future authority of `users.company_id` versus `user_companies`.
6. Feature/table scope for the initial AWS staging release.
7. Foreign keys and every `ON DELETE` action.
8. Status/theme vocabulary checks.
9. Timestamp timezone, server-default, and UUID-generation policy.
10. Data migrations for roles, membership, settings, comments, usernames, or levels.
11. Backup/snapshot, named migration approver, recovery authority, and AWS target identity mechanism.

## 12. Part B4 implementation checklist

Part B4 should implement in this order, only after approval:

- [ ] Freeze the current worktree state; preserve all existing revisions and unrelated changes.
- [ ] Create `backend/alembic_fresh_rds.ini` with no committed target URL or fallback.
- [ ] Create isolated `backend/alembic_fresh_rds/env.py` with explicit target and identity checks.
- [ ] Add the standard `backend/alembic_fresh_rds/script.py.mako` copy with branch-label fields.
- [ ] Add F0–F5 revisions using explicit Alembic operations only.
- [ ] Add static checks for one fresh head, `fresh_rds` ancestry, no legacy dependency, no application imports, no `create_all()`, and no unapproved DML.
- [ ] Add optional P1 performance indexes only after query-plan review; isolate concurrent indexes from transactional schema revisions.
- [ ] Add data revisions only after product-owner approval and preflight design.
- [ ] Review offline SQL for the exact concrete target; do not use `upgrade heads`.
- [ ] Rehearse on a disposable PostgreSQL/RDS-compatible environment, then perform read-only metadata and authorization validation.
- [ ] Obtain named manual authorization before any AWS staging execution.

## Source inputs and scope confirmation

The report was based on Graphify navigation followed by static inspection of `docs/database/part_b3_fresh_rds_alembic_architecture.md`, `docs/database/part_b2_1_schema_decision_preparation.md`, the unavailable `docs/database/part_b2_database_baseline_reconciliation.md`, `alembic.ini`, `backend/alembic/env.py`, `backend/alembic/script.py.mako`, `backend/alembic/versions/0001_add_engineer_account_fields.py`, `backend/app/database.py`, the model inventory, standalone migration scripts, and relevant application services.

Only this documentation file was created. No existing files were modified. No database, network endpoint, application, migration, migration runner, AWS resource, or secret was accessed or executed.
