# Graph Report - GFO  (2026-11-12)

## Corpus Check
- 318 files · ~372,944 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 13 file(s) not represented in the graph (top: (none) 3, .example 2, .ini 2)

## Summary
- 2452 nodes · 9858 edges · 91 communities (68 shown, 23 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 707 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `85d8a38a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- get_audit_logs
- ClientPortalPage.tsx
- react
- EngineerIonSkillMatrixTab.tsx
- index.ts
- Engineer
- engineer_service.py
- useSchedule.ts
- client_service.py
- company_service.py
- datetime
- CompanyContext.tsx
- UploadPage.tsx
- get_engineer_and_verify
- dashboard_service.py
- ion_skill_service.py
- package.json
- enforce_company_isolation
- test_account_creation_service.py
- engineer_me.py
- AuthContext.tsx
- pydantic
- useAuth
- users.py
- delete_requests.py
- bulk_upload
- DashboardPage.tsx
- engineers.py
- inspect_db_metadata.py
- routers/deployment_diary.py
- report_service.py
- auth.py
- alembic_fresh_rds/env.py
- test_staging_database_guard.py
- engineer_status_change_request_service.py
- test_inspect_db_metadata.py
- visa_service.py
- engineers.py
- 0001_add_engineer_account_fields.py
- get_user_authorized_company_ids
- Schedule
- FreshRdsInfrastructureTests
- compilerOptions
- no_real_connection
- log_audit
- get_tier_progression_tasks
- compilerOptions
- settings.py
- TestPaginationAndPerformance
- useSkills.ts
- useVisa.ts
- SharePointServiceError
- get_db_diagnostic
- travel_service.py
- EngineersPage.tsx
- .oxlintrc.json
- test_staging_database_guard.py
- Settings
- tsconfig.json
- vercel.json
- io
- Engineer
- missed_schedule_service.py
- engineer_deletion_request_service.py
- read_root
- read_category_report
- AST
- quote_fixed_identifier
- test_b4b07_3_deletion_workflows.py
- _Rows
- get_or_create_company_theme
- routers/visa.py
- company_theme_service.py
- schemas/schedule.py
- check_startup_side_effects.py
- generate_engineer_report_summary
- global_exception_handler

## God Nodes (most connected - your core abstractions)
1. `User` - 323 edges
2. `Engineer` - 175 edges
3. `Company` - 125 edges
4. `Schedule` - 111 edges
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
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryUpdate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `run_migrations()` --uses--> `Base`  [INFERRED]
  backend/app/migrate_v2.py → backend/app/database.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (91 total, 23 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.11
Nodes (60): clsx, tailwind-merge, AddPerformanceModal(), EmptyState(), EngineerPhotoUploadModal(), ErrorState(), GlobalSearch(), GlobalSearchProps (+52 more)

### Community 1 - "get_audit_logs"
Cohesion: 0.12
Nodes (13): User, check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user() (+5 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.05
Nodes (65): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+57 more)

### Community 3 - "react"
Cohesion: 0.08
Nodes (47): framer-motion, lucide-react, react, react-router-dom, App(), queryClient, EmptyStateProps, EngineerPhotoUploadModalProps (+39 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.09
Nodes (59): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), EngineerIonSkillMatrixTabProps, formatDateShort(), AssessmentDraft, IonAddEditExperienceModal() (+51 more)

### Community 5 - "index.ts"
Cohesion: 0.06
Nodes (49): AddPerformanceModalProps, DeploymentDiarySection(), DeploymentDiarySectionProps, useCreateDeploymentDiary(), useDeleteDeploymentDiary(), useDeploymentDiaries(), useUpdateDeploymentDiary(), useReviewTierProgression() (+41 more)

### Community 6 - "Engineer"
Cohesion: 0.10
Nodes (38): get_safe_database_url(), run_migrations_offline(), run_migrations_online(), migrate_multitenant(), run_migrations(), AuditLog, Company, Engineer (+30 more)

### Community 7 - "engineer_service.py"
Cohesion: 0.17
Nodes (14): EngineerCreate, EngineerResponse, EngineerUpdate, validate_email_val(), validate_phone_val(), create_engineer(), delete_engineer(), _engineer_deletion_blockers() (+6 more)

### Community 8 - "useSchedule.ts"
Cohesion: 0.07
Nodes (56): useCreateLeave(), useDeleteLeave(), useLeaveDetail(), useLeaves(), useUpdateLeave(), usePerformanceDetail(), useDeleteSchedule(), useScheduleDetail() (+48 more)

### Community 9 - "client_service.py"
Cohesion: 0.10
Nodes (39): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+31 more)

### Community 10 - "company_service.py"
Cohesion: 0.15
Nodes (12): create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), CompanyCreate, CompanyResponse, CompanyUpdate, create_company() (+4 more)

### Community 11 - "datetime"
Cohesion: 0.17
Nodes (20): Base, Leave, MissedSchedule, Performance, ReviewTask, Skill, Travel, Visa (+12 more)

### Community 12 - "CompanyContext.tsx"
Cohesion: 0.07
Nodes (46): CompanyThemeSectionProps, applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_THEMES, CompanyTheme, DEFAULT_THEME (+38 more)

### Community 13 - "UploadPage.tsx"
Cohesion: 0.12
Nodes (19): @tanstack/react-query, FileUpload(), useCategoryReport(), useReportsSummary(), useUploadHistory(), useUploadHistoryById(), getStatusBadgeColor(), UploadPage() (+11 more)

### Community 14 - "get_engineer_and_verify"
Cohesion: 0.06
Nodes (31): complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa(), delete_existing_engineer(), get_engineer_photo() (+23 more)

### Community 15 - "dashboard_service.py"
Cohesion: 0.31
Nodes (8): ActionChecklistItem, CountryDistributionItem, DashboardMetricsResponse, DeploymentTrendMonth, KPIStats, RecentActivityItem, StatusDistributionItem, get_dashboard_metrics()

### Community 16 - "ion_skill_service.py"
Cohesion: 0.12
Nodes (25): IonSkillAssessment, IonSkillExperience, IonSkillTool, IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse, IonSkillAssessmentUpdateItem (+17 more)

### Community 17 - "package.json"
Cohesion: 0.06
Nodes (42): allowScripts, esbuild@0.25.12, dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1 (+34 more)

### Community 18 - "enforce_company_isolation"
Cohesion: 0.15
Nodes (13): create_ion_experience(), delete_ion_assessment(), delete_ion_experience(), get_company_ion_skills_summary(), get_engineer_current_skills(), get_engineer_skills_history(), get_single_ion_experience(), list_ion_experiences() (+5 more)

### Community 19 - "test_account_creation_service.py"
Cohesion: 0.08
Nodes (24): batch_provision_and_export_credentials(), generate_temporary_password(), verify_password(), create_user_account(), generate_unique_username(), normalize_name_for_username(), bypass_staging_guard_for_sqlite_unit_tests(), db_session() (+16 more)

### Community 20 - "engineer_me.py"
Cohesion: 0.09
Nodes (18): ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves(), get_my_next_schedule() (+10 more)

### Community 21 - "AuthContext.tsx"
Cohesion: 0.17
Nodes (15): AuthContext, AuthContextType, AuthProvider(), UserContext, UserContextType, ProfilePage(), getCurrentUser(), getCurrentUserProfile() (+7 more)

### Community 22 - "pydantic"
Cohesion: 0.12
Nodes (8): LeaveCreate, LeaveResponse, LeaveUpdate, SkillCreate, SkillResponse, SkillUpdate, TravelResponse, TravelUpdate

### Community 23 - "useAuth"
Cohesion: 0.13
Nodes (40): NotificationToastContainer(), useAuth(), useCreateEngineerMeLeave(), useCreateEngineerMeSkill(), useDeleteEngineerMeSkill(), useEngineerMe(), useEngineerMeCurrentSchedule(), useEngineerMeNextSchedule() (+32 more)

### Community 24 - "users.py"
Cohesion: 0.18
Nodes (9): check_global_admin(), create_new_user(), delete_user_account(), get_all_users(), get_current_user_profile(), update_current_user_profile(), update_user_details(), UserResponse (+1 more)

### Community 25 - "delete_requests.py"
Cohesion: 0.14
Nodes (15): approve_delete_request(), create_delete_request(), list_delete_requests(), reject_delete_request(), DeleteRequestCreate, DeleteRequestResponse, Config, DeleteRequestReview (+7 more)

### Community 26 - "bulk_upload"
Cohesion: 0.10
Nodes (23): BulkUpload, bulk_upload(), clean_val(), download_report(), get_upload_detail(), get_upload_history(), map_engineer_header(), norm_date() (+15 more)

### Community 27 - "DashboardPage.tsx"
Cohesion: 0.11
Nodes (31): CardSkeleton(), LoadingSkeletonProps, StatCard(), StatCardProps, HeaderProps, ScheduleCommentsCard(), ScheduleCommentsCardProps, CompanyThemeSection() (+23 more)

### Community 28 - "engineers.py"
Cohesion: 0.14
Nodes (15): create_schedule_missed_schedule(), create_schedule_performance(), create_schedule_travel(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness() (+7 more)

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.14
Nodes (25): _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints(), _collect_indexes(), _collect_presence(), _collect_tables_and_columns(), _column_present() (+17 more)

### Community 30 - "routers/deployment_diary.py"
Cohesion: 0.17
Nodes (8): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), DeploymentDiaryCreate, DeploymentDiaryResponse, DeploymentDiaryUpdate

### Community 31 - "report_service.py"
Cohesion: 0.15
Nodes (15): OperationalAlert, CategoryReportResponse, DistributionMetric, ReportsSummaryResponse, get_company_operational_alerts(), get_comp_settings(), get_engineer_operational_alerts(), get_schedule_operational_alerts() (+7 more)

### Community 32 - "auth.py"
Cohesion: 0.24
Nodes (12): get_accessible_companies(), get_me(), login(), logout(), refresh(), CompanySummary, TokenResponse, UserCreateRequest (+4 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.08
Nodes (28): _all_script_revisions(), _catalog_inventory(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), _normalize_attnums(), normalize_endpoint_identity() (+20 more)

### Community 34 - "test_staging_database_guard.py"
Cohesion: 0.19
Nodes (14): EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy(), test_match_engineers_service_tenant_isolation_and_overlap() (+6 more)

### Community 35 - "engineer_status_change_request_service.py"
Cohesion: 0.11
Nodes (23): EngineerStatusChangeRequest, approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request(), request_engineer_deletion(), approve_status_change_request(), list_engineer_status_change_requests(), reject_status_change_request() (+15 more)

### Community 36 - "test_inspect_db_metadata.py"
Cohesion: 0.12
Nodes (17): inspect_database(), InspectorConfig, config(), FakeConnection, FakeCursor, set_required_environment(), test_database_identity_mismatch_stops_before_metadata(), test_driver_exception_and_url_are_not_printed() (+9 more)

### Community 37 - "visa_service.py"
Cohesion: 0.17
Nodes (11): UserOwnerSummary, VisaCommentStatusUpdate, VisaCommentUpdate, VisaCreate, VisaResponse, VisaUpdate, create_visa(), delete_visa() (+3 more)

### Community 38 - "engineers.py"
Cohesion: 0.12
Nodes (7): get_db(), get_dashboard(), read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), get_weekly_review(), get_current_user()

### Community 40 - "get_user_authorized_company_ids"
Cohesion: 0.16
Nodes (6): check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id(), update_settings(), get_user_authorized_company_ids()

### Community 41 - "Schedule"
Cohesion: 0.09
Nodes (14): Schedule, create_performance(), delete_performance(), get_engineer_performance(), get_performance_paginated(), get_schedule_performance(), update_performance(), complete_engineer_training_workflow() (+6 more)

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.10
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 45 - "log_audit"
Cohesion: 0.06
Nodes (24): delete_existing_leave(), read_leaves(), update_existing_leave(), delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule(), create_new_performance(), delete_existing_performance() (+16 more)

### Community 46 - "get_tier_progression_tasks"
Cohesion: 0.11
Nodes (11): get_tier_progression_tasks(), review_tier_progression_task(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, MissingFeedbackItem, OverdueActionItem (+3 more)

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "settings.py"
Cohesion: 0.27
Nodes (6): run_migration(), CompanySettings, CompanySettingsResponse, CompanySettingsUpdateRequest, get_or_create_company_settings(), update_company_settings()

### Community 51 - "useSkills.ts"
Cohesion: 0.32
Nodes (12): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useUpdateSkill(), createSkill(), deleteSkill(), getEngineerSkills() (+4 more)

### Community 52 - "useVisa.ts"
Cohesion: 0.20
Nodes (22): useCreateVisa(), useDeleteVisa(), useExpiringVisas(), useProgressiveVisa(), useRenewVisa(), useUpdateVisa(), useUpdateVisaCommentStatus(), useVisa() (+14 more)

### Community 55 - "get_db_diagnostic"
Cohesion: 0.29
Nodes (3): get_db_diagnostic(), get_db_health(), get_health()

### Community 56 - "travel_service.py"
Cohesion: 0.10
Nodes (13): create_leave(), delete_leave(), get_engineer_leaves(), get_leaves_paginated(), update_leave(), create_skill(), get_skills_paginated(), create_travel() (+5 more)

### Community 57 - "EngineersPage.tsx"
Cohesion: 0.09
Nodes (42): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, SearchableMultiSelect(), SearchableMultiSelectProps (+34 more)

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 59 - "test_staging_database_guard.py"
Cohesion: 0.15
Nodes (21): verify_local_staging_database(), fix_date_order(), swap_month_day(), test_both_swapped(), test_end_swapped_start_unswapped(), test_genuinely_invalid_date_order(), test_user_exact_case_start_swapped_end_unswapped(), create_mock_session() (+13 more)

### Community 67 - "io"
Cohesion: 0.14
Nodes (19): create_test_excel_bytes(), create_test_excel_bytes(), get_auth_token(), test_upload_photo_cross_company_rejection(), test_upload_photo_invalid_file_format(), test_upload_photo_oversized_file(), test_upload_photo_sharepoint_failure_rolls_back(), test_upload_photo_success_updates_db_and_audit() (+11 more)

### Community 68 - "Engineer"
Cohesion: 0.16
Nodes (8): DeploymentDiary, create_deployment_diary(), delete_deployment_diary(), enrich_diary_metadata(), get_active_schedules_for_engineer(), get_deployment_diaries(), get_deployment_diary_by_id(), update_deployment_diary()

### Community 70 - "missed_schedule_service.py"
Cohesion: 0.13
Nodes (9): MissedScheduleCreate, MissedScheduleResponse, MissedScheduleUpdate, create_missed_schedule(), delete_missed_schedule(), get_engineer_missed_schedules(), get_missed_schedules_paginated(), get_schedule_missed_schedules() (+1 more)

### Community 71 - "engineer_deletion_request_service.py"
Cohesion: 0.36
Nodes (9): DeleteRequest, EngineerDeletionRequest, EngineerDeletionRequestResponse, approve_deletion_request(), create_deletion_request(), get_deletion_requests(), get_deletion_requests_paginated(), has_engineer_child_records() (+1 more)

### Community 74 - "read_category_report"
Cohesion: 0.39
Nodes (7): check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report(), read_feedback_report(), read_reports_summary()

### Community 75 - "AST"
Cohesion: 0.25
Nodes (5): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read()

### Community 80 - "test_b4b07_3_deletion_workflows.py"
Cohesion: 0.31
Nodes (3): B4B073DeletionWorkflowTests, _function_source(), _read()

### Community 82 - "_Rows"
Cohesion: 0.11
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 83 - "get_or_create_company_theme"
Cohesion: 0.19
Nodes (4): get_company_theme(), update_company_theme(), get_or_create_company_theme(), update_company_theme()

### Community 84 - "routers/visa.py"
Cohesion: 0.28
Nodes (5): delete_existing_visa(), read_visas(), update_existing_visa(), update_visa_comment_status(), get_visa_and_verify()

### Community 85 - "company_theme_service.py"
Cohesion: 0.29
Nodes (5): CompanyThemeSettings, CompanyThemeResponse, Config, CompanyThemeUpdate, build_company_theme_response()

### Community 86 - "schemas/schedule.py"
Cohesion: 0.27
Nodes (7): AssignedEngineerSummary, ScheduleCommentStatusUpdate, ScheduleCommentUpdate, ScheduleCreate, ScheduleMarkAddressedResponse, ScheduleResponse, ScheduleUpdate

### Community 87 - "check_startup_side_effects.py"
Cohesion: 0.28
Nodes (4): main(), _module_level_nodes(), visit(), _terminal_name()

### Community 88 - "generate_engineer_report_summary"
Cohesion: 0.25
Nodes (4): generate_engineer_report_summary(), delete_skill(), get_engineer_skills(), update_skill()

## Knowledge Gaps
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `get_audit_logs` to `Engineer`, `client_service.py`, `company_service.py`, `datetime`, `get_engineer_and_verify`, `ion_skill_service.py`, `enforce_company_isolation`, `test_account_creation_service.py`, `engineer_me.py`, `users.py`, `delete_requests.py`, `bulk_upload`, `engineers.py`, `routers/deployment_diary.py`, `auth.py`, `engineer_status_change_request_service.py`, `visa_service.py`, `engineers.py`, `get_user_authorized_company_ids`, `log_audit`, `get_tier_progression_tasks`, `settings.py`, `TestPaginationAndPerformance`, `test_staging_database_guard.py`, `io`, `test_engineer_search_advanced.py`, `engineer_deletion_request_service.py`, `read_category_report`, `get_or_create_company_theme`, `routers/visa.py`, `company_theme_service.py`?**
  _High betweenness centrality (0.162) - this node is a cross-community bridge._
- **Are the 222 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 222 INFERRED edges - model-reasoned connections that need verification._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.11265432098765432 - nodes in this community are weakly interconnected._
- **Why does `Engineer` connect `Engineer` to `get_audit_logs`, `engineer_service.py`, `client_service.py`, `datetime`, `get_engineer_and_verify`, `dashboard_service.py`, `ion_skill_service.py`, `test_account_creation_service.py`, `engineer_me.py`, `bulk_upload`, `routers/deployment_diary.py`, `report_service.py`, `test_staging_database_guard.py`, `engineer_status_change_request_service.py`, `visa_service.py`, `Schedule`, `get_tier_progression_tasks`, `travel_service.py`, `io`, `Engineer`, `test_engineer_search_advanced.py`, `missed_schedule_service.py`, `engineer_deletion_request_service.py`, `generate_engineer_report_summary`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Are the 79 inferred relationships involving `Engineer` (e.g. with `Schedule` and `create_new_deployment_diary()`) actually correct?**
  _`Engineer` has 79 INFERRED edges - model-reasoned connections that need verification._
- **Should `get_audit_logs` be split into smaller, more focused modules?**
  _Cohesion score 0.12477718360071301 - nodes in this community are weakly interconnected._
- **Why does `TestPaginationAndPerformance` connect `TestPaginationAndPerformance` to `get_audit_logs`, `Engineer`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._