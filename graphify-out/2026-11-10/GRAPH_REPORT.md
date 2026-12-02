# Graph Report - GFO  (2026-11-10)

## Corpus Check
- 314 files · ~340,378 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: .example 2, (none) 2, .css 2)

## Summary
- 2289 nodes · 9607 edges · 80 communities (67 shown, 13 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 802 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `85d8a38a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- log_audit
- types/client.ts
- react
- EngineerIonSkillMatrixTab.tsx
- index.ts
- database.py
- upload.py
- useSchedule.ts
- client_service.py
- Schedule
- enforce_company_isolation
- CompanyContext.tsx
- UploadPage.tsx
- get_engineer_and_verify
- settings.py
- ion_skill_service.py
- package.json
- get_company_operational_alerts
- routers/deployment_diary.py
- engineer_me.py
- test_account_creation_service.py
- deployment_diary_service.py
- useAuth
- users.py
- skills.py
- bulk_upload
- test_staging_database_guard.py
- get_schedule_and_verify
- inspect_db_metadata.py
- companies.py
- report_service.py
- company_theme_service.py
- useOperationalAlerts.ts
- test_staging_database_guard.py
- is_main_admin
- test_inspect_db_metadata.py
- visa_service.py
- io
- leave_service.py
- routers/performance.py
- dashboard_service.py
- devDependencies
- compilerOptions
- WorldMapDistribution.tsx
- WeeklyReviewPage.tsx
- math
- compilerOptions
- routers/reports.py
- TestPaginationAndPerformance
- Company
- useSkills.ts
- ClientPortalPage
- InspectorError
- SharePointServiceError
- get_db_diagnostic
- travel_service.py
- EngineersPage.tsx
- .oxlintrc.json
- Settings
- read_root
- tsconfig.json
- vercel.json
- main
- weekly_review_service.py
- useTravel.ts
- env.py
- ClientCompanyDetailModal.tsx
- ClientPortalPage.tsx
- get_engineer_missed_schedules
- env.py
- get_weekly_review
- ClientGeographySection.tsx
- get_dashboard
- ClientExpertiseSection.tsx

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
- `test_deployment_diary_flow()` --uses--> `Engineer`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/engineer.py
- `test_company_theme_api()` --uses--> `User`  [INFERRED]
  scratch/test_company_theme.py → backend/app/models/user.py
- `test_api_endpoints()` --uses--> `User`  [INFERRED]
  scratch/test_deployment_diary_api.py → backend/app/models/user.py
- `test_deployment_diary_flow()` --uses--> `Company`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/company.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (80 total, 13 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.13
Nodes (59): AddPerformanceModal(), EngineerPhotoUploadModal(), GlobalSearch(), GlobalSearchProps, TableSkeleton(), Column, Table(), TableProps (+51 more)

### Community 1 - "log_audit"
Cohesion: 0.08
Nodes (22): logout(), delete_existing_leave(), read_leaves(), update_existing_leave(), delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule(), delete_existing_travel() (+14 more)

### Community 2 - "types/client.ts"
Cohesion: 0.12
Nodes (16): ClientHeaderProps, ClientWorkforceSection(), ClientWorkforceSectionProps, ClientAuthorizedCompany, ClientOverviewResponse, ClientWorkforceResponse, CompanyEngineerCount, CompetencyLevelCount (+8 more)

### Community 3 - "react"
Cohesion: 0.06
Nodes (70): framer-motion, lucide-react, react, react-router-dom, App(), queryClient, EmptyState(), EmptyStateProps (+62 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.08
Nodes (62): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), EngineerIonSkillMatrixTabProps, formatDateShort(), AssessmentDraft, IonAddEditExperienceModal() (+54 more)

### Community 5 - "index.ts"
Cohesion: 0.06
Nodes (44): AddPerformanceModalProps, DeploymentDiarySection(), DeploymentDiarySectionProps, useDashboard(), useCreateDeploymentDiary(), useDeleteDeploymentDiary(), useDeploymentDiaries(), useUpdateDeploymentDiary() (+36 more)

### Community 6 - "database.py"
Cohesion: 0.13
Nodes (13): downgrade(), upgrade(), Base, get_db(), migrate_multitenant(), run_migrations(), CompanySettings, CompanyThemeSettings (+5 more)

### Community 7 - "upload.py"
Cohesion: 0.28
Nodes (14): Leave, Performance, Skill, Travel, Visa, resolve_entity_company_id(), has_engineer_child_records(), delete_engineer() (+6 more)

### Community 8 - "useSchedule.ts"
Cohesion: 0.07
Nodes (60): useLeaveDetail(), usePerformanceDetail(), useMarkScheduleCommentAddressed(), useScheduleDetail(), useSchedules, useUpdateScheduleCommentStatus(), useExpiringVisas(), useProgressiveVisa() (+52 more)

### Community 9 - "client_service.py"
Cohesion: 0.10
Nodes (39): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+31 more)

### Community 10 - "Schedule"
Cohesion: 0.13
Nodes (11): Schedule, get_missed_schedules_paginated(), complete_engineer_training_workflow(), validate_schedule_readiness_and_mobility(), create_schedule(), delete_schedule(), get_engineer_schedules(), get_schedule_readiness() (+3 more)

### Community 11 - "enforce_company_isolation"
Cohesion: 0.10
Nodes (23): list_delete_requests(), create_ion_experience(), delete_ion_assessment(), delete_ion_experience(), get_company_ion_skills_summary(), get_engineer_current_skills(), get_engineer_skills_history(), get_single_ion_experience() (+15 more)

### Community 12 - "CompanyContext.tsx"
Cohesion: 0.06
Nodes (56): EngineerIndividualReportViewProps, CompanyThemeSection(), CompanyThemeSectionProps, applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_THEMES (+48 more)

### Community 13 - "UploadPage.tsx"
Cohesion: 0.19
Nodes (13): @tanstack/react-query, FileUpload(), useUploadHistory(), useUploadHistoryById(), getStatusBadgeColor(), UploadPage(), getUploadHistory(), getUploadHistoryById() (+5 more)

### Community 14 - "get_engineer_and_verify"
Cohesion: 0.10
Nodes (25): User, complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa(), delete_existing_engineer() (+17 more)

### Community 15 - "settings.py"
Cohesion: 0.13
Nodes (11): check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id(), update_settings(), CompanySettingsResponse, CompanySettingsUpdateRequest, get_user_authorized_company_ids() (+3 more)

### Community 16 - "ion_skill_service.py"
Cohesion: 0.12
Nodes (24): IonSkillAssessment, IonSkillExperience, IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse, IonSkillAssessmentUpdateItem, IonSkillExperienceCreate (+16 more)

### Community 17 - "package.json"
Cohesion: 0.09
Nodes (25): allowScripts, esbuild@0.25.12, dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1 (+17 more)

### Community 18 - "get_company_operational_alerts"
Cohesion: 0.16
Nodes (7): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), OperationalAlert, get_company_operational_alerts(), get_engineer_operational_alerts(), get_schedule_operational_alerts()

### Community 19 - "routers/deployment_diary.py"
Cohesion: 0.16
Nodes (9): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), DeploymentDiaryCreate, DeploymentDiaryResponse, DeploymentDiaryUpdate (+1 more)

### Community 20 - "engineer_me.py"
Cohesion: 0.09
Nodes (19): ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), generate_engineer_report_summary(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves() (+11 more)

### Community 21 - "test_account_creation_service.py"
Cohesion: 0.08
Nodes (24): batch_provision_and_export_credentials(), generate_temporary_password(), verify_password(), create_user_account(), generate_unique_username(), normalize_name_for_username(), bypass_staging_guard_for_sqlite_unit_tests(), db_session() (+16 more)

### Community 22 - "deployment_diary_service.py"
Cohesion: 0.06
Nodes (20): DeploymentDiary, check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user() (+12 more)

### Community 23 - "useAuth"
Cohesion: 0.13
Nodes (39): useCreateEngineerMeLeave(), useCreateEngineerMeSkill(), useDeleteEngineerMeSkill(), useEngineerMe(), useEngineerMeCurrentSchedule(), useEngineerMeNextSchedule(), useEngineerMePerformance(), useEngineerMeReports() (+31 more)

### Community 24 - "users.py"
Cohesion: 0.13
Nodes (19): get_accessible_companies(), get_me(), login(), check_global_admin(), create_new_user(), delete_user_account(), get_all_users(), get_current_user_profile() (+11 more)

### Community 25 - "skills.py"
Cohesion: 0.13
Nodes (11): delete_existing_skill(), read_skills(), update_existing_skill(), SkillCreate, SkillResponse, SkillUpdate, create_skill(), delete_skill() (+3 more)

### Community 26 - "bulk_upload"
Cohesion: 0.10
Nodes (23): BulkUpload, bulk_upload(), clean_val(), download_report(), get_upload_detail(), get_upload_history(), map_engineer_header(), norm_date() (+15 more)

### Community 27 - "test_staging_database_guard.py"
Cohesion: 0.15
Nodes (21): verify_local_staging_database(), fix_date_order(), swap_month_day(), test_both_swapped(), test_end_swapped_start_unswapped(), test_genuinely_invalid_date_order(), test_user_exact_case_start_swapped_end_unswapped(), create_mock_session() (+13 more)

### Community 28 - "get_schedule_and_verify"
Cohesion: 0.08
Nodes (22): create_schedule_missed_schedule(), create_schedule_performance(), create_schedule_travel(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness() (+14 more)

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.20
Nodes (17): _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints(), _collect_indexes(), _collect_presence(), _collect_tables_and_columns(), _column_present() (+9 more)

### Community 30 - "companies.py"
Cohesion: 0.14
Nodes (12): create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), CompanyCreate, CompanyResponse, CompanyUpdate, create_company() (+4 more)

### Community 31 - "report_service.py"
Cohesion: 0.29
Nodes (11): MissedSchedule, CategoryReportResponse, DistributionMetric, ReportsSummaryResponse, apply_comp_filter(), export_report_csv(), get_category_report(), get_deployments_by_country_report() (+3 more)

### Community 32 - "company_theme_service.py"
Cohesion: 0.17
Nodes (5): get_company_theme(), update_company_theme(), build_company_theme_response(), get_or_create_company_theme(), update_company_theme()

### Community 33 - "useOperationalAlerts.ts"
Cohesion: 0.19
Nodes (15): HeaderProps, filterAlertsBySettings(), useCompanyOperationalAlerts(), useEngineerOperationalAlerts(), useScheduleOperationalAlerts(), useUpdateCompanySettings(), getCompanyOperationalAlerts(), getEngineerOperationalAlerts() (+7 more)

### Community 34 - "test_staging_database_guard.py"
Cohesion: 0.19
Nodes (14): EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy(), test_match_engineers_service_tenant_isolation_and_overlap() (+6 more)

### Community 35 - "is_main_admin"
Cohesion: 0.06
Nodes (41): DeleteRequest, EngineerStatusChangeRequest, approve_delete_request(), create_delete_request(), reject_delete_request(), approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request() (+33 more)

### Community 36 - "test_inspect_db_metadata.py"
Cohesion: 0.13
Nodes (14): config(), FakeConnection, FakeCursor, set_required_environment(), test_database_identity_mismatch_stops_before_metadata(), test_driver_exception_and_url_are_not_printed(), test_json_contains_approved_top_level_sections(), test_missing_expected_database_identity() (+6 more)

### Community 37 - "visa_service.py"
Cohesion: 0.17
Nodes (11): UserOwnerSummary, VisaCommentStatusUpdate, VisaCommentUpdate, VisaCreate, VisaResponse, VisaUpdate, create_visa(), delete_visa() (+3 more)

### Community 38 - "io"
Cohesion: 0.15
Nodes (19): create_test_excel_bytes(), create_test_excel_bytes(), get_auth_token(), test_upload_photo_cross_company_rejection(), test_upload_photo_invalid_file_format(), test_upload_photo_oversized_file(), test_upload_photo_sharepoint_failure_rolls_back(), test_upload_photo_success_updates_db_and_audit() (+11 more)

### Community 39 - "leave_service.py"
Cohesion: 0.14
Nodes (9): LeaveCreate, LeaveResponse, LeaveUpdate, TravelResponse, create_leave(), delete_leave(), get_engineer_leaves(), get_leaves_paginated() (+1 more)

### Community 40 - "routers/performance.py"
Cohesion: 0.12
Nodes (13): create_new_performance(), delete_existing_performance(), read_performances(), update_existing_performance(), PerformanceCreate, PerformanceResponse, PerformanceUpdate, create_performance() (+5 more)

### Community 41 - "dashboard_service.py"
Cohesion: 0.31
Nodes (8): ActionChecklistItem, CountryDistributionItem, DashboardMetricsResponse, DeploymentTrendMonth, KPIStats, RecentActivityItem, StatusDistributionItem, get_dashboard_metrics()

### Community 42 - "devDependencies"
Cohesion: 0.11
Nodes (19): devDependencies, autoprefixer@^10.4.20, postcss@^8.5.3, tailwindcss@^3.4.17, @types/node@^22.13.10, @types/react@^18.3.18, @types/react-dom@^18.3.5, typescript@^5.7.3 (+11 more)

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "WorldMapDistribution.tsx"
Cohesion: 0.20
Nodes (14): ClientWorldMapProps, getPathBounds(), WorldMapDistribution(), WorldMapDistributionProps, CountrySvgPath, WORLD_MAP_PATHS, WORLD_MAP_VIEWBOX, getCompanyTheme() (+6 more)

### Community 45 - "WeeklyReviewPage.tsx"
Cohesion: 0.26
Nodes (13): useReviewTierProgression(), useTierProgressionTasks(), useWeeklyReview(), WeeklyReviewPage(), getTierProgressionTasks(), isValidUUID(), mapReviewTask(), reviewTierProgressionTask() (+5 more)

### Community 46 - "math"
Cohesion: 0.15
Nodes (12): EngineerCreate, EngineerResponse, EngineerUpdate, validate_email_val(), validate_phone_val(), create_engineer(), get_engineer_by_id(), get_engineer_filter_options() (+4 more)

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "routers/reports.py"
Cohesion: 0.29
Nodes (9): check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report(), read_feedback_report(), read_reports_summary(), get_current_user() (+1 more)

### Community 50 - "Company"
Cohesion: 0.11
Nodes (31): global_exception_handler(), run_migration(), Company, Engineer, refresh(), test_engineer_deletion_requests_flow(), create_access_token(), get_password_hash() (+23 more)

### Community 51 - "useSkills.ts"
Cohesion: 0.30
Nodes (13): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useSkills(), useUpdateSkill(), createSkill(), deleteSkill() (+5 more)

### Community 52 - "ClientPortalPage"
Cohesion: 0.26
Nodes (15): useClientCompanies(), useClientCompanyDetail(), useClientDeployments(), useClientExpertise(), useClientGeography(), useClientOverview(), useClientWorkforce(), ClientPortalPage() (+7 more)

### Community 53 - "InspectorError"
Cohesion: 0.21
Nodes (9): InspectorError, load_config(), _normalize_ip(), _optional_env(), quote_fixed_identifier(), _required_env(), _required_timeout(), test_aggregate_identifiers_are_fixed_and_allowlisted() (+1 more)

### Community 55 - "get_db_diagnostic"
Cohesion: 0.29
Nodes (3): get_db_diagnostic(), get_db_health(), get_health()

### Community 56 - "travel_service.py"
Cohesion: 0.17
Nodes (8): TravelCreate, TravelUpdate, create_travel(), delete_travel(), get_engineer_travel(), get_schedule_travel(), get_travel_paginated(), update_travel()

### Community 57 - "EngineersPage.tsx"
Cohesion: 0.09
Nodes (40): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, SearchableMultiSelect(), SearchableMultiSelectProps (+32 more)

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 67 - "main"
Cohesion: 0.27
Nodes (3): _json_default(), main(), no_real_connection()

### Community 68 - "weekly_review_service.py"
Cohesion: 0.10
Nodes (20): AuditLog, EngineerDeletionRequest, ReviewTask, get_tier_progression_tasks(), review_tier_progression_task(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse (+12 more)

### Community 70 - "useTravel.ts"
Cohesion: 0.36
Nodes (10): useTravelDetail(), createTravelRecord(), deleteTravelRecord(), getEngineerTravel(), getScheduleTravel(), getTravelRecordById(), getTravelRecords(), mapApiTravelToFrontend() (+2 more)

### Community 71 - "env.py"
Cohesion: 0.18
Nodes (6): main(), _module_level_nodes(), visit(), _terminal_name(), _redact_sql_expression(), test_sql_expression_redaction()

### Community 72 - "ClientCompanyDetailModal.tsx"
Cohesion: 0.25
Nodes (6): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientCompanyDetailResponse, ClientCompanyShowcaseItem

### Community 73 - "ClientPortalPage.tsx"
Cohesion: 0.25
Nodes (8): ClientDeploymentSection(), ClientDeploymentSectionProps, ClientHeader(), ClientKpiSection(), ClientKpiSectionProps, TabKey, ClientDeploymentsResponse, ClientKpiStats

### Community 74 - "get_engineer_missed_schedules"
Cohesion: 0.27
Nodes (4): delete_missed_schedule(), get_engineer_missed_schedules(), get_schedule_missed_schedules(), update_missed_schedule()

### Community 75 - "env.py"
Cohesion: 0.32
Nodes (3): get_safe_database_url(), run_migrations_offline(), run_migrations_online()

### Community 77 - "ClientGeographySection.tsx"
Cohesion: 0.47
Nodes (5): ClientGeographySection(), ClientGeographySectionProps, ClientWorldMap(), getPathBounds(), ClientGeographyResponse

### Community 79 - "ClientExpertiseSection.tsx"
Cohesion: 0.67
Nodes (3): ClientExpertiseSection(), ClientExpertiseSectionProps, ClientExpertiseResponse

## Knowledge Gaps
- **13 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `get_engineer_and_verify` to `log_audit`, `database.py`, `upload.py`, `client_service.py`, `enforce_company_isolation`, `settings.py`, `ion_skill_service.py`, `get_company_operational_alerts`, `routers/deployment_diary.py`, `engineer_me.py`, `test_account_creation_service.py`, `deployment_diary_service.py`, `users.py`, `skills.py`, `bulk_upload`, `test_staging_database_guard.py`, `get_schedule_and_verify`, `companies.py`, `company_theme_service.py`, `is_main_admin`, `visa_service.py`, `io`, `routers/performance.py`, `routers/reports.py`, `TestPaginationAndPerformance`, `Company`, `weekly_review_service.py`, `test_engineer_search_advanced.py`, `get_weekly_review`, `get_dashboard`?**
  _High betweenness centrality (0.185) - this node is a cross-community bridge._
- **Are the 226 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 226 INFERRED edges - model-reasoned connections that need verification._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.1336936936936937 - nodes in this community are weakly interconnected._
- **Why does `Engineer` connect `Company` to `database.py`, `upload.py`, `client_service.py`, `Schedule`, `enforce_company_isolation`, `get_engineer_and_verify`, `ion_skill_service.py`, `get_company_operational_alerts`, `routers/deployment_diary.py`, `engineer_me.py`, `test_account_creation_service.py`, `deployment_diary_service.py`, `skills.py`, `bulk_upload`, `get_schedule_and_verify`, `report_service.py`, `test_staging_database_guard.py`, `is_main_admin`, `visa_service.py`, `io`, `leave_service.py`, `routers/performance.py`, `dashboard_service.py`, `math`, `travel_service.py`, `weekly_review_service.py`, `test_engineer_search_advanced.py`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 97 inferred relationships involving `Engineer` (e.g. with `Schedule` and `create_new_deployment_diary()`) actually correct?**
  _`Engineer` has 97 INFERRED edges - model-reasoned connections that need verification._
- **Should `log_audit` be split into smaller, more focused modules?**
  _Cohesion score 0.08182349503214495 - nodes in this community are weakly interconnected._
- **Why does `Company` connect `Company` to `database.py`, `upload.py`, `client_service.py`, `Schedule`, `enforce_company_isolation`, `settings.py`, `get_company_operational_alerts`, `routers/deployment_diary.py`, `test_account_creation_service.py`, `deployment_diary_service.py`, `users.py`, `bulk_upload`, `companies.py`, `report_service.py`, `company_theme_service.py`, `test_staging_database_guard.py`, `is_main_admin`, `io`, `dashboard_service.py`, `math`, `TestPaginationAndPerformance`, `weekly_review_service.py`, `test_engineer_search_advanced.py`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._