# Part B4A.2 — Final fresh-RDS migration safety review

Status: final infrastructure hardening before F0. No F0–F5 revisions, database operation, network operation, application startup, Alembic command, AWS operation, or secret access was performed.

## Exact changes

### `backend/alembic_fresh_rds/env.py`

- Expanded catalog inspection from `pg_class` relations to:
  - user schemas and schema visibility;
  - relations and partitioned relations;
  - functions/procedures;
  - user-defined enum/domain/composite types;
  - extensions;
  - collations;
  - event triggers;
  - foreign servers;
  - publications.
- Defined explicit system-schema exclusions: `pg_catalog`, `information_schema`, `pg_toast%`, `pg_temp_%`, and `pg_toast_temp_%`.
- Required the only non-system schema to be `public`.
- Made the version table schema explicit as `public.alembic_version` and used fixed quoted qualification in the version query.
- Allowed an empty `public.alembic_version` only when it is the only persistent user relation and no unexpected catalog object exists.
- Rejected custom schemas, unexpected relations, routines, extensions, collations, event triggers, foreign servers, publications, user-defined types, duplicate version tables, and catalog failures.
- Added normalized endpoint binding with lower-case, trailing-DNS-dot removal, and IDNA normalization.
- Bound the configured database URL host to the independently attested endpoint identity without DNS resolution.
- Kept endpoint identity, connected server address/port, PostgreSQL system identifier, environment, and deployment attestation as separate checks.
- Made initial versus incremental migration mode explicit.
- Required initial F0 approval plus proven empty version/catalog state.
- Required a concrete predecessor revision for incremental releases.
- Rejected missing, symbolic, unknown, legacy, or unexpected predecessor state.

### `backend/tools/test_fresh_rds_alembic_infrastructure.py`

Added isolated mock/static tests covering catalog object classes, ancestry, endpoint binding, predecessor authorization, version-table qualification, failure ordering, and error redaction.

## Definition of an acceptable empty database

For this fresh-RDS environment, an acceptable empty database is:

1. The target identity has already passed.
2. The catalog can be queried completely by the restricted migration role.
3. The only visible non-system schema is `public`.
4. No persistent user-defined relation, routine, type, extension, collation, event trigger, foreign server, or publication exists.
5. There is no `public.alembic_version`, or there is exactly one standard `public.alembic_version` table with zero rows and only its expected implicit composite row type.
6. No version row exists.

The following are explicitly excluded from the user-object emptiness decision because they are PostgreSQL system namespaces: `pg_catalog`, `information_schema`, `pg_toast%`, `pg_temp_%`, and `pg_toast_temp_%`. RDS-specific or extension-specific schemas are not assumed to be harmless; if visible, they fail the default check until a separately approved target-specific allowlist exists.

Catalog errors, denied schema visibility, missing `public`, unexpected object classes, an unexpected version-table schema, or incomplete results never count as empty.

## Endpoint-binding strategy

The future target configuration now requires:

- `ORMP_FRESH_RDS_DATABASE_URL`
- `ORMP_FRESH_RDS_EXPECTED_ENDPOINT_IDENTITY`
- `ORMP_FRESH_RDS_EXPECTED_SERVER_IDENTITY`
- `ORMP_FRESH_RDS_EXPECTED_SYSTEM_IDENTIFIER`
- `ORMP_FRESH_RDS_EXPECTED_DATABASE`
- `ORMP_FRESH_RDS_EXPECTED_ENVIRONMENT`
- `ORMP_FRESH_RDS_APPROVED_DEPLOYMENT_IDENTITY`

`load_target_configuration()` parses the URL with SQLAlchemy’s URL parser, normalizes the URL host and expected endpoint identity, and rejects a mismatch before migration-state inspection. Hostname normalization lowercases, strips trailing DNS dots, and applies IDNA encoding. No DNS lookup is performed, because a resolved IP is not a stable endpoint identity.

RDS endpoint and RDS Proxy/alias handling is intentionally strict:

- The independently attested endpoint must be the actual configured connection endpoint after normalization.
- A proxy or approved DNS alias may be used only when that proxy/alias is itself the configured URL host and is independently attested.
- An underlying RDS endpoint must not be substituted for a proxy/alias hostname.
- No alias map, AWS endpoint, ARN, proxy identifier, or identity provider is invented by this phase.

After connection, `verify_runtime_database_identity()` separately checks:

- `current_database()` against expected database;
- `inet_server_addr():inet_server_port()` against expected connected-server identity;
- `system_identifier` from `pg_control_system()` against the explicitly supplied expected cluster identifier.

