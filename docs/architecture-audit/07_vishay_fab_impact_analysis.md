# Vishay fab/site impact analysis

## Business fit

The proposed design correctly separates four concepts:

1. Company-owned sites (`company_sites`).
2. Site capabilities (`fab_wafer_capabilities`).
3. Time-bounded engineer assignment history (`engineer_site_assignments`).
4. Individual wafer qualification (`engineer_wafer_qualifications`).

VNL and VSIG are not companies. Engineers remain company resources. `Engineer.primary_site_id` expresses current primary placement; assignment history expresses temporary and permanent movement. `Schedule.site_id` records the site of a particular deployment. `Schedule.wafer_size` records the scheduled wafer size, while qualification rows authorize the engineer independently.

## Recommended constraints and missing fields

Add `site_code` uniqueness per company, normalized uppercase code validation, active flags, and a unique `(site_id, wafer_size)`. Add assignment type/status checks, `start_date <= end_date`, approval actor/date fields, and an invariant that `assignment.company_id = engineer.company_id = site.company_id`. Consider `effective_at`/`approved_at` if approvals can be delayed. Add indexes on engineer/date, site/date, company/site, and schedule/site/wafer.

`verified_by` and `approved_by` should reference users with SET NULL and be company-authorized. `reason` should be required for transfers if business policy demands traceability. Qualification rows need a clear level vocabulary, optional expiry/valid-through date, and a source/evidence field if certification evidence exists. These are design recommendations, not existing implementation.

## Compatibility and rollout

Keep new site columns nullable. Existing schedules remain valid with `site_id = NULL`; their `fab_site`, city, and country values remain unchanged. Do not infer VNL/VSIG from country/city/free text because the brief explicitly says historical fab values do not contain those codes. Do not convert `skills` rows automatically into qualifications.

Safe Vishay mapping: identify the Vishay company by exact company record; obtain an owner-approved mapping file of engineer → primary site and explicit historical/current assignment periods; validate each site against capability rows; create only confirmed assignment and qualification records; leave ambiguous historical records unmapped and report them. Other companies continue through the nullable legacy path.

## Free-text assumptions to replace gradually

Backend: `engineer_service.py` fab options/filtering, schedule service CRUD, readiness/matching/report/dashboard queries, upload services, and all `fab_site`/`fab_city` response construction. Frontend: `SchedulePage.tsx`, schedule mapping in `src/services/schedule.ts`, engineer filters in `src/services/engineers.ts` and `EngineersPage.tsx`, skills mapping/form in `src/services/skills.ts` and `SkillsPage.tsx`, plus reports/dashboard tables. The free-text fields should remain for compatibility while new site IDs become authoritative for enabled Vishay workflows.

Confidence: HIGH for separation/compatibility analysis; LOW for any historical mapping because the repository contains no authoritative VNL/VSIG mapping.
