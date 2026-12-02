# Part B4A.5 — Complete Empty-Target Catalog Coverage and Version-Table Strictness

## Exact changed files

- `backend/alembic_fresh_rds/env.py`
- `backend/tools/test_fresh_rds_alembic_infrastructure.py`
- `docs/database/part_b4a_5_complete_catalog_coverage.md`

No F0–F5 revision was created. The legacy Alembic directory, application
database configuration, local staging guards, and unrelated worktree changes
were preserved.

## Catalog inventory

`_catalog_inventory()` now performs separate read-only catalog queries for:

- Schemas and schema visibility: `pg_namespace`; excludes only
  `pg_catalog`, `information_schema`, `pg_toast*`, `pg_temp_*`, and
  `pg_toast_temp_*`.
- Relations and RLS flags: `pg_class`; the same system-schema exclusions.
- Routines: `pg_proc`; the same system-schema exclusions.
- Types: `pg_type`; the same system-schema exclusions. Only the implicit row
  and array types of the approved version table are permitted later.
- Extensions: `pg_extension`; no namespace exclusion. `ALLOWED_EXTENSIONS` is
  explicitly empty, so extensions are rejected regardless of installation
  schema.
- Collations: `pg_collation`; the same system-schema exclusions.
- Operators: `pg_operator`; user namespaces only.
- Operator classes and families: `pg_opclass` and `pg_opfamily`; user
  namespaces only.
- Casts: `pg_cast` joined to source/target types; only casts involving a
  non-system type are returned.
- Conversions: `pg_conversion`; user namespaces only.
- Foreign-data wrappers: `pg_foreign_data_wrapper`; all rows are inspected.
- Procedural languages: `pg_language`; PostgreSQL built-ins `internal`, `c`,
  `sql`, and `plpgsql` are the explicit allowlist. Additional languages are
  treated as user state.
- Text-search configurations, dictionaries, parsers, and templates:
  `pg_ts_config`, `pg_ts_dict`, `pg_ts_parser`, and `pg_ts_template`; user
  namespaces only.
- Subscriptions: `pg_subscription`; all rows are inspected.
- Extended statistics: `pg_statistic_ext`; user namespaces only.
- Default privileges: `pg_default_acl`; global and user-schema entries are
  inspected, with no entries approved by default.
- Replication origins: `pg_replication_origin`; all rows are inspected.
- Transforms: `pg_transform` joined to its type namespace; user namespaces
  only.
- Event triggers, foreign servers, publications, triggers, rules, and row
  security policies: their existing dedicated catalog queries remain active.
- Version-table columns/defaults/constraints/indexes: `pg_attribute`,
  `pg_attrdef`, `pg_constraint`, and `pg_index`.

Each stage is independently executed and converts any query failure into a
sanitized `FreshRdsConfigurationError`. Unexpected rows make the target
non-empty or reject the version table as appropriate. No catalog error text or
connection value is returned.

The system-object exclusions are deliberately limited to PostgreSQL's system
schemas and temporary/toast namespaces. Server-level catalogs without a
reliable user-namespace discriminator are inspected without exclusion and
therefore fail closed when rows are visible. The procedural-language allowlist
is the only explicit built-in object allowlist added here.

## Version-table contract

`public.alembic_version` is accepted only when it is:

- exactly one ordinary table (`relkind = 'r'`);
- permanent (`relpersistence = 'p'`), not unlogged, temporary, or partitioned;
- free of row-level security and forced row-level security;
- free of user or internal triggers, rules, and policies;
- exactly the Alembic 1.20.0 `version_num` structure already required by
  B4A.4;
- free of defaults, identity behavior, and generated-column behavior;
- protected by the expected primary key and unique primary index.

Partitioned, unlogged, temporary, or otherwise unexpected relation properties
fail closed. A valid ordinary permanent empty table remains accepted by the
positive end-to-end test.

## Tests and results

The isolated suite uses synthetic fixtures and the AST-loaded pure environment;
it does not import application modules, create an engine, open a socket, or run
Alembic.

```text
syntax compilation passed
Ran 39 tests in 3.218s
OK
```

Coverage includes every new catalog category, allowed built-in languages,
catalog dispatch, failure handling for every inspection stage, valid and
invalid version-table relations, RLS, defaults, identity/generated columns,
constraints, indexes, triggers, rules, policies, lineage, and target
authorization.

## Limitations

- The inspection is source- and mock-verified only; PostgreSQL server-version
  behavior and privilege visibility were not tested against a live server.
- Some server-level catalogs may be permission-restricted for an RDS migration
  role; that condition intentionally fails closed and must be addressed by a
  future approved runner contract.
- No AWS-specific identity was invented or implemented.
- No F0 revision or migration execution was attempted.

## Confirmation

No database, network endpoint, application, migration, AWS resource, or secret
was accessed. No migration was run and F0 was not started.
