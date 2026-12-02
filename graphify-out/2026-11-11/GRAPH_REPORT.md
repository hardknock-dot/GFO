# Graph Report - GFO  (2026-11-11)

## Corpus Check
- 316 files · ~360,854 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 13 file(s) not represented in the graph (top: (none) 3, .example 2, .ini 2)

## Summary
- 2416 nodes · 9872 edges · 80 communities (62 shown, 18 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 802 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `85d8a38a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- admin.py
- ClientPortalPage.tsx
- react
- EngineerIonSkillMatrixTab.tsx
- index.ts
- typing
- Performance
- useSchedule.ts
- client_service.py
- Travel
- test_staging_database_guard.py
- CompanyContext.tsx
- UploadPage.tsx
- get_engineer_and_verify
- dashboard_service.py
- ion_skill_service.py
- package.json
- enforce_company_isolation
- test_staging_database_guard.py
- engineer_me.py
- routers/reports.py
- AuthContext.tsx
- useAuth
- users.py
- pydantic
- bulk_upload
- DashboardPage.tsx
- engineers.py
- inspect_db_metadata.py
- company_theme_service.py
- report_service.py
- engineer_service.py
- alembic_fresh_rds/env.py
- test_staging_database_guard.py
- engineer_status_change_request_service.py
- test_inspect_db_metadata.py
- visa_service.py
- get_dashboard
- auth_service.py
- validate_schedule_readiness_and_mobility
- FreshRdsInfrastructureTests
- compilerOptions
- _version_rows
- log_audit
- compilerOptions
- approve_deletion_request
- TestPaginationAndPerformance
- database.py
- SkillsPage.tsx
- useVisa.ts
- deployment_diary_service.py
- SharePointServiceError
- get_db_diagnostic
- leave_service.py
- EngineersPage.tsx
- .oxlintrc.json
- test_fresh_rds_alembic_infrastructure.py
- Settings
- quote_fixed_identifier
- tsconfig.json
- vercel.json
- Engineer
- get_weekly_review_summary
- create_missed_schedule
- check_startup_side_effects.py
- no_real_connection
- read_root
- test_engineer_photo.py
- schemas/schedule.py
- get_engineer_skills
- _Rows
- read_company_operational_alerts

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
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryUpdate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_deployment_diary_flow()` --uses--> `Company`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/company.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (80 total, 18 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.11
Nodes (60): clsx, tailwind-merge, AddPerformanceModal(), EmptyState(), EngineerPhotoUploadModal(), ErrorState(), GlobalSearch(), GlobalSearchProps (+52 more)

### Community 1 - "admin.py"
Cohesion: 0.10
Nodes (11): check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user(), get_admin_overview() (+3 more)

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

### Community 6 - "typing"
Cohesion: 0.13
Nodes (14): downgrade(), upgrade(), Base, run_migrations(), AuditLog, EngineerDeletionRequest, ReviewTask, Travel (+6 more)

### Community 7 - "Performance"
Cohesion: 0.18
Nodes (9): Performance, PerformanceCreate, PerformanceUpdate, create_performance(), delete_performance(), get_engineer_performance(), get_performance_paginated(), get_schedule_performance() (+1 more)

### Community 8 - "useSchedule.ts"
Cohesion: 0.07
Nodes (56): useCreateLeave(), useDeleteLeave(), useLeaveDetail(), useLeaves(), useUpdateLeave(), usePerformanceDetail(), useDeleteSchedule(), useScheduleDetail() (+48 more)

### Community 9 - "client_service.py"
Cohesion: 0.10
Nodes (39): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+31 more)

### Community 10 - "Travel"
Cohesion: 0.24
Nodes (6): create_travel(), delete_travel(), get_engineer_travel(), get_schedule_travel(), get_travel_paginated(), update_travel()

### Community 11 - "test_staging_database_guard.py"
Cohesion: 0.15
Nodes (21): verify_local_staging_database(), fix_date_order(), swap_month_day(), test_both_swapped(), test_end_swapped_start_unswapped(), test_genuinely_invalid_date_order(), test_user_exact_case_start_swapped_end_unswapped(), create_mock_session() (+13 more)

### Community 12 - "CompanyContext.tsx"
Cohesion: 0.07
Nodes (46): CompanyThemeSectionProps, applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_THEMES, CompanyTheme, DEFAULT_THEME (+38 more)

### Community 13 - "UploadPage.tsx"
Cohesion: 0.12
Nodes (19): @tanstack/react-query, FileUpload(), useCategoryReport(), useReportsSummary(), useUploadHistory(), useUploadHistoryById(), getStatusBadgeColor(), UploadPage() (+11 more)

### Community 14 - "get_engineer_and_verify"
Cohesion: 0.07
Nodes (36): User, complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa(), delete_existing_engineer() (+28 more)

### Community 15 - "dashboard_service.py"
Cohesion: 0.09
Nodes (17): get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id(), update_settings(), CompanySettingsResponse, CompanySettingsUpdateRequest, ActionChecklistItem, CountryDistributionItem (+9 more)

### Community 16 - "ion_skill_service.py"
Cohesion: 0.10
Nodes (32): DeleteRequest, IonSkillAssessment, IonSkillExperience, IonSkillTool, IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse (+24 more)

### Community 17 - "package.json"
Cohesion: 0.06
Nodes (42): allowScripts, esbuild@0.25.12, dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1 (+34 more)

### Community 18 - "enforce_company_isolation"
Cohesion: 0.10
Nodes (22): delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), create_ion_experience(), delete_ion_assessment(), delete_ion_experience(), get_company_ion_skills_summary(), get_engineer_current_skills() (+14 more)

