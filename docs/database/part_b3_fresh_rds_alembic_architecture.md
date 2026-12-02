# Part B3 — ORMP fresh-RDS Alembic architecture

Status: architecture and static source investigation only. This document does not create or execute migrations, connect to PostgreSQL/Supabase, start the application, provision AWS, or modify application/Alembic source.

## 1. Executive summary

The repository currently has one Alembic revision, `0001_add_engineer_account_fields`, in `backend/alembic/versions/`. It is a root revision that assumes the pre-existing `users` table. It cannot safely serve as the first migration for a completely new RDS database.

Recommendation: keep the legacy script directory and revision unchanged, and create a separate future Alembic script directory for the fresh-RDS lineage. That lineage should have its own reviewed baseline root, a single linear head, and explicit deployment targeting. A branch label is useful for identification but is not an isolation boundary by itself.

The fresh baseline should describe the approved final schema, not replay the historical standalone scripts. Schema, data correction, hardening, and performance indexes should be separate revisions. No data migration should be included in the initial schema baseline unless its behavior has received explicit product approval.

## 2. Source-verified current state

### Repository facts

- `alembic.ini` points `script_location` to `backend/alembic`.
- `backend/alembic/versions/0001_add_engineer_account_fields.py` declares:

  ```python
  revision = '0001_add_engineer_account_fields'
  down_revision = None
  branch_labels = None
  depends_on = None
  ```

- Its `upgrade()` adds `users.username`, a regular unique `ix_users_username`, `users.must_change_password`, and `users.temp_password_expires_at`; it does not create `users`.
- `backend/alembic/env.py:get_safe_database_url()` only allows local hosts and the database `ormp_staging`.
- `backend/alembic/env.py:run_migrations_online()` also verifies `current_database()` and `inet_server_addr()` before `context.run_migrations()`.
- `backend/app/database.py:verify_local_staging_database()` independently protects runtime operations by requiring a local host and `ormp_staging`.
- `backend/app/main.py` no longer performs startup DDL/DML after Part A.
- The dependency declaration in `backend/requirements.txt` is `alembic==1.20.0`.
- Six standalone migration scripts under `backend/app/migrate_*.py` contain historical DDL and DML. Two call `Base.metadata.create_all()`. They are historical evidence, not a safe migration lineage.

These facts do not establish which operations have been applied to Supabase or any other database.

## 3. Verified Alembic 1.20 branch and target behavior

The installed source under `backend/venv/Lib/site-packages/alembic/` was inspected statically; no Alembic command was executed.

### Roots and branches

- `backend/alembic/script.py.mako` includes the revision fields `revision`, `down_revision`, `branch_labels`, and `depends_on`.
- `alembic.script.revision.RevisionMap` builds `bases` from revisions with no `down_revision` and computes `heads` from revisions that have no child.
- `branch_labels` are mapped into the revision map and propagated through the branch lineage. They identify/filter a lineage; they do not remove other revisions from the script directory.
- Multiple roots and multiple heads are supported by the revision map.

### Targeting

The inspected Alembic source documents and implements these behaviors:

- `ScriptDirectory.get_heads()` returns all versioned heads; its source comments say this is normally one item but may be a list.
- `RevisionMap.get_current_head(branch_label=None)` raises `MultipleHeads` when more than one applicable head exists. Its error text directs callers to `<branchname>@head` for a branch-specific head or `heads` for all heads.
- `RevisionMap` resolves `heads` to the real head set. The `alembic.command.upgrade()` docstring explicitly permits `"heads"` to target the most recent revision or revisions.
- Branch-qualified symbolic targets use the verified form `<branchname>@head`; this is not equivalent to a generic `head` when multiple lineages are present.
- A concrete revision identifier is unambiguous and is the preferred deployment target for a reviewed release.

### Upgrade and downgrade

