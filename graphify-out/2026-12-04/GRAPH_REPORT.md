# Graph Report - GFO  (2026-12-04)

## Corpus Check
- 330 files · ~378,619 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 16 file(s) not represented in the graph (top: (none) 5, .example 3, .ini 2)

## Summary
- 2565 nodes · 10173 edges · 84 communities (64 shown, 20 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 805 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8c53819f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- datetime
- ClientPortalPage.tsx
- react
- EngineerIonSkillMatrixTab.tsx
- DeploymentDiarySection.tsx
- AuthContext.tsx
- test_f0_4c_silent_noop.py
- useSchedule.ts
- client_service.py
- is_main_admin
- report_service.py
- index.ts
- CompanyContext.tsx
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
- approve_delete_request
- bulk_upload
- DashboardPage.tsx
- get_tier_progression_tasks
- inspect_db_metadata.py
- engineer_service.py
- travel_service.py
- users.py
- alembic_fresh_rds/env.py
- test_staging_database_guard.py
- weekly_review_service.py
- alembic/env.py
- visa_service.py
- performance_service.py
- useSchedule.ts
- FreshRdsInfrastructureTests
- compilerOptions
- log_audit
- get_company_operational_alerts
- test_f0_migration.py
- compilerOptions
- missed_schedule_service.py
- TestPaginationAndPerformance
- useSkills.ts
- SharePointServiceError
- get_db_diagnostic
- test_fresh_rds_schema_migrations.py
- EngineersPage.tsx
- .oxlintrc.json
- io
- Settings
- tsconfig.json
- vercel.json
- sqlalchemy
- unittest
- typing
- test_staging_database_guard.py
- pathlib
- AST
- test_f0_2_env_compatibility.py
- _Rows
- company_service.py
- enforce_company_isolation
- Schedule
- unittest
- read_root
- check_startup_side_effects.py
- f0_core_fresh_schema.py
- 0001_add_engineer_account_fields.py

## God Nodes (most connected - your core abstractions)
1. `User` - 327 edges
2. `Engineer` - 193 edges
3. `Company` - 139 edges
4. `Schedule` - 120 edges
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
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryUpdate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (84 total, 20 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.12
Nodes (65): clsx, tailwind-merge, AddPerformanceModal(), EngineerPhotoUploadModal(), GlobalSearch(), GlobalSearchProps, TableSkeleton(), Column (+57 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.05
Nodes (64): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+56 more)

### Community 3 - "react"
Cohesion: 0.08
Nodes (48): framer-motion, lucide-react, react, react-router-dom, App(), queryClient, EmptyState(), EmptyStateProps (+40 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.09
Nodes (59): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), EngineerIonSkillMatrixTabProps, formatDateShort(), AssessmentDraft, IonAddEditExperienceModal() (+51 more)

### Community 5 - "DeploymentDiarySection.tsx"
Cohesion: 0.26
Nodes (13): DeploymentDiarySection(), useCreateDeploymentDiary(), useDeleteDeploymentDiary(), useDeploymentDiaries(), useUpdateDeploymentDiary(), createDeploymentDiary(), deleteDeploymentDiary(), DeploymentDiaryPaginatedResponse (+5 more)

### Community 6 - "AuthContext.tsx"
Cohesion: 0.21
Nodes (11): AuthContext, AuthContextType, AuthProvider(), UserContext, UserContextType, getCurrentUser(), login(), logout() (+3 more)

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "useSchedule.ts"
Cohesion: 0.09
Nodes (43): usePerformanceDetail(), useTravelDetail(), useExpiringVisas(), useProgressiveVisa(), useRenewVisa(), useUpdateVisaCommentStatus(), useVisaDetail(), PaginatedResponse (+35 more)

### Community 9 - "client_service.py"
Cohesion: 0.10
Nodes (39): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+31 more)

### Community 10 - "is_main_admin"
Cohesion: 0.07
Nodes (37): EngineerStatusChangeRequest, User, create_company_endpoint(), approve_delete_request(), create_delete_request(), list_delete_requests(), reject_delete_request(), approve_deletion_request() (+29 more)

### Community 11 - "report_service.py"
Cohesion: 0.30
Nodes (10): CategoryReportResponse, DistributionMetric, ReportsSummaryResponse, apply_comp_filter(), export_report_csv(), get_category_report(), get_deployments_by_country_report(), get_escalations_report() (+2 more)

### Community 12 - "index.ts"
Cohesion: 0.05
Nodes (64): @tanstack/react-query, FileUpload(), EngineerIndividualReportViewProps, useLeaveDetail(), useCategoryReport(), useReportsSummary(), useReviewTierProgression(), useTierProgressionTasks() (+56 more)

### Community 13 - "CompanyContext.tsx"
Cohesion: 0.07
Nodes (52): CompanyThemeSectionProps, applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_IDENTIFIER_THEME_MAP, COMPANY_THEMES, CompanyTheme (+44 more)

### Community 14 - "get_engineer_and_verify"
Cohesion: 0.06
Nodes (33): generate_engineer_report_summary(), complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa(), delete_existing_engineer() (+25 more)

### Community 15 - "ion_skill_service.py"
Cohesion: 0.12
Nodes (24): IonSkillAssessment, IonSkillExperience, IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse, IonSkillAssessmentUpdateItem, IonSkillExperienceCreate (+16 more)

### Community 16 - "Company"
Cohesion: 0.12
Nodes (30): run_migration(), AuditLog, Company, CompanySettings, CompanyThemeSettings, refresh(), test_engineer_deletion_requests_flow(), create_access_token() (+22 more)

### Community 17 - "package.json"
Cohesion: 0.06
Nodes (42): allowScripts, esbuild@0.25.12, dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1 (+34 more)

### Community 18 - "deployment_diary_service.py"
Cohesion: 0.18
Nodes (10): DeploymentDiary, DeploymentDiaryCreate, DeploymentDiaryUpdate, create_deployment_diary(), delete_deployment_diary(), enrich_diary_metadata(), get_active_schedules_for_engineer(), get_deployment_diaries() (+2 more)

### Community 19 - "test_account_creation_service.py"
Cohesion: 0.07
Nodes (33): migrate_multitenant(), UserCompany, create_user_admin(), get_admin_overview(), get_all_users(), update_user_admin(), batch_provision_and_export_credentials(), generate_temporary_password() (+25 more)

### Community 20 - "engineer_me.py"
Cohesion: 0.06
Nodes (24): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), ContactUpdatePayload, create_my_pto_request(), create_my_skill() (+16 more)

