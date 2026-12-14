# Database schema audit

## ORM inventory

The supplied table list is represented by model classes as follows. All 21 supplied table names have a corresponding ORM class in the repository; model/migration fidelity is not uniform.

| Table | Model | Key observations |
|---|---|---|
| `companies` | `Company` | UUID key; name, short name, logo, active flag, timestamps. |
| `users` | `User` | UUID key; nullable `company_id` and `engineer_id`; role; active/login fields; `user_companies` relationship. |
| `user_companies` | `UserCompany` | UUID key; FKs to users/companies; indexed FKs; unique `(user_id, company_id)`. |
| `engineers` | `Engineer` | UUID key; `company_id` is required but has no ORM FK; `lam_id` maps to DB `employee_id`; `primary_tool_type` maps to `primary_tool`. |
| `schedules` | `Schedule` | Engineer FK RESTRICT; senior engineer FK SET NULL; owner FK SET NULL; free-text country/city/site and status. |
| `skills` | `Skill` | Engineer ID is required but not declared as ORM FK; free-text fab/wafer/tool/role and qualification-like flags. |
| `audit_logs` | `AuditLog` | JSON old/new values; nullable company/entity IDs; user/company are not ORM FKs. |
| `leaves` | `Leave` | Engineer ID has no ORM FK; owner FK SET NULL. |
| `visa_details` | `Visa` | Engineer FK RESTRICT; owner FK SET NULL. |
| `travel_arrangements` | `Travel` | Schedule FK RESTRICT; owner FK SET NULL. |
| `performances` | `Performance` | Schedule ID has no ORM FK; owner FK SET NULL; numeric score. |
| `missed_schedules` | `MissedSchedule` | Schedule FK RESTRICT; owner FK SET NULL. |
| `company_settings` | `CompanySettings` | Company FK CASCADE; unique company. |
| `company_theme_settings` | `CompanyThemeSettings` | Company FK CASCADE; unique company. |
| `deployment_diary` | `DeploymentDiary` | Engineer/company/schedule FKs; schedule SET NULL. |
| `delete_requests` | `DeleteRequest` | Company FK RESTRICT; polymorphic entity ID. |
| `engineer_deletion_requests` | `EngineerDeletionRequest` | Engineer SET NULL; requester RESTRICT; company CASCADE; reviewer SET NULL. |
| `engineer_status_change_requests` | `EngineerStatusChangeRequest` | Engineer SET NULL; requester RESTRICT; company RESTRICT; reviewer SET NULL. |
| `review_tasks` | `ReviewTask` | Company/engineer RESTRICT; reviewer SET NULL; status string. |
| `ion_skill_tools` | `IonSkillTool` | UUID key; unique tool name; active/order fields. |
| `ion_skill_experiences` | `IonSkillExperience` | Engineer CASCADE; company RESTRICT; location/date/notes. |
| `ion_skill_assessments` | `IonSkillAssessment` | Experience CASCADE; engineer/company/tool RESTRICT; unique experience/tool and skill-level check 1–4. |
| `bulk_uploads` | `BulkUpload` | Company RESTRICT; uploader SET NULL; counters/status. |

## Fields relevant to Vishay

`Engineer` currently has `company_id`, `orbit_id`, aliased `employee_id`, string `status`, `primary_tool`, and `date_of_joining`. It has no site reference. `Schedule` has `engineer_id`, `support_type`, `country`, nullable `fab_city`, nullable `fab_site`, dates, string `schedule_status`, `owner_id`, and `senior_engineer_id`; it has no site or wafer FK. `Skill` has nullable string `country`, `fab`, `wafer_size`, tool/role/date fields and boolean qualification-adjacent fields, but no controlled qualification model.

The audit-log shape supports site/assignment events through `entity_type`, `entity_id`, `old_values`, and `new_values`, but does not itself enforce tenant or site integrity.

## Supplied-schema comparison

The supplied schema list matches the repository table names, but exact production columns/types are UNVERIFIED because no Supabase connection or live metadata query was used. Static fresh-RDS migrations are the authoritative repository-side comparison. Several ORM declarations omit foreign keys that fresh migrations define, notably engineer/company, skills/engineer, leaves/engineer, performance/schedule, and audit-log references.

## Proposed design assessment

The four proposed tables are directionally appropriate: sites and capabilities are company-owned; assignments preserve history; qualifications are separate from the existing Skills module. Required constraints should include unique `(company_id, site_code)`, unique `(site_id, wafer_size)`, site/company consistency for assignments, non-overlapping active assignments per engineer, date checks, controlled assignment/status values, and a unique active qualification per engineer/wafer size if business rules allow only one current level. `company_id` on assignments is redundant but useful for indexed authorization; it must be checked against both engineer and site.

Use repository conventions: PostgreSQL UUID, explicit `uuid4` defaults where models use them, `Date` for business dates, `DateTime` with `datetime.utcnow`, and explicit `ondelete`. `primary_site_id`, `schedules.site_id`, and `schedules.wafer_size` should be nullable initially to preserve non-Vishay and historical rows. Site and qualification writes must be audited.

Confidence: HIGH for ORM declarations; MEDIUM for production comparison; HIGH for the recommendation to keep qualifications separate from `skills`.
