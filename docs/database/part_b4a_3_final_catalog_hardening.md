# Part B4A.3 — Final PostgreSQL catalog and version-table hardening

Status: implemented final catalog/version-table hardening only. No F0–F5 revision, Alembic command, application startup, database connection, network operation, AWS operation, or secret access was performed.

## 1. Exact files changed

Modified:

- `backend/alembic_fresh_rds/env.py`
- `backend/tools/test_fresh_rds_alembic_infrastructure.py`

Created:

- `docs/database/part_b4a_3_final_catalog_hardening.md`

No files under `backend/alembic/`, no legacy revision, no application model/service/database file, and no F0–F5 revision was modified or created.

## 2. Catalog checks added

`_catalog_inventory()` now performs read-only catalog inspection for:

- non-system schemas and schema visibility;
- relations and partitioned relations;
- functions/procedures;
- PostgreSQL types;
- extensions;
- collations;
- event triggers;
- foreign servers;
- publications;
- triggers;
- rewrite rules;
- row-level-security policies;
- version-table columns;
- version-table constraints;
- version-table indexes.

Every inspection stage is wrapped so any query failure raises `FreshRdsConfigurationError`. The environment does not interpret a partial catalog as empty.

### Trigger policy

`pg_trigger` inspection returns both internal and non-internal triggers.

- Any non-internal trigger on a persistent user relation makes the target non-empty/unacceptable.
- Any trigger, including an internal trigger, attached to `public.alembic_version` is rejected as unexpected version-table behavior.
- Internal triggers are not treated as arbitrary user-created triggers: `tgisinternal = true` is explicitly classified as PostgreSQL internal constraint machinery and ignored only outside the version-table policy. Any relation carrying such a trigger is already an unexpected user relation in the empty-database contract.

### Rules and RLS policy

Non-`_RETURN` rewrite rules and row-level-security policies are inspected. Any rule or policy attached to `public.alembic_version` is rejected. Rules or policies on other persistent user relations also make the target unacceptable; they are not assumed harmless.

## 3. User-defined type policy

The `pg_type` query now includes all non-system namespace types rather than only enum/domain/composite categories.

Rejected unless explicitly explained by the approved version table:

- custom base types (`typtype = 'b'` without an approved implicit element relationship);
- enums (`e`);
- domains (`d`);
- unrelated composites (`c`);
- range types (`r`);
- multirange types (`m`);
- other non-system type categories.

Allowed implicit types:

- the automatically generated composite row type whose `typrelid` is the approved `public.alembic_version` relation OID;
- the automatically generated array type whose `typelem` points to that approved composite row type and whose category is the PostgreSQL base/array representation.

This prevents every automatically generated array type from being classified as custom while still rejecting arrays associated with unapproved user-defined types. PostgreSQL system types are excluded through the documented system namespaces, not by broad name matching.

## 4. Version-table structural contract

The only accepted version-table location is:

```text
public.alembic_version
```

The standard table name is preserved. The same schema is used by catalog queries and Alembic configuration (`version_table_schema = "public"`).

The expected structure is based on the pinned installed Alembic 1.20.0 source (`backend/venv/Lib/site-packages/alembic/ddl/impl.py`):

- exactly one column: `version_num`;
- type `character varying(32)`;
- `NOT NULL`;
- exactly one primary-key constraint named `alembic_version_pkc` on column 1;
- exactly one index named `alembic_version_pkc`;
- that index is both unique and primary and covers exactly column 1;
- no additional columns, constraints, indexes, triggers, rules, or RLS policies.

The environment only validates this structure. It never creates, repairs, alters, drops, or rewrites the version table.

An `alembic_version` object in another schema is rejected. Duplicate version-table objects are rejected. An empty table is not accepted merely because it has zero rows; its structure and surrounding catalog must also satisfy this contract.

## 5. Alembic revision enumeration decision

The pinned dependency is `alembic==1.20.0` in `backend/requirements.txt`.

The public `ScriptDirectory` APIs can enumerate normal connected walks and heads, but they do not provide a public API that reliably enumerates every loaded revision including disconnected revisions for this validation. `_all_script_revisions()` therefore retains the private `script.revision_map._revision_map` path.

The implementation now fails closed when:

- `script.revision_map` is unavailable;
- `_revision_map` is unavailable or not mapping-like;
- the private map cannot be enumerated.

The isolated suite includes `test_revision_map_interface_incompatibility_fails_closed()`. This preserves disconnected-revision detection instead of weakening it. If a future Alembic upgrade changes this private interface, the test will fail before migration work proceeds; the implementation must then be reviewed against that pinned version’s public APIs.

## 6. Tests and actual results

Syntax compilation passed for:

```text
backend/alembic_fresh_rds/env.py
backend/tools/test_fresh_rds_alembic_infrastructure.py
```

Isolated command:

```text
backend\venv\Scripts\python.exe -m unittest discover -s backend/tools -p "test_fresh_rds_alembic_infrastructure.py" -v
```

Result: **34 tests passed**.

Added coverage includes:

- user trigger on `public.alembic_version`;
- unexpected rule and RLS policy;
- custom base, range, multirange, and unrelated composite types;
- permitted implicit version-table row and array types;
- unexpected version-table columns and type/length;
- missing primary key/uniqueness behavior;
- unexpected indexes and constraints;
- catalog failure at every new inspection stage;
- duplicate version-table location and unexpected schema;
- version-query failure with credential-bearing exception text;
- incompatible private Alembic revision-map interface.

Existing endpoint, identity, empty-catalog, predecessor, ancestry, offline, import, and legacy-preservation tests also continue to pass.

All tests use synthetic connections, cursors/results, or static AST/source inspection. They cannot connect to PostgreSQL or any network endpoint.

## 7. Remaining limitations

- The default empty-database allowlist is intentionally conservative: only `public`, documented PostgreSQL system namespaces, and an optionally empty structurally valid `public.alembic_version` are accepted. Visible RDS-managed or extension-specific persistent objects fail closed until an explicitly approved target-specific allowlist exists.
- Catalog permission behavior must still be qualified with the future restricted migration role. Incomplete visibility aborts rather than being treated as empty.
- `pg_control_system()` and cluster identity remain a separate runtime permission/approval dependency from catalog inspection.
- `system_identifier` remains cluster identity only; it does not authenticate AWS, endpoint identity, or primary/replica role.
- The private Alembic revision-map dependency is pinned to the currently installed Alembic behavior and guarded by a compatibility test.
- No actual database baseline has been verified. The Part B2 baseline reconciliation report remains unavailable and was not inspected.
- The fresh-RDS `versions/` directory still contains no F0 revision.

## 8. Preservation and execution confirmation

The following were preserved: `backend/alembic/`, the legacy Alembic configuration/revision, `backend/app/database.py`, `backend/app/main.py`, application models/services, tenant authorization, and local staging safeguards.

No database, network endpoint, application, migration, AWS resource, or secret was accessed. No F0–F5 revision was created. Graphify was not modified by this report task beyond the repository-required refresh after code changes. F0 has not started.