### Community 19 - "test_staging_database_guard.py"
Cohesion: 0.08
Nodes (27): migrate_multitenant(), UserCompany, create_user_admin(), batch_provision_and_export_credentials(), generate_temporary_password(), verify_password(), create_user_account(), generate_unique_username() (+19 more)

### Community 20 - "engineer_me.py"
Cohesion: 0.09
Nodes (19): ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), generate_engineer_report_summary(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves() (+11 more)

### Community 21 - "routers/reports.py"
Cohesion: 0.39
Nodes (7): check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report(), read_feedback_report(), read_reports_summary()

### Community 22 - "AuthContext.tsx"
Cohesion: 0.17
Nodes (15): AuthContext, AuthContextType, AuthProvider(), UserContext, UserContextType, ProfilePage(), getCurrentUser(), getCurrentUserProfile() (+7 more)

### Community 23 - "useAuth"
Cohesion: 0.13
Nodes (40): NotificationToastContainer(), useAuth(), useCreateEngineerMeLeave(), useCreateEngineerMeSkill(), useDeleteEngineerMeSkill(), useEngineerMe(), useEngineerMeCurrentSchedule(), useEngineerMeNextSchedule() (+32 more)

### Community 24 - "users.py"
Cohesion: 0.12
Nodes (22): get_accessible_companies(), get_me(), login(), logout(), refresh(), check_global_admin(), create_new_user(), delete_user_account() (+14 more)

### Community 25 - "pydantic"
Cohesion: 0.23
Nodes (4): OperationalAlert, get_company_operational_alerts(), get_engineer_operational_alerts(), get_schedule_operational_alerts()

### Community 26 - "bulk_upload"
Cohesion: 0.10
Nodes (23): BulkUpload, bulk_upload(), clean_val(), download_report(), get_upload_detail(), get_upload_history(), map_engineer_header(), norm_date() (+15 more)

### Community 27 - "DashboardPage.tsx"
Cohesion: 0.11
Nodes (31): CardSkeleton(), LoadingSkeletonProps, StatCard(), StatCardProps, HeaderProps, ScheduleCommentsCard(), ScheduleCommentsCardProps, CompanyThemeSection() (+23 more)

### Community 28 - "engineers.py"
Cohesion: 0.11
Nodes (16): create_schedule_missed_schedule(), create_schedule_performance(), create_schedule_travel(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness() (+8 more)

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.13
Nodes (25): _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints(), _collect_indexes(), _collect_presence(), _collect_tables_and_columns(), _column_present() (+17 more)

### Community 30 - "company_theme_service.py"
Cohesion: 0.08
Nodes (21): CompanyThemeSettings, create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), get_company_theme(), update_company_theme(), CompanyCreate (+13 more)

### Community 31 - "report_service.py"
Cohesion: 0.24
Nodes (10): CategoryReportResponse, DistributionMetric, ReportsSummaryResponse, apply_comp_filter(), export_report_csv(), get_category_report(), get_deployments_by_country_report(), get_escalations_report() (+2 more)

### Community 32 - "engineer_service.py"
Cohesion: 0.42
Nodes (6): delete_engineer(), get_engineer_by_id(), get_engineer_filter_options(), get_engineer_report_data(), get_engineers(), get_engineers_paginated()

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.10
Nodes (23): _all_script_revisions(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), normalize_endpoint_identity(), _require_runner_target(), _required_value() (+15 more)

### Community 34 - "test_staging_database_guard.py"
Cohesion: 0.20
Nodes (15): Skill, EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy() (+7 more)

### Community 35 - "engineer_status_change_request_service.py"
Cohesion: 0.10
Nodes (24): EngineerStatusChangeRequest, approve_delete_request(), create_delete_request(), list_delete_requests(), reject_delete_request(), approve_status_change_request(), list_engineer_status_change_requests(), reject_status_change_request() (+16 more)

### Community 36 - "test_inspect_db_metadata.py"
Cohesion: 0.11
Nodes (17): inspect_database(), config(), FakeConnection, FakeCursor, set_required_environment(), test_database_identity_mismatch_stops_before_metadata(), test_driver_exception_and_url_are_not_printed(), test_json_contains_approved_top_level_sections() (+9 more)

### Community 37 - "visa_service.py"
Cohesion: 0.18
Nodes (10): UserOwnerSummary, VisaCommentStatusUpdate, VisaCommentUpdate, VisaCreate, VisaUpdate, create_visa(), delete_visa(), get_engineer_visa() (+2 more)

### Community 40 - "auth_service.py"
Cohesion: 0.20
Nodes (9): get_db(), global_exception_handler(), check_settings_admin(), PaginatedResponse, enforce_delete_permission(), get_current_user(), is_ops_executive(), is_viewer() (+1 more)

### Community 41 - "validate_schedule_readiness_and_mobility"
Cohesion: 0.14
Nodes (9): complete_engineer_training_workflow(), validate_schedule_readiness_and_mobility(), create_schedule(), delete_schedule(), get_engineer_schedules(), get_schedule_readiness(), get_schedules_paginated(), update_schedule() (+1 more)

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.10
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "_version_rows"
Cohesion: 0.22
Nodes (5): _catalog_inventory(), _normalize_attnums(), validate_type_inventory(), validate_version_table_structure(), _version_rows()

### Community 45 - "log_audit"
Cohesion: 0.05
Nodes (28): create_new_deployment_diary(), delete_existing_leave(), read_leaves(), update_existing_leave(), delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule(), create_new_performance() (+20 more)

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "approve_deletion_request"
Cohesion: 0.15
Nodes (12): approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request(), request_engineer_deletion(), EngineerDeletionRequestCreate, EngineerDeletionRequestResponse, EngineerDeletionRequestReview, approve_deletion_request() (+4 more)

### Community 50 - "database.py"
Cohesion: 0.20
Nodes (4): Leave, Visa, has_engineer_child_records(), run_all_supabase_tests()

### Community 51 - "SkillsPage.tsx"
Cohesion: 0.32
Nodes (12): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useUpdateSkill(), createSkill(), deleteSkill(), getEngineerSkills() (+4 more)

### Community 52 - "useVisa.ts"
Cohesion: 0.20
Nodes (22): useCreateVisa(), useDeleteVisa(), useExpiringVisas(), useProgressiveVisa(), useRenewVisa(), useUpdateVisa(), useUpdateVisaCommentStatus(), useVisa() (+14 more)

### Community 53 - "deployment_diary_service.py"
Cohesion: 0.15
Nodes (12): DeploymentDiary, update_existing_deployment_diary(), DeploymentDiaryCreate, DeploymentDiaryResponse, DeploymentDiaryUpdate, create_deployment_diary(), delete_deployment_diary(), enrich_diary_metadata() (+4 more)

### Community 55 - "get_db_diagnostic"
Cohesion: 0.29
Nodes (3): get_db_diagnostic(), get_db_health(), get_health()

### Community 56 - "leave_service.py"
Cohesion: 0.17
Nodes (8): LeaveCreate, LeaveResponse, LeaveUpdate, create_leave(), delete_leave(), get_engineer_leaves(), get_leaves_paginated(), update_leave()

### Community 57 - "EngineersPage.tsx"
Cohesion: 0.09
Nodes (42): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, SearchableMultiSelect(), SearchableMultiSelectProps (+34 more)

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 67 - "Engineer"
Cohesion: 0.11
Nodes (37): run_migration(), Company, CompanySettings, Engineer, Schedule, test_engineer_deletion_requests_flow(), create_access_token(), get_password_hash() (+29 more)

### Community 68 - "get_weekly_review_summary"
Cohesion: 0.08
Nodes (12): get_tier_progression_tasks(), review_tier_progression_task(), get_weekly_review(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, MissingFeedbackItem (+4 more)

### Community 70 - "create_missed_schedule"
Cohesion: 0.15
Nodes (9): MissedSchedule, MissedScheduleCreate, MissedScheduleUpdate, create_missed_schedule(), delete_missed_schedule(), get_engineer_missed_schedules(), get_missed_schedules_paginated(), get_schedule_missed_schedules() (+1 more)

### Community 71 - "check_startup_side_effects.py"
Cohesion: 0.15
Nodes (7): get_safe_database_url(), run_migrations_offline(), run_migrations_online(), main(), _module_level_nodes(), visit(), _terminal_name()

### Community 74 - "test_engineer_photo.py"
Cohesion: 0.14
Nodes (19): create_test_excel_bytes(), create_test_excel_bytes(), get_auth_token(), test_upload_photo_cross_company_rejection(), test_upload_photo_invalid_file_format(), test_upload_photo_oversized_file(), test_upload_photo_sharepoint_failure_rolls_back(), test_upload_photo_success_updates_db_and_audit() (+11 more)

### Community 79 - "schemas/schedule.py"
Cohesion: 0.27
Nodes (7): AssignedEngineerSummary, ScheduleCommentStatusUpdate, ScheduleCommentUpdate, ScheduleCreate, ScheduleMarkAddressedResponse, ScheduleResponse, ScheduleUpdate

### Community 81 - "get_engineer_skills"
Cohesion: 0.25
Nodes (5): create_skill(), delete_skill(), get_engineer_skills(), get_skills_paginated(), update_skill()

### Community 83 - "read_company_operational_alerts"
Cohesion: 0.33
Nodes (3): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts()

## Knowledge Gaps
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `get_engineer_and_verify` to `admin.py`, `typing`, `client_service.py`, `test_staging_database_guard.py`, `dashboard_service.py`, `ion_skill_service.py`, `enforce_company_isolation`, `test_staging_database_guard.py`, `engineer_me.py`, `routers/reports.py`, `users.py`, `bulk_upload`, `engineers.py`, `company_theme_service.py`, `engineer_status_change_request_service.py`, `visa_service.py`, `get_dashboard`, `auth_service.py`, `log_audit`, `approve_deletion_request`, `TestPaginationAndPerformance`, `database.py`, `deployment_diary_service.py`, `Engineer`, `get_weekly_review_summary`, `test_engineer_search_advanced.py`, `test_engineer_photo.py`, `read_company_operational_alerts`?**
  _High betweenness centrality (0.139) - this node is a cross-community bridge._
- **Are the 226 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 226 INFERRED edges - model-reasoned connections that need verification._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.11265432098765432 - nodes in this community are weakly interconnected._
- **Why does `Engineer` connect `Engineer` to `admin.py`, `typing`, `Performance`, `client_service.py`, `Travel`, `get_engineer_and_verify`, `dashboard_service.py`, `ion_skill_service.py`, `enforce_company_isolation`, `test_staging_database_guard.py`, `engineer_me.py`, `pydantic`, `bulk_upload`, `engineers.py`, `report_service.py`, `engineer_service.py`, `test_staging_database_guard.py`, `engineer_status_change_request_service.py`, `visa_service.py`, `auth_service.py`, `validate_schedule_readiness_and_mobility`, `log_audit`, `approve_deletion_request`, `database.py`, `deployment_diary_service.py`, `leave_service.py`, `get_weekly_review_summary`, `test_engineer_search_advanced.py`, `create_missed_schedule`, `test_engineer_photo.py`, `get_engineer_skills`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 97 inferred relationships involving `Engineer` (e.g. with `Schedule` and `create_new_deployment_diary()`) actually correct?**
  _`Engineer` has 97 INFERRED edges - model-reasoned connections that need verification._
- **Should `admin.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10114942528735632 - nodes in this community are weakly interconnected._
- **Why does `FreshRdsInfrastructureTests` connect `FreshRdsInfrastructureTests` to `.test_f0_f1_f2_graph_uses_root_label_only`, `.test_fresh_head_validator_requires_exactly_one_connected_head`, `.test_multiple_roots_heads_and_disconnected_revisions_fail`, `_Rows`, `test_fresh_rds_alembic_infrastructure.py`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._