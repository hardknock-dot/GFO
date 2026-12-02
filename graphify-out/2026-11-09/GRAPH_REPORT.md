# Graph Report - GFO  (2026-11-09)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2201 nodes · 9388 edges · 67 communities (55 shown, 12 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 800 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `85d8a38a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- log_audit
- ClientPortalPage.tsx
- react
- EngineerIonSkillMatrixTab.tsx
- index.ts
- Company
- upload.py
- useSchedule.ts
- client_service.py
- Schedule
- datetime
- CompanyContext.tsx
- useCompany
- get_engineer_and_verify
- EngineersPage.tsx
- ion_skill_service.py
- package.json
- fastapi
- enforce_company_isolation
- engineer_me.py
- test_account_creation_service.py
- User
- useAuth
- users.py
- settings.py
- bulk_upload
- is_main_admin
- get_schedule_and_verify
- test_staging_database_guard.py
- companies.py
- delete_requests.py
- deployment_diary_service.py
- get_weekly_review_summary
- Engineer
- engineer_deletion_requests.py
- skill_service.py
- visa_service.py
- io
- leave_service.py
- performance_service.py
- engineers.py
- UploadPage.tsx
- compilerOptions
- MissedScheduleCreate
- useVisa.ts
- config.py
- compilerOptions
- dashboard_service.py
- TestPaginationAndPerformance
- useSkills.ts
- tier_progression_service.py
- schedules.py
- SharePointServiceError
- get_db_diagnostic
- schemas/travel.py
- update_existing_performance
- .oxlintrc.json
- 0001_add_engineer_account_fields.py
- Settings
- read_root
- tsconfig.json
- vercel.json

## God Nodes (most connected - your core abstractions)
1. `User` - 327 edges
2. `Engineer` - 193 edges
3. `Company` - 138 edges
4. `Schedule` - 121 edges
5. `enforce_company_isolation()` - 94 edges
6. `react` - 89 edges
7. `useCompany()` - 88 edges
8. `useAuth()` - 80 edges
9. `Button()` - 73 edges
10. `lucide-react` - 72 edges

## Surprising Connections (you probably didn't know these)
- `test_company_theme_api()` --uses--> `User`  [INFERRED]
  scratch/test_company_theme.py → backend/app/models/user.py
- `test_api_endpoints()` --uses--> `User`  [INFERRED]
  scratch/test_deployment_diary_api.py → backend/app/models/user.py
- `test_deployment_diary_flow()` --uses--> `Engineer`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/engineer.py
- `test_deployment_diary_flow()` --uses--> `Company`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/company.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (67 total, 12 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.11
Nodes (69): AddPerformanceModal(), EmptyState(), EmptyStateProps, EngineerPhotoUploadModal(), EngineerPhotoUploadModalProps, ErrorState(), ErrorStateProps, GlobalSearch() (+61 more)

### Community 1 - "log_audit"
Cohesion: 0.06
Nodes (31): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), delete_existing_leave(), read_leaves(), update_existing_leave() (+23 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.05
Nodes (64): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+56 more)

### Community 3 - "react"
Cohesion: 0.07
Nodes (50): framer-motion, lucide-react, react, react-router-dom, App(), queryClient, ErrorBoundary, Props (+42 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.08
Nodes (62): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), EngineerIonSkillMatrixTabProps, formatDateShort(), AssessmentDraft, IonAddEditExperienceModal() (+54 more)

### Community 5 - "index.ts"
Cohesion: 0.05
Nodes (58): AddPerformanceModalProps, DeploymentDiarySection(), DeploymentDiarySectionProps, EngineerIndividualReportViewProps, useCreateDeploymentDiary(), useDeleteDeploymentDiary(), useDeploymentDiaries(), useUpdateDeploymentDiary() (+50 more)

### Community 6 - "Company"
Cohesion: 0.14
Nodes (29): global_exception_handler(), AuditLog, Company, test_engineer_deletion_requests_flow(), create_access_token(), get_password_hash(), run_all_upload_tests(), test_axcelis_date_upload() (+21 more)

### Community 7 - "upload.py"
Cohesion: 0.13
Nodes (27): Leave, MissedSchedule, Performance, Skill, Travel, Visa, OperationalAlert, CategoryReportResponse (+19 more)

### Community 8 - "useSchedule.ts"
Cohesion: 0.07
Nodes (55): useEngineerDetail(), useLeaveDetail(), usePerformanceDetail(), useScheduleDetail(), useSchedules, useUpdateScheduleCommentStatus(), useTravelDetail(), getEngineerById() (+47 more)

