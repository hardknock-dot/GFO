# Graph Report - GFO  (2026-11-13)

## Corpus Check
- 330 files · ~378,151 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 16 file(s) not represented in the graph (top: (none) 5, .example 3, .ini 2)

## Summary
- 2566 nodes · 10056 edges · 112 communities (76 shown, 36 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 692 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `85d8a38a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- log_audit
- ClientPortalPage
- react
- EngineerIonSkillMatrixTab.tsx
- index.ts
- WorldMapDistribution.tsx
- test_f0_4c_silent_noop.py
- useSchedule.ts
- client_service.py
- is_main_admin
- report_service.py
- useCompany
- AuthContext.tsx
- get_engineer_and_verify
- ion_skill_service.py
- Company
- package.json
- deployment_diary_service.py
- test_account_creation_service.py
- engineer_me.py
- schedules.py
- enforce_company_isolation
- useAuth
- leave_service.py
- approve_delete_request
- bulk_upload
- DashboardPage.tsx
- get_tier_progression_tasks
- inspect_db_metadata.py
- engineer_service.py
- types/client.ts
- users.py
- alembic_fresh_rds/env.py
- test_staging_database_guard.py
- tier_progression_service.py
- test_inspect_db_metadata.py
- visa_service.py
- engineer_me.py
- useSchedule.ts
- dashboard_service.py
- ClientCompanyDetailModal.tsx
- FreshRdsInfrastructureTests
- compilerOptions
- object_to_dict
- read_company_operational_alerts
- test_f0_migration.py
- compilerOptions
- missed_schedule_service.py
- TestPaginationAndPerformance
- useSkills.ts
- ClientPortalPage.tsx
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
- typing
- test_staging_database_guard.py
- pathlib
- resolve_effective_company_id
- AST
- quote_fixed_identifier
- test_f0_2_env_compatibility.py
- _Rows
- schemas/engineer.py
- ClientGeographySection.tsx
- company_service.py
- delete_existing_visa
- no_real_connection
- Schedule
- unittest
- useEngineerDeletionRequests.ts
- read_root
- check_startup_side_effects.py
- f0_core_fresh_schema.py
- 0001_add_engineer_account_fields.py
- _version_rows
- ClientDeploymentSection.tsx
- ClientExpertiseSection.tsx
- f1_tenant_settings.py
- f2_operational.py
- f3_audit_requests.py
- f4_ion_upload.py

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
- `test_deployment_diary_flow()` --uses--> `Company`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/company.py
- `test_deployment_diary_flow()` --uses--> `Engineer`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/engineer.py
- `test_company_theme_api()` --uses--> `User`  [INFERRED]
  scratch/test_company_theme.py → backend/app/models/user.py
- `test_api_endpoints()` --uses--> `User`  [INFERRED]
  scratch/test_deployment_diary_api.py → backend/app/models/user.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (112 total, 36 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.13
Nodes (60): AddPerformanceModal(), EngineerPhotoUploadModal(), GlobalSearch(), GlobalSearchProps, TableSkeleton(), Column, Table(), TableProps (+52 more)

### Community 1 - "log_audit"
Cohesion: 0.14
Nodes (16): EngineerStatusChangeRequest, approve_status_change_request(), list_engineer_status_change_requests(), reject_status_change_request(), request_engineer_status_change(), EngineerStatusChangeRequestCreate, EngineerStatusChangeRequestResponse, EngineerStatusChangeRequestReview (+8 more)

### Community 2 - "ClientPortalPage"
Cohesion: 0.26
Nodes (15): useClientCompanies(), useClientCompanyDetail(), useClientDeployments(), useClientExpertise(), useClientGeography(), useClientOverview(), useClientWorkforce(), ClientPortalPage() (+7 more)

### Community 3 - "react"
Cohesion: 0.07
Nodes (57): clsx, framer-motion, lucide-react, react, react-router-dom, tailwind-merge, App(), queryClient (+49 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.09
Nodes (59): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), EngineerIonSkillMatrixTabProps, formatDateShort(), AssessmentDraft, IonAddEditExperienceModal() (+51 more)

### Community 5 - "index.ts"
Cohesion: 0.07
Nodes (47): AddPerformanceModalProps, DeploymentDiarySection(), DeploymentDiarySectionProps, useCreateDeploymentDiary(), useDeleteDeploymentDiary(), useDeploymentDiaries(), useUpdateDeploymentDiary(), useReviewTierProgression() (+39 more)

### Community 6 - "WorldMapDistribution.tsx"
Cohesion: 0.20
Nodes (14): ClientWorldMapProps, getPathBounds(), WorldMapDistribution(), WorldMapDistributionProps, CountrySvgPath, WORLD_MAP_PATHS, WORLD_MAP_VIEWBOX, getCompanyTheme() (+6 more)

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "useSchedule.ts"
Cohesion: 0.07
Nodes (56): useLeaveDetail(), usePerformanceDetail(), useTravelDetail(), useExpiringVisas(), useProgressiveVisa(), useRenewVisa(), useUpdateVisaCommentStatus(), useVisaDetail() (+48 more)

### Community 9 - "client_service.py"
Cohesion: 0.10
Nodes (39): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+31 more)

### Community 10 - "is_main_admin"
Cohesion: 0.10
Nodes (19): approve_delete_request(), list_delete_requests(), reject_delete_request(), approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request(), request_engineer_deletion(), require_manager_or_admin() (+11 more)

### Community 11 - "report_service.py"
Cohesion: 0.16
Nodes (16): MissedSchedule, Performance, OperationalAlert, CategoryReportResponse, DistributionMetric, ReportsSummaryResponse, get_company_operational_alerts(), get_engineer_operational_alerts() (+8 more)

### Community 12 - "useCompany"
Cohesion: 0.05
Nodes (55): @tanstack/react-query, FileUpload(), EngineerIndividualReportViewProps, CompanyThemeSection(), CompanyThemeSectionProps, applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME (+47 more)

### Community 13 - "AuthContext.tsx"
Cohesion: 0.10
Nodes (33): AuthContext, AuthContextType, AuthProvider(), PRESET_COMPANIES, UserContext, UserContextType, MainAdminPage(), OverviewStats (+25 more)

### Community 14 - "get_engineer_and_verify"
Cohesion: 0.10
Nodes (29): User, complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa(), delete_existing_engineer() (+21 more)

### Community 15 - "ion_skill_service.py"
Cohesion: 0.08
Nodes (34): IonSkillAssessment, IonSkillExperience, IonSkillTool, delete_ion_assessment(), delete_ion_experience(), get_company_ion_skills_summary(), get_engineer_current_skills(), get_engineer_skills_history() (+26 more)

### Community 16 - "Company"
Cohesion: 0.12
Nodes (34): run_migration(), Company, Engineer, test_engineer_deletion_requests_flow(), create_access_token(), get_password_hash(), run_all_upload_tests(), test_axcelis_date_upload() (+26 more)

### Community 17 - "package.json"
Cohesion: 0.06
Nodes (42): allowScripts, esbuild@0.25.12, dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1 (+34 more)

### Community 18 - "deployment_diary_service.py"
Cohesion: 0.18
Nodes (10): DeploymentDiary, DeploymentDiaryCreate, DeploymentDiaryUpdate, create_deployment_diary(), delete_deployment_diary(), enrich_diary_metadata(), get_active_schedules_for_engineer(), get_deployment_diaries() (+2 more)

### Community 19 - "test_account_creation_service.py"
Cohesion: 0.08
Nodes (28): migrate_multitenant(), AuditLog, UserCompany, create_user_admin(), batch_provision_and_export_credentials(), generate_temporary_password(), verify_password(), create_user_account() (+20 more)

### Community 20 - "engineer_me.py"
Cohesion: 0.08
Nodes (18): ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves(), get_my_next_schedule() (+10 more)

### Community 21 - "schedules.py"
Cohesion: 0.09
Nodes (22): create_schedule_missed_schedule(), create_schedule_performance(), create_schedule_travel(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness() (+14 more)

### Community 22 - "enforce_company_isolation"
Cohesion: 0.14
Nodes (13): get_dashboard(), create_ion_experience(), check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report(), read_feedback_report() (+5 more)

### Community 23 - "useAuth"
Cohesion: 0.13
Nodes (40): NotificationToastContainer(), useAuth(), useCreateEngineerMeLeave(), useCreateEngineerMeSkill(), useDeleteEngineerMeSkill(), useEngineerMe(), useEngineerMeCurrentSchedule(), useEngineerMeNextSchedule() (+32 more)

### Community 24 - "leave_service.py"
Cohesion: 0.27
Nodes (5): create_leave(), delete_leave(), get_engineer_leaves(), get_leaves_paginated(), update_leave()

### Community 25 - "approve_delete_request"
Cohesion: 0.35
Nodes (7): create_delete_request(), approve_delete_request(), create_delete_request(), get_delete_requests(), get_delete_requests_paginated(), reject_delete_request(), resolve_entity_company_id()

### Community 26 - "bulk_upload"
Cohesion: 0.08
Nodes (26): BulkUpload, bulk_upload(), clean_val(), fix_date_order(), map_engineer_header(), norm_date(), norm_str(), norm_uuid() (+18 more)

### Community 27 - "DashboardPage.tsx"
Cohesion: 0.11
Nodes (29): ErrorState(), CardSkeleton(), LoadingSkeletonProps, StatCard(), StatCardProps, HeaderProps, ScheduleCommentsCard(), ScheduleCommentsCardProps (+21 more)

### Community 28 - "get_tier_progression_tasks"
Cohesion: 0.08
Nodes (12): get_tier_progression_tasks(), review_tier_progression_task(), get_weekly_review(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, MissingFeedbackItem (+4 more)

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.13
Nodes (25): _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints(), _collect_indexes(), _collect_presence(), _collect_tables_and_columns(), _column_present() (+17 more)

### Community 30 - "engineer_service.py"
Cohesion: 0.33
Nodes (9): create_engineer(), delete_engineer(), _engineer_deletion_blockers(), get_engineer_by_id(), get_engineer_filter_options(), get_engineer_report_data(), get_engineers(), get_engineers_paginated() (+1 more)

### Community 31 - "types/client.ts"
Cohesion: 0.14
Nodes (14): ClientKpiSection(), ClientKpiSectionProps, ClientKpiStats, ClientOverviewResponse, CompanyEngineerCount, CompetencyLevelCount, DeploymentTypeMetric, DeploymentYearMetric (+6 more)

### Community 32 - "users.py"
Cohesion: 0.13
Nodes (19): login(), check_global_admin(), create_new_user(), delete_user_account(), get_all_users(), get_current_user_profile(), update_current_user_profile(), update_user_details() (+11 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.08
Nodes (27): _all_script_revisions(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), normalize_endpoint_identity(), _normalize_server_address() (+19 more)

### Community 34 - "test_staging_database_guard.py"
Cohesion: 0.19
Nodes (14): EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy(), test_match_engineers_service_tenant_isolation_and_overlap() (+6 more)

### Community 35 - "tier_progression_service.py"
Cohesion: 0.32
Nodes (7): ReviewTask, evaluate_engineer_tier_progression(), generate_tier_progression_tasks(), get_next_tier(), get_tier_progression_tasks(), normalize_tier_string(), process_tier_review_task()

### Community 36 - "test_inspect_db_metadata.py"
Cohesion: 0.12
Nodes (17): inspect_database(), InspectorConfig, config(), FakeConnection, FakeCursor, set_required_environment(), test_database_identity_mismatch_stops_before_metadata(), test_driver_exception_and_url_are_not_printed() (+9 more)

### Community 37 - "visa_service.py"
Cohesion: 0.20
Nodes (7): UserOwnerSummary, VisaCreate, create_visa(), delete_visa(), get_engineer_visa(), get_visa_paginated(), update_visa()

### Community 38 - "engineer_me.py"
Cohesion: 0.08
Nodes (17): create_new_performance(), read_performances(), LeaveCreate, LeaveResponse, LeaveUpdate, PerformanceCreate, PerformanceResponse, PerformanceUpdate (+9 more)

### Community 39 - "useSchedule.ts"
Cohesion: 0.27
Nodes (14): useMarkScheduleCommentAddressed(), useScheduleDetail(), useSchedules, useUpdateScheduleCommentStatus(), createSchedule(), deleteSchedule(), getEngineerSchedules(), getScheduleById() (+6 more)

### Community 40 - "dashboard_service.py"
Cohesion: 0.19
Nodes (11): ActionChecklistItem, CountryDistributionItem, DashboardMetricsResponse, DeploymentTrendMonth, KPIStats, RecentActivityItem, StatusDistributionItem, get_or_create_company_settings() (+3 more)

### Community 41 - "ClientCompanyDetailModal.tsx"
Cohesion: 0.25
Nodes (6): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientCompanyDetailResponse, ClientCompanyShowcaseItem

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.10
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "object_to_dict"
Cohesion: 0.05
Nodes (25): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), delete_existing_leave(), read_leaves(), update_existing_leave() (+17 more)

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
Cohesion: 0.32
Nodes (12): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useUpdateSkill(), createSkill(), deleteSkill(), getEngineerSkills() (+4 more)

### Community 52 - "ClientPortalPage.tsx"
Cohesion: 0.25
Nodes (7): ClientHeader(), ClientHeaderProps, ClientWorkforceSection(), ClientWorkforceSectionProps, TabKey, ClientAuthorizedCompany, ClientWorkforceResponse

### Community 53 - "skill_service.py"
Cohesion: 0.27
Nodes (5): create_skill(), delete_skill(), get_engineer_skills(), get_skills_paginated(), update_skill()

### Community 55 - "get_db_diagnostic"
Cohesion: 0.29
Nodes (3): get_db_diagnostic(), get_db_health(), get_health()

### Community 56 - "test_fresh_rds_schema_migrations.py"
Cohesion: 0.33
Nodes (5): _calls(), _columns_and_fks(), _files_by_tree(), FreshRdsSchemaMigrationTests, _literal()

### Community 57 - "EngineersPage.tsx"
Cohesion: 0.12
Nodes (24): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, useDeleteEngineer(), cacheEngineers() (+16 more)

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 59 - "io"
Cohesion: 0.17
Nodes (19): create_test_excel_bytes(), create_test_excel_bytes(), get_auth_token(), test_upload_photo_cross_company_rejection(), test_upload_photo_invalid_file_format(), test_upload_photo_oversized_file(), test_upload_photo_sharepoint_failure_rolls_back(), test_upload_photo_success_updates_db_and_audit() (+11 more)

### Community 67 - "datetime"
Cohesion: 0.17
Nodes (9): Base, run_migrations(), CompanySettings, DeleteRequest, EngineerDeletionRequest, Leave, Skill, Visa (+1 more)

### Community 68 - "unittest"
Cohesion: 0.27
Nodes (3): B4B073DeletionWorkflowTests, _function_source(), _read()

### Community 70 - "typing"
Cohesion: 0.09
Nodes (23): get_db(), global_exception_handler(), get_accessible_companies(), get_me(), logout(), refresh(), delete_existing_performance(), update_existing_performance() (+15 more)

### Community 71 - "test_staging_database_guard.py"
Cohesion: 0.08
Nodes (27): get_safe_database_url(), run_migrations_offline(), run_migrations_online(), verify_local_staging_database(), check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview() (+19 more)

### Community 73 - "pathlib"
Cohesion: 0.36
Nodes (3): EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 74 - "resolve_effective_company_id"
Cohesion: 0.17
Nodes (5): check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id(), update_settings()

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
Cohesion: 0.27
Nodes (4): EngineerCreate, EngineerUpdate, validate_email_val(), validate_phone_val()

### Community 84 - "ClientGeographySection.tsx"
Cohesion: 0.47
Nodes (5): ClientGeographySection(), ClientGeographySectionProps, ClientWorldMap(), getPathBounds(), ClientGeographyResponse

### Community 85 - "company_service.py"
Cohesion: 0.07
Nodes (21): CompanyThemeSettings, create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), get_company_theme(), update_company_theme(), CompanyCreate (+13 more)

### Community 86 - "delete_existing_visa"
Cohesion: 0.22
Nodes (9): delete_existing_visa(), read_visas(), update_existing_visa(), update_visa_comment_status(), VisaCommentStatusUpdate, VisaCommentUpdate, VisaResponse, VisaUpdate (+1 more)

### Community 88 - "Schedule"
Cohesion: 0.10
Nodes (19): Schedule, Travel, generate_engineer_report_summary(), ScheduleCreate, complete_engineer_training_workflow(), validate_schedule_readiness_and_mobility(), create_schedule(), delete_schedule() (+11 more)

### Community 91 - "useEngineerDeletionRequests.ts"
Cohesion: 0.35
Nodes (10): useApproveEngineerDeletionRequest(), useEngineerDeletionRequests(), useRejectEngineerDeletionRequest(), useRequestEngineerDeletion(), approveEngineerDeletionRequest(), getEngineerDeletionRequests(), mapApiDeletionRequestToFrontend(), rejectEngineerDeletionRequest() (+2 more)

### Community 95 - "check_startup_side_effects.py"
Cohesion: 0.38
Nodes (4): main(), _module_level_nodes(), visit(), _terminal_name()

### Community 102 - "_version_rows"
Cohesion: 0.17
Nodes (6): _catalog_inventory(), _normalize_attnums(), validate_type_inventory(), validate_version_table_structure(), _version_rows(), VersionRows

### Community 104 - "ClientDeploymentSection.tsx"
Cohesion: 0.67
Nodes (3): ClientDeploymentSection(), ClientDeploymentSectionProps, ClientDeploymentsResponse

### Community 105 - "ClientExpertiseSection.tsx"
Cohesion: 0.67
Nodes (3): ClientExpertiseSection(), ClientExpertiseSectionProps, ClientExpertiseResponse

## Knowledge Gaps
- **36 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `get_engineer_and_verify` to `log_audit`, `client_service.py`, `is_main_admin`, `ion_skill_service.py`, `Company`, `test_account_creation_service.py`, `engineer_me.py`, `schedules.py`, `enforce_company_isolation`, `approve_delete_request`, `bulk_upload`, `get_tier_progression_tasks`, `users.py`, `visa_service.py`, `engineer_me.py`, `dashboard_service.py`, `object_to_dict`, `read_company_operational_alerts`, `TestPaginationAndPerformance`, `io`, `datetime`, `test_engineer_search_advanced.py`, `typing`, `test_staging_database_guard.py`, `resolve_effective_company_id`, `company_service.py`, `delete_existing_visa`?**
  _High betweenness centrality (0.153) - this node is a cross-community bridge._
- **Are the 218 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 218 INFERRED edges - model-reasoned connections that need verification._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.12952836637047163 - nodes in this community are weakly interconnected._
- **Why does `Engineer` connect `Company` to `log_audit`, `client_service.py`, `is_main_admin`, `report_service.py`, `ion_skill_service.py`, `deployment_diary_service.py`, `test_account_creation_service.py`, `engineer_me.py`, `leave_service.py`, `bulk_upload`, `get_tier_progression_tasks`, `engineer_service.py`, `test_staging_database_guard.py`, `tier_progression_service.py`, `visa_service.py`, `engineer_me.py`, `dashboard_service.py`, `object_to_dict`, `missed_schedule_service.py`, `skill_service.py`, `io`, `datetime`, `test_engineer_search_advanced.py`, `typing`, `Schedule`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 71 inferred relationships involving `Engineer` (e.g. with `create_new_deployment_diary()` and `request_engineer_deletion()`) actually correct?**
  _`Engineer` has 71 INFERRED edges - model-reasoned connections that need verification._
- **Should `log_audit` be split into smaller, more focused modules?**
  _Cohesion score 0.13781512605042018 - nodes in this community are weakly interconnected._
- **Why does `TestPaginationAndPerformance` connect `TestPaginationAndPerformance` to `Company`, `get_engineer_and_verify`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._