- `alembic.command.upgrade(config, revision)` resolves the requested destination and computes upgrade steps from the database's current revision.
- `alembic.command.downgrade(config, revision)` computes reverse steps to the requested target. Downgrading from multiple heads can be ambiguous; the installed source warns about ambiguous relative downgrade and requires sufficiently specific targets in several cases.
- `alembic.command.stamp()` changes the version table without applying schema operations. It is therefore an explicit baseline declaration, not proof that the schema was created by the revision. It must only be used after a separately reviewed metadata comparison.
- `alembic.command.current(..., check_heads=True)` checks whether all script heads are present in the database; this is not an approval mechanism.

### Explicit consequence

`upgrade heads` means all available heads. It is unsafe for deployment when a legacy root and fresh-RDS root share one script directory, even if only one branch was intended. A generic `head` can also fail with `MultipleHeads` rather than selecting the desired branch. The runner must reject both ambiguous targets and the all-heads target for this deployment.

## 4. Current and proposed migration graphs

### Current graph

```mermaid
flowchart LR
    P[Pre-Alembic existing users schema] --> L0[0001_add_engineer_account_fields\nroot revision]
    L0 --> LH[Current legacy head]
```

`P` is historical context only; it is not an Alembic revision in the repository.

### Proposed isolated graph

The revision IDs below are design placeholders, not files to create now.

```mermaid
flowchart LR
    P[Historical pre-Alembic schema] --> L0[0001_add_engineer_account_fields\nlegacy line, unchanged]
    L0 --> L1[Future legacy reconciliation, only after baseline]

    F0[fresh_rds_baseline\nroot in separate script directory\nbranch_labels = fresh_rds] --> F1[fresh_rds_schema_core]
    F1 --> F2[fresh_rds_schema_operational]
    F2 --> F3[fresh_rds_schema_settings_audit_requests]
    F3 --> F4[fresh_rds_schema_ion_review_upload]
    F4 --> H1[fresh_rds_constraints]
    H1 --> H2[fresh_rds_required_indexes]
    H2 --> D1[fresh_rds_approved_data_migrations]
    D1 --> FH[fresh-RDS release head]
```

The two lines must not be joined merely to make the graph appear linear. A merge is only appropriate after a live baseline proves the legacy post-state and the fresh canonical post-state are equivalent and duplicate account/index operations have been reconciled.

## 5. Isolated lineage architecture

### Legacy lineage

Keep the existing `backend/alembic/` directory and `0001_add_engineer_account_fields.py` unchanged. It represents a legacy path for databases whose historical schema already contains `users`. It is not a valid bootstrap path for empty RDS.

### Fresh-RDS lineage

Recommendation: use a separate future script directory, for example `backend/alembic_fresh_rds/versions/`, with a separate reviewed configuration pointing to it. The exact directory name and configuration file are implementation decisions for Part B4; none is created here.

The future fresh directory should contain:

1. A root baseline revision with `down_revision = None` and a distinctive revision ID.
2. `branch_labels = ("fresh_rds",)` on the baseline, as an identification aid.
3. A single child revision for every subsequent schema step.
4. No imports of application startup or calls to `Base.metadata.create_all()`.
5. No dependency on the legacy `0001` revision.

A separate script directory is the actual isolation boundary. The branch label allows the runner and review tools to verify intent, but a label alone cannot prevent a caller using a shared script directory from resolving the legacy line or `heads`.

### Rules for future revisions

- Every fresh-RDS revision must have the immediately preceding approved fresh-RDS revision as `down_revision`, unless an explicitly reviewed merge is required.
- Do not use `depends_on` to make the fresh baseline depend on legacy `0001`; that would reintroduce the legacy assumption that the `users` table already exists.
- CI/review should reject a fresh-RDS revision whose `down_revision` is outside the fresh-RDS lineage, whose branch label is missing or changed, or which creates a second fresh head.
- A merge revision is exceptional and requires a written graph review; it is not a routine way to resolve parallel work.
- New data migrations must follow the approved schema head and must not be mixed into a structural baseline.

## 6. Explicit revision-targeting strategy