The connected address is never compared directly with the endpoint hostname. `system_identifier` identifies a PostgreSQL cluster, not an endpoint or primary/replica role. `cluster_name` is collected only as supplementary information and is not trusted as a unique identity.

If `pg_control_system()` is unavailable to the restricted migration role, or returns no system identifier, the environment fails closed. A future approved alternative would need independent design and authorization.

## Predecessor authorization contract

The future runner must provide `fresh_rds_migration_mode` through protected Alembic configuration attributes.

### Initial F0

Required attributes:

```text
fresh_rds_migration_mode = "initial"
fresh_rds_initial_empty_approved = True
fresh_rds_expected_predecessor = absent or None
```

The environment then requires:

- no current version row;
- verified acceptable-empty catalog state;
- concrete reviewed fresh-RDS head target;
- no unexpected object or schema.

An existing version row, application object, custom schema, or unapproved catalog object aborts the run.

### Incremental release

Required attributes:

```text
fresh_rds_migration_mode = "incremental"
fresh_rds_expected_predecessor = "<concrete-known-fresh-revision>"
```

The predecessor must be a known concrete revision in the actual fresh-RDS ancestry. The current `alembic_version` state must contain exactly one row and match it byte-for-byte. Missing, symbolic (`head`, `heads`, `base`), legacy, unknown, or unexpected current revisions abort the run.

The environment never infers expected predecessor state from the database. It does not select a predecessor from the current head, file order, or branch labels.

## Version-table decision

The standard table name is retained with one explicit schema:

```text
public.alembic_version
```

The same `public` schema is used in catalog validation, duplicate-location checks, and the quoted SQL query:

```sql
SELECT version_num
FROM "public"."alembic_version"
ORDER BY version_num
```

Any `alembic_version` object outside `public` is rejected because the default Alembic version schema is not being inferred from `search_path`. Multiple version-table objects are rejected. The Alembic environment continues to use the standard `alembic_version` name; the future configuration must set the same schema explicitly when configuring Alembic.

## Fresh-lineage behavior

`validate_single_fresh_head()` now requires:

- exactly one head;
- exactly one root;
- the root has `down_revision = None`;
- the root has exactly `branch_labels = {"fresh_rds"}`;
- every loaded revision is reachable from that root to the single head;
- no legacy or disconnected revision exists.

Descendant branch labels are not required. Version-row membership is derived from the actual root ancestry, so an F0→F1→F2 graph where only F0 carries the branch label is valid.

## Tests and results

Syntax compilation passed for:

```text
backend/alembic_fresh_rds/env.py
backend/tools/test_fresh_rds_alembic_infrastructure.py
```

Isolated test command:

```text
backend\venv\Scripts\python.exe -m unittest discover -s backend/tools -p "test_fresh_rds_alembic_infrastructure.py" -v
```

Result: **29 tests passed**.

Coverage includes:

- custom empty schema;
- user-defined function, type/enum, and extension;
- catalog failure in each inspection stage;
- duplicate and unexpected version-table locations;
- version-query failure and credential-bearing error redaction;
- normalized URL/endpoint matching;
- RDS Proxy/alias contract behavior;
- initial F0 empty approval;
- missing, correct, and incorrect incremental predecessors;
- F0→F1→F2 actual ancestry;
- multiple roots, heads, and disconnected revisions;
- identity-before-version-inspection ordering;
- missing/restricted PostgreSQL cluster identity;
- offline approval without network access.

All tests use synthetic mocks or static inspection. No test connects to PostgreSQL, Supabase, RDS, or any network endpoint.

## Remaining limitations

- The PostgreSQL catalog allowlist is deliberately conservative. Visible RDS-managed or extension-specific persistent objects fail closed until a target-specific allowlist is approved.
- Catalog visibility is assumed complete only when every visible non-system schema reports `USAGE`; catalog permission and RDS behavior still require authorized qualification.
- `pg_control_system()` may not be permitted to the eventual migration role; that must be resolved by an approved alternative or the migration will remain blocked.
- Endpoint attestation, deployment attestation, environment selection, and expected cluster identifier must come from independently controlled future-runner inputs. Equality of strings is not AWS authentication.
- The future runner must bind those attestations to the actual connection target, manual approval, backup evidence, and concrete revision target.
- No F0–F5 schema revision exists yet.

The Part B2 baseline reconciliation report remains unavailable and was not inspected.

## Preservation and execution confirmation

The following were not modified: `backend/alembic/`, existing legacy revisions, `backend/app/database.py`, `backend/app/main.py`, application models/services, tenant authorization, and local staging safeguards.

No database, network endpoint, application, migration, AWS resource, or secret was accessed. No F0 work was started.
