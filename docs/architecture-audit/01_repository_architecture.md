# Repository architecture

Audit date: 2026-12-10. Scope: read-only source and migration inspection. No application source, database, or migration was changed.

## Executive summary

GFO is a Vite/React frontend backed by a FastAPI application using SQLAlchemy and PostgreSQL/Alembic. The frontend is route-driven from `src/App.tsx`; the backend registers routers in `backend/app/main.py`. Engineers, schedules, and skills are separate REST workflows, with schedules and skills currently carrying free-text fab/wafer attributes. Multi-company access is implemented in backend authorization and repeated in service queries, with frontend company context used for selection and request parameters.

## Entrypoints and major boundaries

| Area | Evidence | Responsibility |
|---|---|---|
| Frontend bootstrap | `src/main.tsx` | Creates the React root and renders `App`. |
| Frontend composition/routing | `src/App.tsx` | Providers, React Router routes, route guards, error boundary. |
| Company context | `src/context/CompanyContext.tsx` | Loads/selects companies, persists active company in local storage, applies themes. |
| Auth context/guards | `src/context/AuthContext.tsx`, `src/components/common/RouteGuards.tsx` | Token/user state and UI route protection. |
| Backend app | `backend/app/main.py` | FastAPI app, `/api` router registration, global exception handler. |
| Database | `backend/app/database.py` | SQLAlchemy engine/session/base. |
| Models | `backend/app/models/*.py` | ORM table declarations. |
| Schemas | `backend/app/schemas/*.py` | Pydantic request/response validation. |
| Business services | `backend/app/services/*.py` | Query, mutation, validation, audit, and reporting logic. |

## Frontend surface

The main business pages are `src/pages/EngineersPage.tsx`, `SchedulePage.tsx`, `SkillsPage.tsx`, `DashboardPage.tsx`, `ReportsPage.tsx`, `SettingsPage.tsx`, `UserManagementPage.tsx`, and `CompanySelectionPage.tsx`. Shared controls include `src/components/common/Table.tsx`, `src/components/forms/*`, `src/components/layout/*`, and `src/components/common/RouteGuards.tsx`.

API clients are in `src/services/engineers.ts`, `schedule.ts`, `skills.ts`, `dashboard.ts`, `reports.ts`, `company.ts`, `auth.ts`, and `axios.ts`. React Query hooks under `src/hooks/` wrap those services.

## Backend surface

`backend/app/main.py` registers authentication, users/admin, companies, engineers, skills, schedules, dashboard, reports, settings, uploads, deployment diary, ION skills, client portal, and review/tier routers. The engineer and schedule dependency paths identified by Graphify are:

`EngineersPage → src/services/engineers.ts → /api/engineers → backend/app/routers/engineers.py → engineer_service.py → Engineer`.

`SchedulePage → src/services/schedule.ts → /api/schedules or /api/engineers/{id}/schedules → routers/schedules.py or routers/engineers.py → schedule_service.py → Schedule`.

`SkillsPage → src/services/skills.ts → /api/skills or /api/engineers/{id}/skills → routers/skills.py or routers/engineers.py → skill_service.py → Skill`.

## Audit boundaries

`backend/app/services/audit_service.py` is called from engineer, schedule, skill, admin, company-theme, and related mutation paths. Authorization is centralized primarily in `backend/app/services/auth_service.py`, but query scoping remains a service/router responsibility. This is a material review point for any site-level authorization.

Confidence: HIGH for entrypoints and route structure; MEDIUM for complete runtime call coverage because Graphify is structural and some dynamic SQL/query construction is not fully recoverable from AST edges.