The future deployment runner should use a concrete reviewed fresh-RDS revision ID, not `head` or `heads`. A branch-qualified head such as `fresh_rds@head` is a valid Alembic selector according to the installed source, but a concrete release revision is safer because it pins the exact reviewed state.

Before applying anything, the runner should statically and dynamically verify:

1. Its script location is the fresh-RDS script directory, not `backend/alembic`.
2. The selected target revision exists in that directory and carries `fresh_rds`.
3. The selected target has exactly one fresh-RDS ancestry chain from the fresh root.
4. The requested target is not `head`, `heads`, `base`, or a legacy revision.
5. The database `alembic_version` is empty for a brand-new target, or equals the explicitly approved predecessor for an incremental release.
6. Any existing version row is rejected if it contains `0001_add_engineer_account_fields` or another lineage outside the approved fresh-RDS chain.
7. Offline SQL generated for the exact target matches the reviewed migration artifact before authorization.

The runner should fail closed if there are multiple fresh heads, an unexpected version row, an unexpected branch label, a missing target, or a script directory mismatch. A label check is necessary but not sufficient.

## 7. Multiple-head prevention and handling

Preferred policy: one fresh-RDS script directory, one root, one current head, and serialized revision creation through code review/CI.

If a second head is detected:

- Do not run `upgrade heads`.
- Do not choose a head by file ordering.
- Stop the release and inspect both branches.
- Either rebase the new revision onto the approved fresh head before release, or create a reviewed merge revision with both fresh heads as `down_revision` values.
- Do not merge the legacy head into the fresh line solely to remove the error.

If a future shared directory is unavoidable, the runner must require an exact fresh-RDS branch-qualified target and independently verify that no legacy revision is in the selected ancestry. Separate directories remain the lower-risk design.

## 8. Fresh-RDS schema revision ordering

The following is a proposed order based on the 23 model tables and Part B2.1 decisions. These revisions are not being created now.

### F0 — approved fresh baseline

Create the complete approved structural baseline for a new database. It may be one root revision or a reviewed sequence beginning at a root. It should represent the final approved schema, not historical script order.

### F1 — core companies and identity

Create `companies` first, then `users` with the approved account fields, email uniqueness, role representation, UUID PKs, and timestamp/default policy. Do not import `0001`; reproduce its intended final fields only after approval. Include only approved FK behavior.

### F2 — tenant relationships

Create `user_companies` and its unique pair/indexes, then `company_settings` and `company_theme_settings` if included in the release. Preserve both `users.company_id` and the junction model. Do not make either tenant column non-null without approval.

### F3 — engineers and operational tables

Create `engineers`, `schedules`, `skills`, `visa_details`, `leaves`, `travel_arrangements`, `performances`, and `missed_schedules` in dependency order. The current models leave several relationships without database FKs; add only approved constraints after orphan and delete-policy review.

### F4 — audit, deletion, and request tables

Create `audit_logs`, `delete_requests`, `engineer_deletion_requests`, `engineer_status_change_requests`, `deployment_diary`, and `review_tasks` as required by the enabled feature scope. Use the approved audit JSON type; current model alignment favors JSON initially, while historical standalone DDL used JSONB.

### F5 — ION skill tables

Create `ion_skill_tools`, `ion_skill_experiences`, and `ion_skill_assessments` after engineers/companies. Preserve the approved unique tool-per-experience constraint and skill range check.

### F6 — bulk upload

Create `bulk_uploads` after companies/users and apply approved ownership FKs. Its counters/status fields need an explicit default/nullability decision because the model uses ORM-side defaults.

### F7 — schema hardening

Add approved checks, FK constraints, delete actions, username case-insensitive uniqueness, theme/status checks, and any approved level length change. Every hardening revision must include a preflight query/check and a documented failure condition.

### F8 — required indexes

Add only indexes justified by known query paths and reviewed workload evidence. Separate uniqueness indexes from optional performance indexes so a performance rollback does not affect correctness constraints.

## 9. Schema/data/index separation

### Base schema

Structural table/column creation, approved PKs, approved non-nullability, and essential FK/unique constraints only.

