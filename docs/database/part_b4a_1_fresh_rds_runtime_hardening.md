# Part B4A.1 — Fresh-RDS Alembic runtime hardening

Status: implemented runtime-validation hardening only. No F0–F5 revision, data migration, Alembic command, application startup, database connection, network request, AWS operation, or secret access was performed.

## Problems corrected

### Empty-database verification

`_version_rows()` in `backend/alembic_fresh_rds/env.py` no longer treats a missing `alembic_version` table as proof of an empty database.

It now:

1. Inspects non-system schemas through `pg_catalog.pg_namespace` and requires schema visibility for every returned user schema.
2. Inspects user objects through `pg_catalog.pg_class` and `pg_catalog.pg_namespace`.
3. Excludes only these documented PostgreSQL system namespaces: `pg_catalog`, `information_schema`, `pg_toast%`, `pg_temp_%`, and `pg_toast_temp_%`.
4. Considers tables, partitioned tables, views, materialized views, foreign tables, and sequences as relevant object types.
5. Treats a missing version table as empty only when the relevant user-object catalog is empty.
6. Treats a non-empty catalog without a version table as unsafe/unversioned, not empty.
7. Fails closed on catalog query errors, incomplete schema visibility, duplicate version-table objects, or version-table query errors.

The normal `alembic_version` table remains the version-state mechanism.

### Fresh-lineage ancestry

`validate_single_fresh_head()` now verifies the actual revision graph rather than assuming branch-label inheritance:

- exactly one head;
- exactly one root;
- root `down_revision is None`;
- root `branch_labels == {"fresh_rds"}`;
- every loaded revision is in the root-to-head ancestry;
- no legacy `0001_add_engineer_account_fields` ancestry;
- no disconnected or unexpected revisions.

`_revision_ids()` now derives the accepted fresh revision set from the actual root ancestry. A realistic F0 → F1 → F2 graph is tested where only F0 carries `fresh_rds`.

### RDS identity validation

The target contract now separates:

- `ORMP_FRESH_RDS_EXPECTED_ENDPOINT_IDENTITY`: managed endpoint identity, verified by an independent runner attestation;
- `ORMP_FRESH_RDS_EXPECTED_SERVER_IDENTITY`: connected server address/port, compared only with `inet_server_addr()`/`inet_server_port()`;
- `ORMP_FRESH_RDS_EXPECTED_SYSTEM_IDENTIFIER`: PostgreSQL cluster identity, compared with `pg_control_system()`;
- `ORMP_FRESH_RDS_EXPECTED_DATABASE`: connected database name;
- `ORMP_FRESH_RDS_EXPECTED_ENVIRONMENT`: runner-selected environment;
- `ORMP_FRESH_RDS_APPROVED_DEPLOYMENT_IDENTITY`: separately approved deployment attestation.

The endpoint hostname is never compared directly with `inet_server_addr()`. A connected server address/port is not treated as the managed endpoint identity.

`system_identifier` is treated only as PostgreSQL cluster identity. It does not prove endpoint identity or primary/replica role. `cluster_name` is collected as supplementary information and is not treated as a unique identity.

If `pg_control_system()` is unavailable to the restricted migration role, or returns no system identifier, validation fails closed. A future authorized runner may use an alternative only after that mechanism is independently approved and implemented; B4A.1 does not invent one.

### Deployment-attestation trust boundary

The environment compares runner-supplied values, but matching strings alone do not prove independent identity. The future authorized runner must:

1. obtain endpoint/environment/deployment identity from an independently controlled deployment mechanism;
2. bind that attestation to the manually approved release and target;
3. pass the attestation through Alembic configuration attributes;
4. ensure the attestation source is not the same untrusted database URL or user-controlled environment input;
5. fail closed when any attestation is missing or mismatched.

The environment does not authenticate AWS IAM, RDS, an ARN, a cluster identifier, or an endpoint. It only enforces the contract and verifies database-side evidence available to the migration role.

## Exact files modified or created

Modified:

- `backend/alembic_fresh_rds/env.py`
  - catalog-based emptiness checks in `_catalog_rows()` and `_version_rows()`;
  - ancestry-based revision validation in `validate_single_fresh_head()`, `_all_script_revisions()`, and `_revision_ids()`;
  - separate endpoint/environment/deployment identity validators;
  - fail-closed runtime identity and sanitized engine/migration errors;
  - explicit offline approval validator.
- `backend/tools/test_fresh_rds_alembic_infrastructure.py`
  - mock catalog, identity, ancestry, target, version-state, ordering, and offline-approval tests.

Created:

- `docs/database/part_b4a_1_fresh_rds_runtime_hardening.md` — this report.

No F0–F5 revision files were created. The existing `backend/alembic_fresh_rds/versions/.gitkeep` remains the only file in that future revision directory.

## Tests and checks

Syntax compilation, without writing bytecode:

```text
backend/alembic_fresh_rds/env.py                         passed
backend/tools/test_fresh_rds_alembic_infrastructure.py   passed
```

Dedicated isolated test command:

```text
backend\venv\Scripts\python.exe -m unittest discover -s backend/tools -p "test_fresh_rds_alembic_infrastructure.py" -v
```

Result: **22 tests passed**.

The tests cover:

- genuinely empty catalog;
- non-empty catalog without `alembic_version`;
- catalog failure and incomplete schema visibility;
- F0 → F1 → F2 ancestry with only F0 labelled;
- multiple roots, multiple heads, disconnected revisions, and legacy ancestry;
- version rows belonging to actual fresh ancestry;
- unexpected predecessor;
- endpoint identity versus connected server IP/port;
- missing system identity and restricted `pg_control_system()` behavior;
- identity validation before version-state inspection;
- credential-bearing URL suppression in identity and configuration error paths;
- offline approval without network access;
- existing static import/create-all/configuration protections.

All database objects in tests are synthetic mocks. No test calls `psycopg.connect()`, `create_engine()`, Alembic migration execution, or any network endpoint.

## Remaining limitations and future runner requirements

- PostgreSQL catalog visibility is a prerequisite. If the restricted role cannot see a relevant user schema or object, the environment aborts rather than assuming emptiness.
- `pg_control_system()` availability and permission must be confirmed during authorized runner qualification. B4A.1 intentionally fails closed when it is unavailable.
- `system_identifier` proves cluster identity only; it does not establish endpoint identity, deployment environment, or primary/replica role.
- `cluster_name` remains supplementary because it is mutable and not inherently unique.
- Endpoint, environment, and deployment attestations are contractual inputs from the future authorized runner; string equality alone is not an authentication mechanism.
- The future runner must source those attestations independently, verify the intended RDS target, bind them to manual release approval, and pass them through protected configuration attributes.
- The current fresh-RDS revision directory is intentionally empty. Runtime execution will fail the exactly-one-head check until an approved F0 revision exists.
- The unavailable `docs/database/part_b2_database_baseline_reconciliation.md` was not inspected and remains an explicit project limitation.

## Safeguards preserved

The following were not changed:

- `backend/alembic/env.py` and `backend/alembic/versions/0001_add_engineer_account_fields.py`;
- `backend/app/database.py:verify_local_staging_database()`;
- `backend/app/main.py` and application startup behavior;
- application models, services, tenant authorization, and database configuration.

No database, network endpoint, application, migration, AWS resource, or secret was accessed. Part B4B/F0 has not started.
