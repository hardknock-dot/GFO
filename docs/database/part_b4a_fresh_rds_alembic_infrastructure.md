# Part B4A — Isolated fresh-RDS Alembic infrastructure

Status: implemented infrastructure only. No F0–F5 schema revision, data migration, migration runner, database operation, or AWS operation was performed.

## Implementation summary

The fresh-RDS Alembic environment is isolated from the existing legacy environment. It has no database URL in committed configuration, no application imports, no `Base.metadata.create_all()`, and no schema revisions yet.

The environment fails closed when target settings, deployment attestation, script-directory identity, fresh-lineage head, version state, or concrete migration target are missing or unexpected.

## Files created

- `backend/alembic_fresh_rds.ini`
  - Points exclusively to `backend/alembic_fresh_rds`.
  - Deliberately omits `sqlalchemy.url`.
  - Does not reference `alembic.ini`, application settings, `.env`, or `ormp_staging`.
- `backend/alembic_fresh_rds/env.py`
  - Standalone fail-closed environment.
  - Imports only Alembic/SQLAlchemy and Python standard-library modules.
  - Loads the explicit runtime target from `ORMP_FRESH_RDS_DATABASE_URL` and separately required expected database, environment, server identity, and approved deployment identity settings.
  - Verifies PostgreSQL driver, explicit host, database identity, server address/port, and PostgreSQL system identity before version inspection/migration execution.
  - Requires separately supplied environment selection and deployment attestation through runner attributes; it does not derive approval from credentials or the URL.
  - Rejects legacy/unknown revisions, multiple version rows, non-empty unversioned databases, multiple heads, wrong branch identity, and generic targets.
  - Never imports `backend.alembic.env`, `backend.app.main`, `backend.app.database`, models, routers, services, or standalone scripts.
- `backend/alembic_fresh_rds/script.py.mako`
  - Standard Alembic template copy with `branch_labels` and `depends_on`.
  - Contains no custom runtime logic.
- `backend/alembic_fresh_rds/versions/.gitkeep`
  - Keeps the intentionally empty future revision directory present.
- `backend/tools/test_fresh_rds_alembic_infrastructure.py`
  - Static and pure-validator tests only.
  - Does not import application code, create an engine, open a socket, or execute Alembic.
- `docs/database/part_b4a_fresh_rds_alembic_infrastructure.md`
  - This implementation report.

## Isolation and validation behavior

The future baseline revision must satisfy:

```python
down_revision = None
branch_labels = ("fresh_rds",)
```

The current `versions/` directory intentionally contains no schema revision, so executing the environment now would fail the exact-one-head check rather than perform a migration.

The future authorized runner must provide a concrete fresh-RDS head revision through its runner attributes. The environment rejects `head`, `heads`, `base`, `current`, branch-qualified targets, ranges, unknown revisions, and targets outside the fresh lineage. `upgrade heads` is not accepted as an execution policy.

The standard `alembic_version` table is retained for the future separate RDS database. The environment rejects legacy `0001_add_engineer_account_fields`, unknown revisions, multiple rows, and empty version state without verified empty-database evidence.

PostgreSQL `system_identifier` is retained as cluster evidence, but it is not treated as an endpoint or primary/replica identity. `cluster_name` is collected as supplementary metadata only. The independently approved deployment identity must be supplied and attested by the future authorized runner; no AWS identity or endpoint was invented.

## Static checks run

Syntax compilation, without writing bytecode:

```text
backend/alembic_fresh_rds/env.py                         passed
backend/tools/test_fresh_rds_alembic_infrastructure.py   passed
```

Dedicated isolated test command, using the repository’s existing virtual environment:

```text
backend\venv\Scripts\python.exe -m unittest discover -s backend/tools -p "test_fresh_rds_alembic_infrastructure.py" -v
```

Result: **12 tests passed**.

The tests verify:

- legacy `alembic.ini` and `0001_add_engineer_account_fields.py` content hashes remain unchanged;
- fresh configuration points only to the separate directory and has no URL;
- no application or legacy Alembic imports exist;
- no `create_all()` call exists;
- no schema revision has been added yet;
- the future baseline contract requires no parent and exactly `fresh_rds`;
- generic targets are rejected;
- legacy, unknown, multiple, and unverified-empty version states are rejected;
- error messages do not echo URLs or credentials;
- exactly one labelled fresh head is required.

An initial attempt with system Python could not import the repository’s installed Alembic package and failed only at test setup with `ModuleNotFoundError`; no database or network operation occurred. The same tests passed with the existing `backend/venv` interpreter. No dependency was installed.

## Safeguard review

The following existing files were not modified and remain protected:

- `backend/alembic/env.py:get_safe_database_url()`
- `backend/alembic/env.py:run_migrations_online()`
- `backend/app/database.py:verify_local_staging_database()`
- `backend/app/main.py`
- `backend/alembic/versions/0001_add_engineer_account_fields.py`

No application startup behavior, tenant authorization logic, model, database configuration, legacy migration, or standalone migration script was changed.

## Explicitly deferred to Part B4B

No decision was made here about:

- F0–F5 table or schema definitions;
- username uniqueness or normalization;
- `engineers.level` length/representation;
- audit JSON versus JSONB;
- canonical roles or legacy role mapping;
- `users.company_id` versus `user_companies` authority;
- feature/table scope;
- missing foreign keys or delete behavior;
- status/theme constraints;
- timestamp, UUID, or server-default semantics;
- data migrations, P1 performance indexes, or production migration authorization.

## Missing baseline report limitation

`docs/database/part_b2_database_baseline_reconciliation.md` was not present, so it was not inspected or treated as an input. The available Part B2.1 and Part B3/B3.1 reports, Graphify navigation, and direct repository source were used instead.

## Execution restrictions confirmation

No database, Supabase endpoint, RDS endpoint, network endpoint, application startup, Alembic command, migration, standalone migration script, AWS resource, secret, or `.env` value was accessed or executed. No pre-existing application, legacy Alembic, model, database-configuration, or migration file was staged, committed, reset, discarded, or overwritten. The repository-required Graphify metadata refresh updated the existing `graphify-out/` artifact. Part B4B has not been started.