### Schema hardening

Later revisions for orphan-sensitive FKs, check constraints, case-insensitive username uniqueness, theme/status vocabularies, and the `engineers.level` decision. Each requires live preflight data verification.

### Data migrations

Separate, individually approved revisions for:

- legacy role mapping from `migrate_v2.py`;
- `user_companies` backfill from `migrate_v2_multitenant.py`;
- company-settings seeding from `migrate_settings.py`;
- schedule comment backfill removed from startup;
- username normalization/collision repair;
- engineer-level normalization or widening support;
- any owner or relationship backfill.

These operations change data or authorization behavior and must not be hidden inside the fresh schema baseline.

### Optional indexes

Workload-driven indexes should be separate from required uniqueness and FK support. Candidate indexes include company/tenant filters, engineer/schedule ownership, audit time/company filters, review task status, and ION relationship lookups. Add them after representative staging plans are available.

## 10. Carry-forward decisions and approvals

Recommendations from Part B2.1 remain recommendations:

- Username nullable, with a case-insensitive unique index candidate after duplicate preflight.
- `engineers.level` `VARCHAR(100)` is a candidate because tier labels exceed the current `String(20)` model; product approval is required.
- Retain audit JSON initially unless JSONB is explicitly approved and model/migration definitions are aligned.
- Proposed canonical roles: `Main Admin`, `Manager`, `Ops Executive`, `Engineer`, `Viewer`, `Client`; legacy aliases require a compatibility decision.
- Preserve both `users.company_id` and `user_companies`.
- Keep application-side UUID generation and current timestamp/default behavior initially.
- Add missing FKs only after orphan counts and deletion semantics are approved.
- Add status/theme checks only after closed vocabularies are approved and existing values are preflighted.

Product-owner approval is still required for username casing/login semantics, level representation, audit type, role mapping, tenant authority, feature/table scope, deletion actions, retention, status/theme vocabularies, defaults/timezone policy, and all data migrations.

## 11. Existing safety-guard preservation

Do not modify any of the following:

- `backend/alembic/env.py:get_safe_database_url()`
- `backend/alembic/env.py:run_migrations_online()`
- `backend/app/database.py:verify_local_staging_database()`

The existing local guard must continue to reject remote hosts and databases other than `ormp_staging`.

### Future AWS runner design

The AWS execution path should be a separately authorized deployment tool/job, outside application startup, with its own reviewed configuration and identity checks. It should:

1. Receive the target connection details through a secret manager/runtime injection mechanism without printing them.
2. Verify the expected database name, environment, PostgreSQL server/cluster identity, and approved deployment identity before any migration query.
3. Point Alembic at the fresh-RDS script directory and a dedicated migration environment that preserves the existing local guard rather than weakening or editing it.
4. Reject a legacy script location, legacy revision, ambiguous head, all-heads target, or unapproved database identity.
5. Execute only a manually authorized concrete target revision after offline SQL review.

This runner is design-only in Part B3. It is not implemented here, and no claim is made about the eventual RDS endpoint or AWS resource identifiers.

## 12. Migration safety and authorization protocol

For a future authorized execution:

1. Record the approved environment (`fresh-rds-staging`), AWS region (`ap-south-1`), expected database name, expected server/cluster identity, and expected deployment identity.
2. Confirm a recent tested snapshot/backup and a restore procedure; for a new staging database, record the empty-state evidence.
3. Run the read-only metadata inspector against the explicitly authorized target and compare the redacted report with the expected baseline. Do not use application startup for this check.
4. Verify the current `alembic_version` state and exact fresh lineage. For a brand-new database, an empty version table is expected; for an existing target, require an approved predecessor revision.
5. Generate offline SQL for the exact concrete target and review it for DDL, DML, locks, destructive operations, and duplicate objects.
6. Acquire a migration lock or equivalent single-run deployment lease so two migration runners cannot operate concurrently.
7. Obtain named manual authorization tied to a change ticket. The approver must confirm target identity, backup evidence, offline SQL, revision target, and rollback/forward-fix plan.
8. Apply revisions one approved revision at a time, recording start/end status and the resulting version.
9. Re-run read-only metadata inspection and verify tables, constraints, indexes, version, tenant membership, role counts, and approved aggregate invariants.
10. Run application-level authorization checks in a safe staging environment: company scope, main-admin behavior, user-company membership, engineer self-service, and legacy-role handling.
11. If a revision fails, stop. Restore from the approved snapshot when rollback is safer; otherwise apply a reviewed forward correction. Do not improvise a downgrade for a data migration.

