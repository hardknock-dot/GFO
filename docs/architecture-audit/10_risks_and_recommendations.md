# Risks and recommendations

## Impact matrix

| Feature | Existing file | Existing behavior | Required change | Risk | Dependencies |
|---|---|---|---|---|---|
| ORM engineer | `models/engineer.py` | Company resource; no site FK. | Add nullable primary site and transfer service. | HIGH | Sites, assignments, auth. |
| ORM schedule | `models/schedule.py` | Free-text fab/city/country; no wafer. | Add nullable site/wafer and validation. | HIGH | Capabilities, qualifications. |
| Skills | `models/skill.py`, `skill_service.py` | Free-text fab/wafer competency matrix. | Keep separate; add qualification module. | HIGH | Qualification policy. |
| Migrations | `backend/alembic*` | Two isolated lineages; legacy head vs fresh head. | Choose target lineage explicitly. | CRITICAL | Deployment decision. |
| Engineer UI/API | `EngineersPage.tsx`, engineer router/service | CRUD/filter by company/fab/skills. | Primary-site and assignment UI/API. | HIGH | Site endpoints, audit. |
| Schedule UI/API | `SchedulePage.tsx`, schedule router/service | Free-text site; date-order validation. | Site/wafer selectors and capability checks. | HIGH | Qualification service. |
| Dashboards/reports | dashboard/report services/pages | Aggregates by company, geography, schedules. | Add site/wafer dimensions and null handling. | MEDIUM | Query review. |
| Audit | `audit_service.py`, `AuditLog` | JSON old/new values, company context. | Add assignment/qualification events. | MEDIUM | Actor/approval rules. |
| Auth | `auth_service.py`, route guards | Company isolation, role aliases, frontend guards. | Server-side site policy. | CRITICAL | Business site-scope decision. |
| Uploads | upload services/templates | Bulk engineer/schedule/skill imports. | Validate new IDs and preserve legacy rows. | HIGH | Mapping/versioning. |
| Tests | `backend/app/test_*`, `backend/tools/*` | Broad backend/static coverage; no site tests. | Add matrix/security/migration tests. | HIGH | Test fixture design. |

## Highest-priority recommendations

1. Confirm whether site authorization is company-wide or user/site-specific for Vishay.
2. Confirm the production database lineage before writing a migration; never use generic `head` as the decision.
3. Introduce site/capability/assignment/qualification services before changing free-text behavior.
4. Preserve null site IDs and legacy free-text values for historical and non-Vishay compatibility.
5. Treat all historical VNL/VSIG mapping as explicit, owner-approved data, not inference.
6. Make all capability, qualification, and assignment checks backend-enforced and reusable across CRUD, uploads, matching, readiness, reports, and self-service.

## Decisions still required

- Exact Vishay company UUID and activation/feature-flag mechanism.
- Whether users may see both VNL and VSIG or require site permissions.
- Assignment status/type vocabulary and approval workflow.
- Whether qualifications expire, allow multiple active levels, or require evidence.
- Whether schedule wafer size is required for all Vishay schedules or only selected support types.
- Whether permanent transfer closes a current assignment automatically.
- Production migration lineage and deployment approval process.

## Confidence register

| Finding | Confidence |
|---|---|
| React/FastAPI entrypoints and router registration | HIGH |
| ORM field names/types and free-text fab/wafer behavior | HIGH |
| Fresh-RDS revision chain and `f5_integrity` head | HIGH |
| Live Supabase schema equality | UNVERIFIED |
| Historical VNL/VSIG assignments | UNVERIFIED / LOW |
| Complete authorization coverage across every endpoint | MEDIUM |
| Absence of a general schedule conflict/wafer capability implementation | MEDIUM-HIGH |

## Final architecture summary

The repository is a company-scoped engineer resource and schedule portal with strong existing backend authorization patterns but distributed query enforcement. Vishay sites should be additive, company-owned reference data with explicit assignment history and independent wafer qualifications. The safest implementation is a feature-gated, nullable, additive rollout anchored to an explicitly selected Alembic lineage, with backend validation and audit coverage before frontend migration of free-text inputs.
