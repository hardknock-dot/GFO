# Alembic migration audit

## Migration directories and heads

The root `alembic.ini` points to `backend/alembic`. The backend virtual-environment Alembic executable reports one legacy head:

```text
0001_add_engineer_account_fields (head), parent: <base>
```

The separate `backend/alembic_fresh_rds.ini` points to `backend/alembic_fresh_rds`. Static Alembic `ScriptDirectory` traversal reports this linear chain and head:

```text
f0_core → f1_tenant_settings → f2_operational → f3_audit_requests → f4_ion_upload → f5_integrity
head: f5_integrity
```

`f0_core` is a fresh-RDS base with branch label `fresh_rds`; it is not descended from the legacy revision. `backend/alembic_fresh_rds/env.py` explicitly rejects legacy ancestry, symbolic targets, multiple heads, disconnected revisions, and unsafe non-empty targets. It requires a concrete approved revision and explicit initial-empty or incremental predecessor authorization.

## Revision responsibilities

| Revision | Creates/changes |
|---|---|
| `0001_add_engineer_account_fields` | Legacy incremental user/account fields and indexes. |
| `f0_core` / `f0_core_fresh_schema.py` | Companies, users, and the initial core schema. |
| `f1_tenant_settings` | `user_companies`, company settings, company themes. |
| `f2_operational` | Engineers, skills, schedules, visas, travel, leaves, performance, missed schedules. |
| `f3_audit_requests` | Audit logs, delete/status requests, deployment diary, review tasks. |
| `f4_ion_upload` | ION skill tables and bulk uploads. |
| `f5_integrity` | Integrity hardening/contract checks; inspect before relying on it as a schema creator. |

## Safe path for future site work

Do not run migrations in this audit. For an implementation, first identify the target database lineage and current concrete revision. For a fresh-RDS target, build a new revision whose parent is the reviewed concrete `f5_integrity` head and preserve the fresh-RDS environment’s explicit authorization contract. For a legacy target, build from `0001_add_engineer_account_fields` only after a separate production migration review; do not attach a new revision to `f5_integrity` or assume the two graphs are mergeable.

The proposed tables are additive and should be introduced before nullable columns on `engineers` and `schedules`, or in one reviewed revision with creation order: sites → capabilities/assignments/qualifications → nullable engineer/schedule columns → indexes/FKs/checks. No data backfill should occur as part of this investigation.

## Consistency risks

ORM models and migrations are not exact mirrors: some models omit FKs present in fresh migrations, and timestamp/default behavior differs in places. Migration files are static and tested by repository tools, but live database state remains UNVERIFIED. The normal and fresh configurations are intentionally separate; this is the highest migration risk.