### Community 9 - "client_service.py"
Cohesion: 0.10
Nodes (39): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+31 more)

### Community 10 - "Schedule"
Cohesion: 0.08
Nodes (25): Schedule, create_engineer(), delete_engineer(), get_engineer_by_id(), get_engineer_filter_options(), get_engineer_report_data(), get_engineers(), get_engineers_paginated() (+17 more)

### Community 11 - "datetime"
Cohesion: 0.12
Nodes (12): Base, run_migration(), migrate_multitenant(), run_migrations(), CompanySettings, CompanyThemeSettings, EngineerDeletionRequest, UserCompany (+4 more)

### Community 12 - "CompanyContext.tsx"
Cohesion: 0.07
Nodes (44): applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_THEMES, CompanyTheme, DEFAULT_THEME, FIELD_ENGINEER_THEME (+36 more)

### Community 13 - "useCompany"
Cohesion: 0.09
Nodes (40): @tanstack/react-query, CardSkeleton(), LoadingSkeletonProps, StatCard(), StatCardProps, WorldMapDistribution(), ScheduleCommentsCard(), ScheduleCommentsCardProps (+32 more)

### Community 14 - "get_engineer_and_verify"
Cohesion: 0.08
Nodes (22): generate_engineer_report_summary(), complete_engineer_training(), create_engineer(), create_engineer_schedule(), create_engineer_visa(), delete_existing_engineer(), get_engineer_photo(), match_engineers_endpoint() (+14 more)

### Community 15 - "EngineersPage.tsx"
Cohesion: 0.09
Nodes (40): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, SearchableMultiSelect(), SearchableMultiSelectProps (+32 more)

### Community 16 - "ion_skill_service.py"
Cohesion: 0.12
Nodes (25): IonSkillAssessment, IonSkillExperience, IonSkillTool, IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse, IonSkillAssessmentUpdateItem (+17 more)

### Community 17 - "package.json"
Cohesion: 0.06
Nodes (44): allowScripts, esbuild@0.25.12, dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1 (+36 more)

### Community 18 - "fastapi"
Cohesion: 0.08
Nodes (13): get_db(), get_dashboard(), delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule(), read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts() (+5 more)

### Community 19 - "enforce_company_isolation"
Cohesion: 0.13
Nodes (19): create_ion_experience(), delete_ion_assessment(), delete_ion_experience(), get_company_ion_skills_summary(), get_engineer_current_skills(), get_engineer_skills_history(), get_single_ion_experience(), list_ion_experiences() (+11 more)

