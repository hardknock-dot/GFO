# Graph Report - GFO  (2026-11-13)

## Corpus Check
- 330 files · ~377,680 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 13 file(s) not represented in the graph (top: (none) 3, .example 2, .ini 2)

## Summary
- 2565 nodes · 10056 edges · 104 communities (74 shown, 30 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 692 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `85d8a38a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- settings.py
- ClientPortalPage.tsx
- react
- EngineerIonSkillMatrixTab.tsx
- index.ts
- enforce_company_isolation
- test_f0_4c_silent_noop.py
- useSchedule.ts
- client_service.py
- is_main_admin
- report_service.py
- CompanyContext.tsx
- AuthContext.tsx
- get_engineer_and_verify
- ion_skill_service.py
- Company
- package.json
- deployment_diary_service.py
- test_account_creation_service.py
- engineer_me.py
- schedules.py
- routers/reports.py
- useAuth
- leave_service.py
- delete_requests.py
- bulk_upload
- DashboardPage.tsx
- get_tier_progression_tasks
- inspect_db_metadata.py
- engineer_service.py
- UploadPage.tsx
- users.py
- alembic_fresh_rds/env.py
- test_staging_database_guard.py
- upload.py
- test_inspect_db_metadata.py
- visa_service.py
- engineers.py
- User
- dashboard_service.py
- read_companies
- FreshRdsInfrastructureTests
- compilerOptions
- log_audit
- read_company_operational_alerts
- test_f0_migration.py
- compilerOptions
- missed_schedule_service.py
- TestPaginationAndPerformance
- useSkills.ts
- useVisa.ts
- skill_service.py
- SharePointServiceError
- get_db_diagnostic
- test_fresh_rds_schema_migrations.py
- EngineersPage.tsx
- .oxlintrc.json
- io
- Settings
- tsconfig.json
- vercel.json
- datetime
- unittest
- auth_service.py
- test_staging_database_guard.py
- pathlib
- resolve_effective_company_id
- AST
- quote_fixed_identifier
- test_f0_2_env_compatibility.py
- _Rows
- schemas/engineer.py
- bulk_upload_service.py
- company_service.py
- delete_existing_visa
- no_real_connection
- Schedule
- unittest
- useEngineerDeletionRequests.ts
- read_root
- check_startup_side_effects.py
- get_weekly_review
- get_dashboard
- _version_rows

## God Nodes (most connected - your core abstractions)
1. `User` - 319 edges
2. `Engineer` - 167 edges
3. `Company` - 118 edges
4. `Schedule` - 109 edges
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
- `test_deployment_diary_flow()` --uses--> `Company`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/company.py
- `test_deployment_diary_flow()` --uses--> `Engineer`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/engineer.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (104 total, 30 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.13
Nodes (61): clsx, tailwind-merge, AddPerformanceModal(), EngineerPhotoUploadModal(), GlobalSearch(), GlobalSearchProps, TableSkeleton(), Column (+53 more)

### Community 1 - "settings.py"
Cohesion: 0.19
Nodes (9): run_migration(), CompanySettings, check_settings_admin(), update_settings(), CompanySettingsResponse, CompanySettingsUpdateRequest, get_or_create_company_settings(), update_company_settings() (+1 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.05
Nodes (65): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+57 more)

### Community 3 - "react"
Cohesion: 0.07
Nodes (52): framer-motion, lucide-react, react, react-router-dom, App(), queryClient, EmptyState(), EmptyStateProps (+44 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.09
Nodes (59): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), EngineerIonSkillMatrixTabProps, formatDateShort(), AssessmentDraft, IonAddEditExperienceModal() (+51 more)

### Community 5 - "index.ts"
Cohesion: 0.05
Nodes (63): @tanstack/react-query, EngineerIndividualReportViewProps, useCompanyTheme(), useUpdateCompanyTheme(), useDashboard(), useCreateDeploymentDiary(), useDeleteDeploymentDiary(), useUpdateDeploymentDiary() (+55 more)

### Community 6 - "enforce_company_isolation"
Cohesion: 0.09
Nodes (19): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), create_ion_experience(), delete_ion_assessment(), delete_ion_experience() (+11 more)

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "useSchedule.ts"
Cohesion: 0.08
Nodes (53): useLeaveDetail(), usePerformanceDetail(), useMarkScheduleCommentAddressed(), useScheduleDetail(), useSchedules, useUpdateScheduleCommentStatus(), useTravelDetail(), getEngineerById() (+45 more)

### Community 9 - "client_service.py"
Cohesion: 0.10
Nodes (39): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+31 more)

### Community 10 - "is_main_admin"
Cohesion: 0.09
Nodes (24): approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request(), request_engineer_deletion(), approve_status_change_request(), list_engineer_status_change_requests(), reject_status_change_request(), request_engineer_status_change() (+16 more)

### Community 11 - "report_service.py"
Cohesion: 0.15
Nodes (15): MissedSchedule, OperationalAlert, CategoryReportResponse, DistributionMetric, ReportsSummaryResponse, get_company_operational_alerts(), get_engineer_operational_alerts(), get_schedule_operational_alerts() (+7 more)

### Community 12 - "CompanyContext.tsx"
Cohesion: 0.08
Nodes (41): applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_THEMES, CompanyTheme, DEFAULT_THEME, FIELD_ENGINEER_THEME (+33 more)

### Community 13 - "AuthContext.tsx"
Cohesion: 0.18
Nodes (14): AuthContext, AuthContextType, AuthProvider(), UserContext, UserContextType, ProfilePage(), getCurrentUser(), getCurrentUserProfile() (+6 more)

### Community 14 - "get_engineer_and_verify"
Cohesion: 0.08
Nodes (23): generate_engineer_report_summary(), complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), delete_existing_engineer(), get_engineer_photo(), match_engineers_endpoint() (+15 more)

### Community 15 - "ion_skill_service.py"
Cohesion: 0.12
Nodes (25): IonSkillAssessment, IonSkillExperience, IonSkillTool, IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse, IonSkillAssessmentUpdateItem (+17 more)

### Community 16 - "Company"
Cohesion: 0.13
Nodes (29): global_exception_handler(), AuditLog, Company, test_engineer_deletion_requests_flow(), create_access_token(), get_password_hash(), run_all_upload_tests(), test_axcelis_date_upload() (+21 more)

### Community 17 - "package.json"
Cohesion: 0.06
Nodes (42): allowScripts, esbuild@0.25.12, dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1 (+34 more)

### Community 18 - "deployment_diary_service.py"
Cohesion: 0.18
Nodes (10): DeploymentDiary, DeploymentDiaryCreate, DeploymentDiaryUpdate, create_deployment_diary(), delete_deployment_diary(), enrich_diary_metadata(), get_active_schedules_for_engineer(), get_deployment_diaries() (+2 more)

### Community 19 - "test_account_creation_service.py"
Cohesion: 0.18
Nodes (11): generate_temporary_password(), verify_password(), bypass_staging_guard_for_sqlite_unit_tests(), db_session(), non_admin_user(), sample_admin(), sample_company(), sample_engineer() (+3 more)

### Community 20 - "engineer_me.py"
Cohesion: 0.09
Nodes (18): ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves(), get_my_next_schedule() (+10 more)

### Community 21 - "schedules.py"
Cohesion: 0.11
Nodes (12): create_schedule_missed_schedule(), create_schedule_performance(), create_schedule_travel(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness() (+4 more)

### Community 22 - "routers/reports.py"
Cohesion: 0.39
Nodes (7): check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report(), read_feedback_report(), read_reports_summary()

### Community 23 - "useAuth"
Cohesion: 0.10
Nodes (50): AddPerformanceModalProps, ErrorState(), ErrorStateProps, CardSkeleton(), LoadingSkeletonProps, NotificationToastContainer(), DeploymentDiarySection(), DeploymentDiarySectionProps (+42 more)

### Community 24 - "leave_service.py"
Cohesion: 0.19
Nodes (6): LeaveUpdate, create_leave(), delete_leave(), get_engineer_leaves(), get_leaves_paginated(), update_leave()

### Community 25 - "delete_requests.py"
Cohesion: 0.14
Nodes (15): approve_delete_request(), create_delete_request(), list_delete_requests(), reject_delete_request(), DeleteRequestCreate, DeleteRequestResponse, Config, DeleteRequestReview (+7 more)

### Community 26 - "bulk_upload"
Cohesion: 0.08
Nodes (21): bulk_upload(), clean_val(), download_report(), fix_date_order(), get_upload_detail(), get_upload_history(), map_engineer_header(), norm_date() (+13 more)

### Community 27 - "DashboardPage.tsx"
Cohesion: 0.15
Nodes (21): StatCard(), StatCardProps, HeaderProps, getCompanyTheme(), presetToCompanyTheme(), filterAlertsBySettings(), useCompanyOperationalAlerts(), useEngineerOperationalAlerts() (+13 more)

### Community 28 - "get_tier_progression_tasks"
Cohesion: 0.11
Nodes (11): get_tier_progression_tasks(), review_tier_progression_task(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, MissingFeedbackItem, OverdueActionItem (+3 more)

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.14
Nodes (24): _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints(), _collect_indexes(), _collect_presence(), _collect_tables_and_columns(), _column_present() (+16 more)

### Community 30 - "engineer_service.py"
Cohesion: 0.35
Nodes (9): create_engineer(), delete_engineer(), _engineer_deletion_blockers(), get_engineer_by_id(), get_engineer_filter_options(), get_engineer_report_data(), get_engineers(), get_engineers_paginated() (+1 more)

### Community 31 - "UploadPage.tsx"
Cohesion: 0.20
Nodes (12): FileUpload(), useUploadHistory(), useUploadHistoryById(), getStatusBadgeColor(), UploadPage(), getUploadHistory(), getUploadHistoryById(), mapApiUploadToFrontend() (+4 more)

### Community 32 - "users.py"
Cohesion: 0.09
Nodes (25): check_global_admin(), create_new_user(), delete_user_account(), get_all_users(), get_current_user_profile(), update_current_user_profile(), update_user_details(), CompanySummary (+17 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.08
Nodes (27): _all_script_revisions(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), normalize_endpoint_identity(), _normalize_server_address() (+19 more)

### Community 34 - "test_staging_database_guard.py"
Cohesion: 0.12
Nodes (19): Engineer, EngineerStatusChangeRequest, EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country() (+11 more)

### Community 35 - "upload.py"
Cohesion: 0.20
Nodes (18): Leave, Performance, ReviewTask, Skill, Travel, Visa, evaluate_engineer_tier_progression(), generate_tier_progression_tasks() (+10 more)

### Community 36 - "test_inspect_db_metadata.py"
Cohesion: 0.11
Nodes (18): inspect_database(), InspectorConfig, main(), config(), FakeConnection, FakeCursor, set_required_environment(), test_database_identity_mismatch_stops_before_metadata() (+10 more)

### Community 37 - "visa_service.py"
Cohesion: 0.15
Nodes (12): create_engineer_visa(), UserOwnerSummary, VisaCommentStatusUpdate, VisaCommentUpdate, VisaCreate, VisaResponse, VisaUpdate, create_visa() (+4 more)

### Community 38 - "engineers.py"
Cohesion: 0.11
Nodes (14): LeaveCreate, LeaveResponse, MissedScheduleResponse, PerformanceResponse, PerformanceUpdate, AssignedEngineerSummary, ScheduleCommentUpdate, ScheduleCreate (+6 more)

### Community 39 - "User"
Cohesion: 0.11
Nodes (17): User, check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user() (+9 more)

### Community 40 - "dashboard_service.py"
Cohesion: 0.31
Nodes (8): ActionChecklistItem, CountryDistributionItem, DashboardMetricsResponse, DeploymentTrendMonth, KPIStats, RecentActivityItem, StatusDistributionItem, get_dashboard_metrics()

### Community 41 - "read_companies"
Cohesion: 0.20
Nodes (4): create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint()

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.10
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "log_audit"
Cohesion: 0.07
Nodes (28): get_db(), delete_existing_leave(), read_leaves(), update_existing_leave(), delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule(), create_new_performance() (+20 more)

### Community 45 - "read_company_operational_alerts"
Cohesion: 0.33
Nodes (3): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts()

### Community 46 - "test_f0_migration.py"
Cohesion: 0.35
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "missed_schedule_service.py"
Cohesion: 0.14
Nodes (8): MissedScheduleCreate, MissedScheduleUpdate, create_missed_schedule(), delete_missed_schedule(), get_engineer_missed_schedules(), get_missed_schedules_paginated(), get_schedule_missed_schedules(), update_missed_schedule()

### Community 51 - "useSkills.ts"
Cohesion: 0.20
Nodes (17): DropdownOption, DropdownProps, useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useSkills(), useUpdateSkill() (+9 more)

### Community 52 - "useVisa.ts"
Cohesion: 0.23
Nodes (20): useCreateVisa(), useDeleteVisa(), useExpiringVisas(), useProgressiveVisa(), useRenewVisa(), useUpdateVisa(), useUpdateVisaCommentStatus(), useVisaDetail() (+12 more)

### Community 53 - "skill_service.py"
Cohesion: 0.16
Nodes (8): create_engineer_skill(), SkillCreate, SkillUpdate, create_skill(), delete_skill(), get_engineer_skills(), get_skills_paginated(), update_skill()

### Community 55 - "get_db_diagnostic"
Cohesion: 0.29
Nodes (3): get_db_diagnostic(), get_db_health(), get_health()

### Community 56 - "test_fresh_rds_schema_migrations.py"
Cohesion: 0.33
Nodes (5): _calls(), _columns_and_fks(), _files_by_tree(), FreshRdsSchemaMigrationTests, _literal()

### Community 57 - "EngineersPage.tsx"
Cohesion: 0.12
Nodes (25): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, SearchableMultiSelect(), SearchableMultiSelectProps (+17 more)

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 59 - "io"
Cohesion: 0.12
Nodes (19): create_test_excel_bytes(), create_test_excel_bytes(), get_auth_token(), test_upload_photo_cross_company_rejection(), test_upload_photo_invalid_file_format(), test_upload_photo_oversized_file(), test_upload_photo_sharepoint_failure_rolls_back(), test_upload_photo_success_updates_db_and_audit() (+11 more)

### Community 67 - "datetime"
Cohesion: 0.10
Nodes (15): downgrade(), upgrade(), upgrade(), upgrade(), upgrade(), upgrade(), downgrade(), upgrade() (+7 more)

### Community 68 - "unittest"
Cohesion: 0.27
Nodes (3): B4B073DeletionWorkflowTests, _function_source(), _read()

### Community 70 - "auth_service.py"
Cohesion: 0.30
Nodes (11): enforce_engineer_self_service(), get_leave_and_verify(), get_missed_schedule_and_verify(), get_performance_and_verify(), get_schedule_and_verify(), get_skill_and_verify(), get_travel_and_verify(), get_user_authorized_company_ids() (+3 more)

### Community 71 - "test_staging_database_guard.py"
Cohesion: 0.11
Nodes (23): get_safe_database_url(), run_migrations_offline(), run_migrations_online(), verify_local_staging_database(), batch_provision_and_export_credentials(), test_export_authorization_forbidden_for_non_main_admin(), test_export_failure_rolls_back_atomically(), test_export_workbook_contents() (+15 more)

### Community 73 - "pathlib"
Cohesion: 0.36
Nodes (3): EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 74 - "resolve_effective_company_id"
Cohesion: 0.19
Nodes (4): get_company_theme(), get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id()

### Community 75 - "AST"
Cohesion: 0.24
Nodes (5): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read()

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.21
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 83 - "schemas/engineer.py"
Cohesion: 0.28
Nodes (5): EngineerCreate, EngineerResponse, EngineerUpdate, validate_email_val(), validate_phone_val()

### Community 84 - "bulk_upload_service.py"
Cohesion: 0.44
Nodes (8): BulkUpload, BulkUploadResponse, create_bulk_upload(), get_bulk_upload_by_id(), get_bulk_uploads_history(), get_bulk_uploads_history_paginated(), map_to_response(), update_bulk_upload()

### Community 85 - "company_service.py"
Cohesion: 0.11
Nodes (16): CompanyThemeSettings, update_company_theme(), CompanyCreate, CompanyResponse, CompanyUpdate, CompanyThemeResponse, Config, CompanyThemeUpdate (+8 more)

### Community 86 - "delete_existing_visa"
Cohesion: 0.24
Nodes (4): delete_existing_visa(), read_visas(), update_existing_visa(), update_visa_comment_status()

### Community 88 - "Schedule"
Cohesion: 0.07
Nodes (23): Schedule, ScheduleUpdate, create_performance(), delete_performance(), get_engineer_performance(), get_performance_paginated(), get_schedule_performance(), update_performance() (+15 more)

### Community 91 - "useEngineerDeletionRequests.ts"
Cohesion: 0.35
Nodes (10): useApproveEngineerDeletionRequest(), useEngineerDeletionRequests(), useRejectEngineerDeletionRequest(), useRequestEngineerDeletion(), approveEngineerDeletionRequest(), getEngineerDeletionRequests(), mapApiDeletionRequestToFrontend(), rejectEngineerDeletionRequest() (+2 more)

### Community 95 - "check_startup_side_effects.py"
Cohesion: 0.38
Nodes (4): main(), _module_level_nodes(), visit(), _terminal_name()

### Community 102 - "_version_rows"
Cohesion: 0.17
Nodes (6): _catalog_inventory(), _normalize_attnums(), validate_type_inventory(), validate_version_table_structure(), _version_rows(), VersionRows

## Knowledge Gaps
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `User` to `settings.py`, `enforce_company_isolation`, `client_service.py`, `is_main_admin`, `get_engineer_and_verify`, `ion_skill_service.py`, `Company`, `test_account_creation_service.py`, `engineer_me.py`, `schedules.py`, `routers/reports.py`, `delete_requests.py`, `bulk_upload`, `get_tier_progression_tasks`, `users.py`, `test_staging_database_guard.py`, `upload.py`, `visa_service.py`, `engineers.py`, `read_companies`, `log_audit`, `read_company_operational_alerts`, `TestPaginationAndPerformance`, `skill_service.py`, `io`, `datetime`, `test_engineer_search_advanced.py`, `auth_service.py`, `test_staging_database_guard.py`, `resolve_effective_company_id`, `bulk_upload_service.py`, `company_service.py`, `delete_existing_visa`, `get_weekly_review`, `get_dashboard`?**
  _High betweenness centrality (0.178) - this node is a cross-community bridge._
- **Are the 218 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 218 INFERRED edges - model-reasoned connections that need verification._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.1264524948735475 - nodes in this community are weakly interconnected._
- **Why does `Engineer` connect `test_staging_database_guard.py` to `enforce_company_isolation`, `client_service.py`, `is_main_admin`, `report_service.py`, `get_engineer_and_verify`, `ion_skill_service.py`, `Company`, `deployment_diary_service.py`, `test_account_creation_service.py`, `engineer_me.py`, `leave_service.py`, `bulk_upload`, `get_tier_progression_tasks`, `engineer_service.py`, `users.py`, `upload.py`, `visa_service.py`, `dashboard_service.py`, `missed_schedule_service.py`, `skill_service.py`, `io`, `datetime`, `test_engineer_search_advanced.py`, `auth_service.py`, `test_staging_database_guard.py`, `Schedule`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Are the 71 inferred relationships involving `Engineer` (e.g. with `create_new_deployment_diary()` and `request_engineer_deletion()`) actually correct?**
  _`Engineer` has 71 INFERRED edges - model-reasoned connections that need verification._
- **Should `ClientPortalPage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.05070028011204482 - nodes in this community are weakly interconnected._
- **Why does `FreshRdsInfrastructureTests` connect `FreshRdsInfrastructureTests` to `_Rows`, `.test_f0_f1_f2_graph_uses_root_label_only`, `.test_fresh_head_validator_requires_exactly_one_connected_head`, `.test_multiple_roots_heads_and_disconnected_revisions_fail`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._