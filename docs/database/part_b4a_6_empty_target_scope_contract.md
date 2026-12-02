# Part B4A.6 — Empty-Target Scope Contract and Alembic API Compatibility

## Exact changed files

- `backend/alembic_fresh_rds/env.py`
- `backend/tools/test_fresh_rds_alembic_infrastructure.py`
- `docs/database/part_b4a_6_empty_target_scope_contract.md`

No F0–F5 revision, migration runner, application file, legacy Alembic file, or
database configuration was created or modified.

## Empty-target guarantee

The fresh-target inspector proves only the following contract:

1. The visible non-system schema set is exactly the approved `public` schema,
   with complete schema-usage visibility.
2. No application or migration-relevant persistent object is present in that
   schema, except a structurally valid `public.alembic_version` table.
3. If the version table exists, it is an ordinary permanent table with the
   exact approved Alembic structure, no rows for the initial baseline, no RLS,
   triggers, rules, policies, defaults, identity, or generated-column behavior.
4. Inspected catalog queries are read-only and any query failure fails closed;
   inaccessible inspected state is never treated as empty.

Schema objects that must be absent include relations, routines, user types,
extensions, user-namespace operators and operator families/classes, casts
involving user types, conversions, foreign-data wrappers, non-built-in
languages, text-search objects, subscriptions, extended statistics, default
privileges, replication origins, transforms, collations, event triggers,
foreign servers, publications, triggers, rules, and row-security policies.

Migration-relevant state that must be absent includes non-approved Alembic
version rows, legacy ancestry, unexpected version-table locations, and any
catalog state that could change the interpretation of the approved version
table or migration target.

## Explicitly allowed and out-of-scope PostgreSQL state

The inspector intentionally excludes only PostgreSQL system schemas and
temporary/toast namespaces from namespace-scoped queries. It explicitly allows
the built-in procedural-language entries `internal`, `c`, `sql`, and
`plpgsql`. No extension is currently allowlisted.

The following catalogs were evaluated but are intentionally outside this
empty-target guarantee because they describe server/shared metadata or data
outside the application schema rather than migration-created schema objects:

- `pg_seclabel` and `pg_shseclabel`: security labels owned by PostgreSQL or
  extensions; not treated as evidence of an application schema. A future
  security policy requiring absence of labels must inspect them with a role
  that can see them.
- `pg_largeobject`: server-managed large-object data, not an application
  relation in the approved schema. It is outside the guarantee.
- `pg_db_role_setting`: database/role configuration, not schema state. The
  runner's separately controlled role and database configuration must govern
  this state.
- `pg_am`: built-in access methods. User-defined access methods are outside
  the current target contract and require a future PostgreSQL-version-specific
  policy before inspection.
- `pg_description` and `pg_shdescription`: comments on other catalog objects,
  not independent application schema objects. They are outside the guarantee.

These exclusions are not claims that the objects are harmless. They state the
boundary of what this inspector proves. If a deployment requires those
catalogs to be absent or controlled, the future authorized runner must add a
version-specific, privilege-reviewed check; inaccessible state must fail
closed rather than be interpreted as empty.

## Text-search inventory

The previous single query joined configurations, dictionaries, parsers, and
templates through one namespace relation, which could multiply rows. The
inventory now uses four independent queries: `pg_ts_config`, `pg_ts_dict`,
`pg_ts_parser`, and `pg_ts_template`. Each applies the same explicit
system-schema exclusions and fails closed independently. Tests provide each
category separately, so detection does not depend on Cartesian-result shape.

## Alembic API compatibility

The installed Alembic version is **1.20.0**. `_all_script_revisions()` no
longer reads the private `revision_map._revision_map` storage. It uses the
public `ScriptDirectory.get_heads()` and `ScriptDirectory.walk_revisions()`
methods, traversing from every loaded head. This includes disconnected
components as separate heads; the existing validator then requires exactly
one head and one root, verifies the fresh branch label only at the root,
compares the complete public traversal with the approved root-to-head
ancestry, and rejects legacy or disconnected ancestry.

The isolated tests assert the installed Alembic version, public traversal
availability, absence of private-map access, and multiple-root/head and
disconnected-lineage rejection. No Alembic command or migration was run.

## Tests and results

Tests remain AST/static/mock-only. They do not import application modules,
create an engine, open a socket, contact PostgreSQL, or access AWS.

```text
syntax compilation passed
Ran 41 tests
```

The suite covers the documented scope, built-in language allowances,
unexpected catalog objects, independent text-search categories, catalog
failures, public Alembic traversal, multiple heads/roots, disconnected
lineage, and legacy ancestry.

## Confirmation

No database, network endpoint, application, migration, AWS resource, or secret
was accessed. F0 was not started.