No step in this protocol was executed for this report.

## 13. Risks and recovery strategy

- **Wrong lineage**: a shared directory or `heads` target could apply legacy or unintended revisions. Separate script locations, exact target checks, and CI lineage validation mitigate this.
- **False baseline**: stamping without schema comparison can hide missing objects. Use the inspector and reviewed baseline comparison before stamping.
- **Duplicate historical operations**: `0001` and standalone scripts overlap on account fields/indexes. The fresh baseline must define each object once.
- **Destructive FK behavior**: cascades or `SET NULL` can alter deletion and audit retention. Require orphan counts and product approval before hardening.
- **Authorization drift**: role mapping or tenant backfill can change access. Treat as data migrations with explicit authorization tests.
- **Irreversible data changes**: role/username/level normalization may not be safely downgradable. Prefer backup plus forward correction and retain a redacted before/after aggregate report.
- **Schema/model drift**: JSON/JSONB, level length, defaults, timestamps, and UUID generation must be aligned before release.

## 14. Exact proposed Part B4 implementation sequence

Part B4 should implement only after product decisions and target-scope approval:

1. Freeze and record the current worktree; do not rewrite existing revisions.
2. Add a separate fresh-RDS Alembic script directory/configuration, with a dedicated environment module that enforces the future approved target identity without changing `backend/alembic/env.py`.
3. Add the reviewed fresh baseline revision with `fresh_rds` branch label and no dependency on `0001`.
4. Add structural revisions in the F1–F6 order above, generated from approved schema decisions rather than `Base.metadata.create_all()`.
5. Add preflighted hardening revisions for only approved constraints and indexes.
6. Add separately reviewed data revisions, one behavior/data concern at a time, with explicit product-owner sign-off.
7. Add static/CI checks that require one fresh head, reject legacy dependencies, reject `upgrade heads` in the deployment wrapper, and verify target branch labels.
8. Prepare the future AWS runner with secret-safe logging, target identity verification, backup confirmation, migration lock, concrete target enforcement, and post-migration inspection.
9. Rehearse offline SQL and execution on a disposable RDS-compatible staging database; inspect metadata and authorization behavior.
10. Obtain release approval before any AWS execution. No AWS provisioning or migration execution belongs in this Part B3 report.

## Unresolved questions

- Which features/tables are in the first AWS staging release, especially gated review/tier and ION functionality?
- What exact database name, server/cluster identity, and centrally approved deployment identity will be used for RDS staging?
- Which product decisions listed in Section 10 are approved?
- Is the target genuinely empty, and what baseline/restore evidence will be required?
- Who can authorize migration execution and recovery decisions?
- Are RLS, audit immutability, retention, or compliance controls required? No such database policies are present in repository source.

## Files inspected

Graphify was queried first for Alembic, database, migration, model, authorization, and inspector relationships. Direct static inspection then covered `alembic.ini`, `backend/alembic/env.py`, `backend/alembic/script.py.mako`, `backend/alembic/versions/0001_add_engineer_account_fields.py`, `backend/app/database.py`, `backend/app/main.py`, `backend/app/migrate_*.py`, the model inventory, relevant services/routers, `backend/requirements.txt`, the Part B2.1 report, and the installed Alembic source under `backend/venv/Lib/site-packages/alembic/`.

Only this report was created. No existing files were modified, no secrets or `.env` values were read, and no database, network endpoint, application, migration, standalone script, or AWS resource was contacted or executed.
