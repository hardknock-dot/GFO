# Part B4A.4 — Catalog Test Fidelity and Final Version-Table Behavior Checks

## Scope and safety

This phase hardened the isolated fresh-RDS Alembic catalog validation only. No
F0–F5 schema revision was created. No application, Alembic migration,
database, network endpoint, AWS resource, or secret was accessed.

## Exact files changed

- `backend/alembic_fresh_rds/env.py`
- `backend/tools/test_fresh_rds_alembic_infrastructure.py`
- `docs/database/part_b4a_4_catalog_test_fidelity.md`

No legacy Alembic files, application files, models, services, or database
configuration were changed.

## Mock dispatch correction

`_CatalogConnection.execute()` now dispatches by the defining `FROM` clause
for each catalog query before considering joined catalog fragments. Trigger,
rewrite, policy, relation, attribute, attribute-default, constraint, and index
fixtures therefore cannot be confused by a shared `pg_class` or other joined
fragment. The test suite directly verifies each fixture mapping.

## RLS and version-column behavior

`CATALOG_OBJECTS_SQL` now returns `pg_class.relrowsecurity` and
`pg_class.relforcerowsecurity`. Either flag on `public.alembic_version` is
rejected; both disabled is covered by the positive end-to-end test.

`VERSION_COLUMNS_SQL` now checks `attidentity` and `attgenerated`. The expected
standard Alembic 1.20.0 contract is an ordinary, non-generated
`character varying(32) NOT NULL` `version_num` column. `VERSION_DEFAULTS_SQL`
checks `pg_attrdef` without returning the default expression; any default,
identity, or generated-column behavior is rejected.

The positive `_version_rows()` test supplies a structurally valid empty
`public.alembic_version` table and is accepted. Negative tests cover both RLS
flags, identity, generated-column, and default behavior.

## Extension policy

`CATALOG_EXTENSIONS_SQL` now inspects every installed extension, including
extensions installed in `pg_catalog` or another system namespace. The explicit
`ALLOWED_EXTENSIONS` set is empty for this fresh-target policy, so an extension
is rejected regardless of installation schema. Tests cover both `public` and
`pg_catalog` namespaces.

## Verification

The isolated mock/static suite completed successfully:

```text
Ran 37 tests in 1.762s
OK
```

The suite includes catalog-dispatch, valid-version-table, RLS,
identity/generated/default, extension, catalog-failure, lineage, target
authorization, and legacy-safeguard checks. Syntax compilation was also run
for the two modified Python files.

## Remaining limitations

- The checks are catalog-contract tests and do not prove behavior against a
  live PostgreSQL version or an AWS-managed service.
- The extension allowlist is intentionally empty and requires an explicit
  reviewed policy before any extension is permitted.
- PostgreSQL catalog visibility and privileges remain runtime prerequisites;
  failures continue to fail closed.
- No F0 revision or migration execution was attempted.

## Confirmation

No database, network endpoint, application, migration, AWS resource, or secret
was accessed. Tests used synthetic fixtures only.
