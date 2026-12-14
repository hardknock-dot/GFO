# Graphify analysis

## Existing graph and commands

`graphify-out/graph.json` already existed and was queried before source search, per repository instructions. The graph reports 2,569 nodes. `graphify-out/GRAPH_REPORT.md` reports a corpus of 330 files and approximately 378,728 words. The installed skill documentation identifies these commands:

```text
graphify query "<question>"
graphify path "<A>" "<B>"
graphify explain "<concept>"
graphify update .
```

The audit used targeted queries for frontend/backend architecture, models and migrations, engineer/schedule workflows, and multitenant authorization. Representative graph nodes include `Engineer`, `Schedule`, `User`, `get_user_authorized_company_ids()`, `enforce_company_isolation()`, `create_engineer()`, `get_engineers_paginated()`, `create_schedule()`, `update_schedule()`, `create_skill()`, and `f5_integrity` migration infrastructure.

## Indexed and omitted content

The existing manifest indexes backend Python, frontend TypeScript/TSX, project Markdown, migration files, tests, package metadata, and converted spreadsheet/template documents. `node_modules`, `.git`, the backend virtual environment, and most build/binary artifacts are not represented as application nodes. `.env` is not reported by the graph and was not read. Generated `graphify-out` sidecars are graph tooling artifacts, not application implementation.

UNVERIFIED: a fresh `graphify detect` was not run because the graph already existed and the task required an investigation without unnecessary graph rebuilds. The report/manifest are the evidence for the indexed corpus.

## Relationship findings

Graphify shows the engineer and schedule domains as central, cross-community abstractions. Schedule service nodes connect to engineer verification, performance, travel, missed-schedule, dashboard, and reporting nodes. Engineer nodes connect to skills, visa, leave, deletion/status workflows, matching, and self-service. Authorization nodes bridge routers and services rather than being confined to frontend guards.

The graph also surfaces two migration communities: the legacy single-revision Alembic directory and the isolated fresh-RDS lineage. They should be treated as distinct deployment systems until an explicit release decision joins them.

## Limitations

Graphify is strongest for imports, declarations, calls, and named relationships. It cannot prove runtime database contents, actual Supabase schema state, dynamic SQL results, or historical fab assignments. Those are marked UNVERIFIED below where relevant. No production connection or SQL mutation was performed.