### Community 20 - "engineer_me.py"
Cohesion: 0.10
Nodes (17): ContactUpdatePayload, create_my_pto_request(), delete_my_skill(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves(), get_my_next_schedule(), get_my_performance() (+9 more)

### Community 21 - "test_account_creation_service.py"
Cohesion: 0.08
Nodes (24): batch_provision_and_export_credentials(), generate_temporary_password(), verify_password(), create_user_account(), generate_unique_username(), normalize_name_for_username(), bypass_staging_guard_for_sqlite_unit_tests(), db_session() (+16 more)

### Community 22 - "User"
Cohesion: 0.12
Nodes (18): User, check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user() (+10 more)

### Community 23 - "useAuth"
Cohesion: 0.15
Nodes (38): useAuth(), useCreateEngineerMeLeave(), useCreateEngineerMeSkill(), useDeleteEngineerMeSkill(), useEngineerMe(), useEngineerMeCurrentSchedule(), useEngineerMeNextSchedule(), useEngineerMePerformance() (+30 more)

### Community 24 - "users.py"
Cohesion: 0.13
Nodes (21): get_accessible_companies(), get_me(), login(), logout(), refresh(), check_global_admin(), create_new_user(), delete_user_account() (+13 more)

### Community 25 - "settings.py"
Cohesion: 0.09
Nodes (14): read_companies(), get_company_theme(), update_company_theme(), check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id(), update_settings() (+6 more)

### Community 26 - "bulk_upload"
Cohesion: 0.10
Nodes (23): BulkUpload, bulk_upload(), clean_val(), download_report(), get_upload_detail(), get_upload_history(), map_engineer_header(), norm_date() (+15 more)

### Community 27 - "is_main_admin"
Cohesion: 0.17
Nodes (16): EngineerStatusChangeRequest, approve_status_change_request(), list_engineer_status_change_requests(), reject_status_change_request(), request_engineer_status_change(), require_manager_or_admin(), EngineerStatusChangeRequestCreate, EngineerStatusChangeRequestResponse (+8 more)

### Community 28 - "get_schedule_and_verify"
Cohesion: 0.12
Nodes (13): create_schedule_missed_schedule(), create_schedule_performance(), create_schedule_travel(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness() (+5 more)

### Community 29 - "test_staging_database_guard.py"
Cohesion: 0.15
Nodes (21): verify_local_staging_database(), fix_date_order(), swap_month_day(), test_both_swapped(), test_end_swapped_start_unswapped(), test_genuinely_invalid_date_order(), test_user_exact_case_start_swapped_end_unswapped(), create_mock_session() (+13 more)

### Community 30 - "companies.py"
Cohesion: 0.14
Nodes (13): create_company_endpoint(), delete_company_endpoint(), update_company_endpoint(), CompanyCreate, CompanyResponse, CompanyUpdate, create_company(), delete_company() (+5 more)

### Community 31 - "delete_requests.py"
Cohesion: 0.15
Nodes (15): DeleteRequest, approve_delete_request(), create_delete_request(), list_delete_requests(), reject_delete_request(), DeleteRequestCreate, DeleteRequestResponse, Config (+7 more)

### Community 32 - "deployment_diary_service.py"
Cohesion: 0.14
Nodes (11): DeploymentDiary, DeploymentDiaryCreate, DeploymentDiaryUpdate, create_deployment_diary(), delete_deployment_diary(), enrich_diary_metadata(), get_active_schedules_for_engineer(), get_deployment_diaries() (+3 more)

### Community 33 - "get_weekly_review_summary"
Cohesion: 0.11
Nodes (11): get_tier_progression_tasks(), review_tier_progression_task(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, MissingFeedbackItem, OverdueActionItem (+3 more)

### Community 34 - "Engineer"
Cohesion: 0.18
Nodes (15): Engineer, EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy() (+7 more)

### Community 35 - "engineer_deletion_requests.py"
Cohesion: 0.17
Nodes (12): approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request(), request_engineer_deletion(), EngineerDeletionRequestCreate, EngineerDeletionRequestResponse, EngineerDeletionRequestReview, approve_deletion_request() (+4 more)

### Community 36 - "skill_service.py"
Cohesion: 0.14
Nodes (10): create_my_skill(), create_engineer_skill(), SkillCreate, SkillResponse, SkillUpdate, create_skill(), delete_skill(), get_engineer_skills() (+2 more)

### Community 37 - "visa_service.py"
Cohesion: 0.17
Nodes (11): UserOwnerSummary, VisaCommentStatusUpdate, VisaCommentUpdate, VisaCreate, VisaResponse, VisaUpdate, create_visa(), delete_visa() (+3 more)

### Community 38 - "io"
Cohesion: 0.17
Nodes (19): create_test_excel_bytes(), create_test_excel_bytes(), get_auth_token(), test_upload_photo_cross_company_rejection(), test_upload_photo_invalid_file_format(), test_upload_photo_oversized_file(), test_upload_photo_sharepoint_failure_rolls_back(), test_upload_photo_success_updates_db_and_audit() (+11 more)

### Community 39 - "leave_service.py"
Cohesion: 0.15
Nodes (9): create_engineer_leave(), LeaveCreate, LeaveResponse, LeaveUpdate, create_leave(), delete_leave(), get_engineer_leaves(), get_leaves_paginated() (+1 more)

### Community 40 - "performance_service.py"
Cohesion: 0.16
Nodes (9): PerformanceCreate, PerformanceResponse, PerformanceUpdate, create_performance(), delete_performance(), get_engineer_performance(), get_performance_paginated(), get_schedule_performance() (+1 more)

### Community 41 - "engineers.py"
Cohesion: 0.20
Nodes (7): upload_engineer_photo(), EngineerCreate, EngineerResponse, EngineerUpdate, validate_email_val(), validate_phone_val(), MissedScheduleResponse

### Community 42 - "UploadPage.tsx"
Cohesion: 0.18
Nodes (13): FileUpload(), FileUploadProps, useUploadHistory(), useUploadHistoryById(), getStatusBadgeColor(), UploadPage(), getUploadHistory(), getUploadHistoryById() (+5 more)

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "MissedScheduleCreate"
Cohesion: 0.13
Nodes (5): MissedScheduleCreate, create_missed_schedule(), delete_missed_schedule(), get_engineer_missed_schedules(), get_schedule_missed_schedules()

### Community 45 - "useVisa.ts"
Cohesion: 0.25
Nodes (16): useExpiringVisas(), useProgressiveVisa(), useRenewVisa(), useUpdateVisaCommentStatus(), useVisaDetail(), createVisaRecord(), deleteVisaRecord(), getEngineerVisas() (+8 more)

### Community 46 - "config.py"
Cohesion: 0.14
Nodes (4): get_safe_database_url(), run_migrations_offline(), run_migrations_online(), run_supabase_test()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "dashboard_service.py"
Cohesion: 0.31
Nodes (8): ActionChecklistItem, CountryDistributionItem, DashboardMetricsResponse, DeploymentTrendMonth, KPIStats, RecentActivityItem, StatusDistributionItem, get_dashboard_metrics()

### Community 51 - "useSkills.ts"
Cohesion: 0.32
Nodes (12): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useUpdateSkill(), createSkill(), deleteSkill(), getEngineerSkills() (+4 more)

### Community 52 - "tier_progression_service.py"
Cohesion: 0.32
Nodes (7): ReviewTask, evaluate_engineer_tier_progression(), generate_tier_progression_tasks(), get_next_tier(), get_tier_progression_tasks(), normalize_tier_string(), process_tier_review_task()

### Community 53 - "schedules.py"
Cohesion: 0.29
Nodes (7): AssignedEngineerSummary, ScheduleCommentStatusUpdate, ScheduleCommentUpdate, ScheduleCreate, ScheduleMarkAddressedResponse, ScheduleResponse, ScheduleUpdate

### Community 55 - "get_db_diagnostic"
Cohesion: 0.29
Nodes (3): get_db_diagnostic(), get_db_health(), get_health()

### Community 56 - "schemas/travel.py"
Cohesion: 0.36
Nodes (3): TravelCreate, TravelResponse, TravelUpdate

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

## Knowledge Gaps
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `User` to `log_audit`, `Company`, `upload.py`, `client_service.py`, `datetime`, `get_engineer_and_verify`, `ion_skill_service.py`, `fastapi`, `enforce_company_isolation`, `engineer_me.py`, `test_account_creation_service.py`, `users.py`, `settings.py`, `bulk_upload`, `is_main_admin`, `get_schedule_and_verify`, `test_staging_database_guard.py`, `companies.py`, `delete_requests.py`, `get_weekly_review_summary`, `engineer_deletion_requests.py`, `skill_service.py`, `visa_service.py`, `io`, `leave_service.py`, `engineers.py`, `config.py`, `TestPaginationAndPerformance`, `test_engineer_search_advanced.py`, `schedules.py`, `update_existing_performance`?**
  _High betweenness centrality (0.150) - this node is a cross-community bridge._
- **Are the 226 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 226 INFERRED edges - model-reasoned connections that need verification._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.10916316035530622 - nodes in this community are weakly interconnected._
- **Why does `Engineer` connect `Engineer` to `log_audit`, `Company`, `upload.py`, `client_service.py`, `Schedule`, `datetime`, `get_engineer_and_verify`, `ion_skill_service.py`, `enforce_company_isolation`, `engineer_me.py`, `test_account_creation_service.py`, `User`, `bulk_upload`, `is_main_admin`, `get_schedule_and_verify`, `delete_requests.py`, `deployment_diary_service.py`, `get_weekly_review_summary`, `engineer_deletion_requests.py`, `skill_service.py`, `visa_service.py`, `io`, `leave_service.py`, `performance_service.py`, `config.py`, `dashboard_service.py`, `test_engineer_search_advanced.py`, `tier_progression_service.py`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 97 inferred relationships involving `Engineer` (e.g. with `Schedule` and `create_new_deployment_diary()`) actually correct?**
  _`Engineer` has 97 INFERRED edges - model-reasoned connections that need verification._
- **Should `log_audit` be split into smaller, more focused modules?**
  _Cohesion score 0.058276333789329685 - nodes in this community are weakly interconnected._
- **Why does `react` connect `react` to `EngineerProfilePage.tsx`, `ClientPortalPage.tsx`, `EngineerIonSkillMatrixTab.tsx`, `index.ts`, `useSchedule.ts`, `UploadPage.tsx`, `CompanyContext.tsx`, `useCompany`, `EngineersPage.tsx`, `package.json`, `useAuth`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._