### Community 21 - "schedules.py"
Cohesion: 0.07
Nodes (26): create_schedule_missed_schedule(), create_schedule_performance(), create_schedule_travel(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness() (+18 more)

### Community 22 - "routers/reports.py"
Cohesion: 0.39
Nodes (7): check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report(), read_feedback_report(), read_reports_summary()

### Community 23 - "useAuth"
Cohesion: 0.13
Nodes (41): NotificationToastContainer(), useAuth(), useCreateEngineerMeLeave(), useCreateEngineerMeSkill(), useDeleteEngineerMeSkill(), useEngineerMe(), useEngineerMeCurrentSchedule(), useEngineerMeNextSchedule() (+33 more)

### Community 24 - "leave_service.py"
Cohesion: 0.12
Nodes (10): delete_existing_leave(), read_leaves(), update_existing_leave(), LeaveCreate, LeaveUpdate, create_leave(), delete_leave(), get_engineer_leaves() (+2 more)

### Community 25 - "approve_delete_request"
Cohesion: 0.53
Nodes (7): DeleteRequest, approve_delete_request(), create_delete_request(), get_delete_requests(), get_delete_requests_paginated(), reject_delete_request(), resolve_entity_company_id()

### Community 26 - "bulk_upload"
Cohesion: 0.08
Nodes (28): bulk_upload(), clean_val(), download_report(), fix_date_order(), get_upload_detail(), get_upload_history(), map_engineer_header(), norm_date() (+20 more)

### Community 27 - "DashboardPage.tsx"
Cohesion: 0.10
Nodes (37): CardSkeleton(), LoadingSkeletonProps, StatCard(), StatCardProps, WorldMapDistribution(), AppLayout(), Header(), HeaderProps (+29 more)

### Community 28 - "get_tier_progression_tasks"
Cohesion: 0.16
Nodes (6): get_tier_progression_tasks(), review_tier_progression_task(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.06
Nodes (45): _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints(), _collect_indexes(), _collect_presence(), _collect_tables_and_columns(), _column_present() (+37 more)

### Community 30 - "engineer_service.py"
Cohesion: 0.18
Nodes (13): EngineerCreate, EngineerUpdate, validate_email_val(), validate_phone_val(), create_engineer(), delete_engineer(), _engineer_deletion_blockers(), get_engineer_by_id() (+5 more)

### Community 31 - "travel_service.py"
Cohesion: 0.23
Nodes (6): create_travel(), delete_travel(), get_engineer_travel(), get_schedule_travel(), get_travel_paginated(), update_travel()

### Community 32 - "users.py"
Cohesion: 0.05
Nodes (39): get_accessible_companies(), get_me(), login(), logout(), check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id() (+31 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.07
Nodes (33): _all_script_revisions(), _catalog_inventory(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), _normalize_attnums() (+25 more)

### Community 34 - "test_staging_database_guard.py"
Cohesion: 0.15
Nodes (15): Engineer, EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy() (+7 more)

### Community 35 - "weekly_review_service.py"
Cohesion: 0.17
Nodes (12): ReviewTask, MissingFeedbackItem, OverdueActionItem, WeeklyReviewKPIs, WeeklyReviewResponse, evaluate_engineer_tier_progression(), generate_tier_progression_tasks(), get_next_tier() (+4 more)

### Community 36 - "alembic/env.py"
Cohesion: 0.47
Nodes (3): get_safe_database_url(), run_migrations_offline(), run_migrations_online()

### Community 37 - "visa_service.py"
Cohesion: 0.19
Nodes (8): UserOwnerSummary, VisaCreate, VisaUpdate, create_visa(), delete_visa(), get_engineer_visa(), get_visa_paginated(), update_visa()

### Community 38 - "performance_service.py"
Cohesion: 0.17
Nodes (8): PerformanceCreate, PerformanceUpdate, create_performance(), delete_performance(), get_engineer_performance(), get_performance_paginated(), get_schedule_performance(), update_performance()

### Community 39 - "useSchedule.ts"
Cohesion: 0.21
Nodes (17): AddPerformanceModalProps, DeploymentDiarySectionProps, useMarkScheduleCommentAddressed(), useScheduleDetail(), useSchedules, useUpdateScheduleCommentStatus(), createSchedule(), deleteSchedule() (+9 more)

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.09
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "log_audit"
Cohesion: 0.06
Nodes (31): delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule(), create_new_performance(), delete_existing_performance(), read_performances(), update_existing_performance(), delete_existing_skill() (+23 more)

### Community 45 - "get_company_operational_alerts"
Cohesion: 0.16
Nodes (7): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), OperationalAlert, get_company_operational_alerts(), get_engineer_operational_alerts(), get_schedule_operational_alerts()

### Community 46 - "test_f0_migration.py"
Cohesion: 0.32
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "missed_schedule_service.py"
Cohesion: 0.27
Nodes (7): MissedSchedule, create_missed_schedule(), delete_missed_schedule(), get_engineer_missed_schedules(), get_missed_schedules_paginated(), get_schedule_missed_schedules(), update_missed_schedule()

### Community 51 - "useSkills.ts"
Cohesion: 0.32
Nodes (12): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useUpdateSkill(), createSkill(), deleteSkill(), getEngineerSkills() (+4 more)

### Community 55 - "get_db_diagnostic"
Cohesion: 0.29
Nodes (3): get_db_diagnostic(), get_db_health(), get_health()

### Community 56 - "test_fresh_rds_schema_migrations.py"
Cohesion: 0.30
Nodes (5): _calls(), _columns_and_fks(), _files_by_tree(), FreshRdsSchemaMigrationTests, _literal()

### Community 57 - "EngineersPage.tsx"
Cohesion: 0.09
Nodes (42): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, SearchableMultiSelect(), SearchableMultiSelectProps (+34 more)

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 59 - "io"
Cohesion: 0.12
Nodes (20): create_test_excel_bytes(), create_test_excel_bytes(), get_auth_token(), test_upload_photo_cross_company_rejection(), test_upload_photo_invalid_file_format(), test_upload_photo_oversized_file(), test_upload_photo_sharepoint_failure_rolls_back(), test_upload_photo_success_updates_db_and_audit() (+12 more)

### Community 67 - "sqlalchemy"
Cohesion: 0.15
Nodes (20): upgrade(), upgrade(), upgrade(), upgrade(), Base, run_migrations(), EngineerDeletionRequest, IonSkillTool (+12 more)

### Community 68 - "unittest"
Cohesion: 0.31
Nodes (3): B4B073DeletionWorkflowTests, _function_source(), _read()

### Community 70 - "typing"
Cohesion: 0.09
Nodes (13): get_db(), get_company_theme(), update_company_theme(), get_dashboard(), get_weekly_review(), CompanyThemeResponse, Config, CompanyThemeUpdate (+5 more)

### Community 71 - "test_staging_database_guard.py"
Cohesion: 0.11
Nodes (22): verify_local_staging_database(), check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user() (+14 more)

### Community 73 - "pathlib"
Cohesion: 0.36
Nodes (3): EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 75 - "AST"
Cohesion: 0.25
Nodes (5): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read()

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.21
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 85 - "company_service.py"
Cohesion: 0.11
Nodes (14): delete_company_endpoint(), read_companies(), update_company_endpoint(), CompanyCreate, CompanyResponse, CompanyUpdate, create_company(), delete_company() (+6 more)

### Community 86 - "enforce_company_isolation"
Cohesion: 0.13
Nodes (19): create_ion_experience(), delete_ion_assessment(), delete_ion_experience(), get_company_ion_skills_summary(), get_engineer_current_skills(), get_engineer_skills_history(), get_single_ion_experience(), list_ion_experiences() (+11 more)

### Community 88 - "Schedule"
Cohesion: 0.13
Nodes (11): Schedule, ScheduleCreate, complete_engineer_training_workflow(), validate_schedule_readiness_and_mobility(), create_schedule(), delete_schedule(), get_engineer_schedules(), get_schedule_readiness() (+3 more)

### Community 95 - "check_startup_side_effects.py"
Cohesion: 0.31
Nodes (4): main(), _module_level_nodes(), visit(), _terminal_name()

## Knowledge Gaps
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `is_main_admin` to `datetime`, `client_service.py`, `get_engineer_and_verify`, `ion_skill_service.py`, `Company`, `test_account_creation_service.py`, `engineer_me.py`, `schedules.py`, `routers/reports.py`, `leave_service.py`, `approve_delete_request`, `bulk_upload`, `get_tier_progression_tasks`, `users.py`, `visa_service.py`, `log_audit`, `get_company_operational_alerts`, `TestPaginationAndPerformance`, `io`, `sqlalchemy`, `test_engineer_search_advanced.py`, `typing`, `test_staging_database_guard.py`, `company_service.py`, `enforce_company_isolation`?**
  _High betweenness centrality (0.171) - this node is a cross-community bridge._
- **Are the 226 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 226 INFERRED edges - model-reasoned connections that need verification._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.11560527825588067 - nodes in this community are weakly interconnected._
- **Why does `Engineer` connect `test_staging_database_guard.py` to `datetime`, `client_service.py`, `is_main_admin`, `report_service.py`, `get_engineer_and_verify`, `ion_skill_service.py`, `Company`, `deployment_diary_service.py`, `test_account_creation_service.py`, `engineer_me.py`, `schedules.py`, `leave_service.py`, `approve_delete_request`, `bulk_upload`, `engineer_service.py`, `travel_service.py`, `users.py`, `weekly_review_service.py`, `visa_service.py`, `performance_service.py`, `get_company_operational_alerts`, `missed_schedule_service.py`, `io`, `sqlalchemy`, `test_engineer_search_advanced.py`, `typing`, `enforce_company_isolation`, `Schedule`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Are the 97 inferred relationships involving `Engineer` (e.g. with `Schedule` and `create_new_deployment_diary()`) actually correct?**
  _`Engineer` has 97 INFERRED edges - model-reasoned connections that need verification._
- **Should `ClientPortalPage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.051061388410786 - nodes in this community are weakly interconnected._
- **Why does `Company` connect `Company` to `datetime`, `client_service.py`, `is_main_admin`, `report_service.py`, `test_account_creation_service.py`, `approve_delete_request`, `bulk_upload`, `engineer_service.py`, `users.py`, `test_staging_database_guard.py`, `weekly_review_service.py`, `log_audit`, `get_company_operational_alerts`, `TestPaginationAndPerformance`, `io`, `sqlalchemy`, `test_engineer_search_advanced.py`, `typing`, `company_service.py`, `Schedule`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._