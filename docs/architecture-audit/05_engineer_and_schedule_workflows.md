# Engineer, schedule, and skill workflows

## Engineer management

Graphify traces the main paths to `backend/app/routers/engineers.py`, `backend/app/services/engineer_service.py`, `backend/app/models/engineer.py`, and `backend/app/schemas/engineer.py`.

| Workflow | Actual path | Site impact |
|---|---|---|
| Create | `EngineersPage` → `src/services/engineers.ts:createEngineer` → `POST /api/engineers` → `create_engineer` → `engineer_service` → `Engineer`. | Add optional primary site only for enabled companies; validate site belongs to engineer company. |
| Update | `updateEngineer` → `PUT /api/engineers/{id}` → `update_existing_engineer` → service/model. | Primary-site changes require transfer semantics, not ordinary profile update. |
| Delete/deactivate | `DELETE /api/engineers/{id}` and deletion-request routes/services. | Assignment history must be retained; site rows must not cascade-delete history. |
| Status | `engineer_status_change_requests` and status service/router. | Do not conflate employment status with assignment status. |
| Fetch/filter | `get_engineers_paginated`, options, matching service; filters include company, fab, skill, wafer. | Existing fab filter is `Schedule.fab_site` free text. |

## Scheduling

`src/services/schedule.ts` maps `fab_city`, `fab_site`, `country`, and `schedule_status`; `SchedulePage.tsx` renders free-text fab city/site inputs. Backend routes are in `routers/schedules.py` and nested engineer schedule routes in `routers/engineers.py`; business logic is in `schedule_service.py`, with readiness in `readiness_service.py`.

Create/update currently validate date ordering only. The repository does not demonstrate a site capability check, wafer qualification check, or general date-overlap conflict check. These are NEW REQUIREMENTS. Existing linked records include travel, performance, and missed schedules, so changing schedule identity/ownership has downstream effects.

## Skills

`src/services/skills.ts`, `SkillsPage.tsx`, `routers/skills.py`, nested engineer skill routes, `skill_service.py`, `SkillCreate/Update`, and `Skill` form the current matrix workflow. `wafer_size` and `fab` are optional strings. Existing skills are experience/competency records, not authoritative wafer qualifications. Do not convert them automatically.

## Change hotspots

Site/wafer changes touch: `Engineer`, `Schedule`, `Skill` schemas/models; engineer/schedule/skill services and routers; `src/services/engineers.ts`, `schedule.ts`, `skills.ts`; `EngineersPage.tsx`, `SchedulePage.tsx`, engineer profile tabs, dashboard/report queries, upload templates/services, matching/readiness services, and audit calls. `engineer_service.py` explicitly builds fab filters from `Schedule.fab_site` and wafer filters from `Skill.wafer_size`.

Confidence: HIGH for identified files and field usage; MEDIUM for conflict behavior because no dedicated conflict implementation was found in the inspected services.
