# Graph Report - GFO  (2026-12-11)

## Corpus Check
- 355 files · ~399,643 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 16 file(s) not represented in the graph (top: (none) 5, .example 3, .ini 2)

## Summary
- 2854 nodes · 11029 edges · 112 communities (74 shown, 38 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 424 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8c53819f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- inspect_db_metadata.py
- ClientPortalPage.tsx
- useAuth
- EngineerIonSkillMatrixTab.tsx
- main.py
- company_theme_service.py
- test_f0_4c_silent_noop.py
- schedule.ts
- client_service.py
- delete_request_service.py
- upload.py
- index.ts
- CompanyContext.tsx
- Session
- ion_skill_service.py
- Engineer
- package.json
- test_phase5fb_transfer_backend.py
- Base
- engineer_me.py
- schedules.py
- dashboard_service.py
- site_access_service.py
- typing
- test_staging_database_guard.py
- sites.py
- Header.tsx
- travel_service.py
- test_inspect_db_metadata.py
- schedule_service.py
- engineer_site_transfer_service.py
- users.py
- alembic_fresh_rds/env.py
- f0_core_fresh_schema.py
- get_weekly_review_summary
- datetime
- routers/client.py
- get_admin_overview
- useSkills.ts
- services/engineer_matching.py
- auth_service.py
- FreshRdsInfrastructureTests
- compilerOptions
- log_audit
- test_f0_migration.py
- compilerOptions
- delete_requests.py
- TestPaginationAndPerformance
- performance_service.py
- App.tsx
- deployment_diary_service.py
- SharePointServiceError
- test_fresh_rds_schema_migrations.py
- .oxlintrc.json
- Settings
- alembic/env.py
- tsconfig.json
- vercel.json
- InspectorError
- unittest
- useVisa.ts
- EngineersPage.tsx
- check_startup_side_effects.py
- schemas/engineer.py
- dashboard_service.py
- AST
- test_f0_2_env_compatibility.py
- _Rows
- engineer_site_transfer_requests.py
- tier_progression_service.py
- test_phase5e_site_access.py
- SiteContext.tsx
- unittest
- test_phase5c_site_authorization.py
- useLeaves.ts
- list_engineer_deletion_requests
- UUID
- delete_existing_missed_schedule
- ast
- database.py
- test_phase5g1_remaining_site_isolation.py
- no_real_connection
- 0001_add_engineer_account_fields.py
- test_sql_expression_redaction

## God Nodes (most connected - your core abstractions)
1. `User` - 218 edges
2. `Engineer` - 144 edges
3. `Company` - 125 edges
4. `enforce_company_isolation()` - 96 edges
5. `useCompany()` - 92 edges
6. `react` - 92 edges
7. `useAuth()` - 86 edges
8. `Button()` - 77 edges
9. `Schedule` - 76 edges
10. `log_audit()` - 74 edges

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

## Communities (112 total, 38 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.09
Nodes (80): clsx, tailwind-merge, AddPerformanceModal(), AddPerformanceModalProps, EngineerPhotoUploadModal(), GlobalSearch(), GlobalSearchProps, TableSkeleton() (+72 more)

### Community 1 - "inspect_db_metadata.py"
Cohesion: 0.20
Nodes (17): _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints(), _collect_indexes(), _collect_presence(), _collect_tables_and_columns(), _column_present() (+9 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.05
Nodes (64): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+56 more)

### Community 3 - "useAuth"
Cohesion: 0.14
Nodes (37): useCreateEngineerMeLeave(), useCreateEngineerMeSkill(), useDeleteEngineerMeSkill(), useEngineerMe(), useEngineerMeCurrentSchedule(), useEngineerMeNextSchedule(), useEngineerMePerformance(), useEngineerMeReports() (+29 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.08
Nodes (61): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), formatDateShort(), AssessmentDraft, IonAddEditExperienceModal(), IonAddEditExperienceModalProps (+53 more)

### Community 5 - "main.py"
Cohesion: 0.07
Nodes (24): get_db(), global_exception_handler(), create_engineer_visa(), delete_existing_visa(), read_visas(), update_existing_visa(), update_visa_comment_status(), CompanySettingsResponse (+16 more)

### Community 6 - "company_theme_service.py"
Cohesion: 0.07
Nodes (23): create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), get_company_theme(), update_company_theme(), get_db_health(), get_health() (+15 more)

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "schedule.ts"
Cohesion: 0.10
Nodes (39): usePerformanceDetail(), useScheduleDetail(), useUpdateScheduleCommentStatus(), useTravelDetail(), PaginatedResponse, resolveEngineerName(), resolveEngineerOrbitId(), createMissedScheduleRecord() (+31 more)

### Community 9 - "client_service.py"
Cohesion: 0.11
Nodes (34): ClientAuthorizedCompany, ClientCompanyDetailResponse, ClientCompanyShowcaseItem, ClientDeploymentsResponse, ClientExpertiseResponse, ClientGeographyResponse, ClientKpiStats, ClientOverviewResponse (+26 more)

### Community 10 - "delete_request_service.py"
Cohesion: 0.17
Nodes (19): DeleteRequest, EngineerDeletionRequest, request_engineer_deletion(), EngineerDeletionRequestCreate, EngineerDeletionRequestResponse, EngineerDeletionRequestReview, approve_delete_request(), create_delete_request() (+11 more)

### Community 11 - "upload.py"
Cohesion: 0.08
Nodes (29): BulkUpload, bulk_upload(), clean_val(), download_report(), fix_date_order(), get_upload_detail(), get_upload_history(), map_engineer_header() (+21 more)

### Community 12 - "index.ts"
Cohesion: 0.04
Nodes (74): @tanstack/react-query, EngineerPhotoUploadModalProps, DeploymentDiarySection(), DeploymentDiarySectionProps, FileUpload(), EngineerIndividualReportViewProps, useDashboard(), useCreateDeploymentDiary() (+66 more)

### Community 13 - "CompanyContext.tsx"
Cohesion: 0.06
Nodes (60): CompanyThemeSection(), CompanyThemeSectionProps, applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_IDENTIFIER_THEME_MAP, COMPANY_THEMES (+52 more)

### Community 14 - "Session"
Cohesion: 0.11
Nodes (15): complete_engineer_training(), delete_existing_engineer(), get_engineer_photo(), match_engineers_endpoint(), read_engineer(), read_engineer_leaves(), read_engineer_missed_schedules(), read_engineer_performance() (+7 more)

### Community 15 - "ion_skill_service.py"
Cohesion: 0.12
Nodes (24): IonSkillAssessment, IonSkillExperience, IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse, IonSkillAssessmentUpdateItem, IonSkillExperienceCreate (+16 more)

### Community 16 - "Engineer"
Cohesion: 0.08
Nodes (52): run_migration(), AuditLog, Company, CompanySettings, CompanyThemeSettings, Engineer, test_engineer_deletion_requests_flow(), create_access_token() (+44 more)

### Community 17 - "package.json"
Cohesion: 0.06
Nodes (42): allowScripts, esbuild@0.25.12, dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1 (+34 more)

### Community 18 - "test_phase5fb_transfer_backend.py"
Cohesion: 0.13
Nodes (11): EngineerSiteTransferRequestCreate, _CreateDb, _fixture(), _Scalar, test_request_creation_leaves_primary_site_unchanged(), test_request_creation_rejects_duplicate_pending(), test_self_approval_is_rejected(), execute() (+3 more)

### Community 19 - "Base"
Cohesion: 0.08
Nodes (17): Base, migrate_multitenant(), run_migrations(), UserCompany, generate_temporary_password(), verify_password(), bypass_staging_guard_for_sqlite_unit_tests(), db_session() (+9 more)

### Community 20 - "engineer_me.py"
Cohesion: 0.07
Nodes (29): User, ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), generate_engineer_report_summary(), get_current_engineer_profile(), get_my_current_schedule() (+21 more)

### Community 21 - "schedules.py"
Cohesion: 0.11
Nodes (19): create_schedule_missed_schedule(), create_schedule_performance(), create_schedule_travel(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness() (+11 more)

### Community 22 - "dashboard_service.py"
Cohesion: 0.19
Nodes (9): get_dashboard(), ActionChecklistItem, CountryDistributionItem, DashboardMetricsResponse, DeploymentTrendMonth, KPIStats, RecentActivityItem, StatusDistributionItem (+1 more)

### Community 23 - "site_access_service.py"
Cohesion: 0.26
Nodes (14): UserSiteAccess, is_client(), is_fab_manager(), is_ops_executive(), _authorized_admin_for_site(), get_site_capabilities(), grant_site_access(), list_accessible_sites() (+6 more)

### Community 24 - "typing"
Cohesion: 0.08
Nodes (23): EngineerStatusChangeRequest, approve_status_change_request(), list_engineer_status_change_requests(), reject_status_change_request(), request_engineer_status_change(), create_engineer_leave(), EngineerStatusChangeRequestCreate, EngineerStatusChangeRequestResponse (+15 more)

### Community 25 - "test_staging_database_guard.py"
Cohesion: 0.16
Nodes (19): verify_local_staging_database(), batch_provision_and_export_credentials(), test_export_authorization_forbidden_for_non_main_admin(), test_export_failure_rolls_back_atomically(), test_export_workbook_contents(), create_mock_session(), test_batch_provision_service_rejects_supabase_unconditionally(), test_export_endpoint_rejects_supabase_database_via_client() (+11 more)

### Community 26 - "sites.py"
Cohesion: 0.17
Nodes (17): read_root(), change_site_access(), create_site_access(), list_eligible_site_access_users(), list_my_sites(), list_site_access(), list_site_capabilities(), list_sites() (+9 more)

### Community 27 - "Header.tsx"
Cohesion: 0.20
Nodes (16): HeaderProps, filterAlertsBySettings(), useCompanyOperationalAlerts(), useEngineerOperationalAlerts(), useScheduleOperationalAlerts(), useCompanySettings(), useUpdateCompanySettings(), getCompanyOperationalAlerts() (+8 more)

### Community 28 - "travel_service.py"
Cohesion: 0.12
Nodes (11): create_leave(), delete_leave(), get_engineer_leaves(), get_leaves_paginated(), update_leave(), create_travel(), delete_travel(), get_engineer_travel() (+3 more)

### Community 29 - "test_inspect_db_metadata.py"
Cohesion: 0.14
Nodes (13): inspect_database(), InspectorConfig, config(), FakeConnection, FakeCursor, test_database_identity_mismatch_stops_before_metadata(), test_json_contains_approved_top_level_sections(), test_optional_endpoint_identity_is_verified() (+5 more)

### Community 30 - "schedule_service.py"
Cohesion: 0.12
Nodes (11): ScheduleCreate, ScheduleUpdate, complete_engineer_training_workflow(), validate_schedule_readiness_and_mobility(), create_schedule(), delete_schedule(), get_engineer_schedules(), get_schedule_readiness() (+3 more)

### Community 31 - "engineer_site_transfer_service.py"
Cohesion: 0.31
Nodes (17): EngineerSiteTransferRequest, EngineerSiteTransferRequestResponse, approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), _in_scope(), _is_vishay() (+9 more)

### Community 32 - "users.py"
Cohesion: 0.08
Nodes (28): get_accessible_companies(), get_me(), login(), logout(), refresh(), check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings() (+20 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.07
Nodes (33): _all_script_revisions(), _catalog_inventory(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), _normalize_attnums() (+25 more)

### Community 35 - "get_weekly_review_summary"
Cohesion: 0.08
Nodes (12): get_tier_progression_tasks(), review_tier_progression_task(), get_weekly_review(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, MissingFeedbackItem (+4 more)

### Community 36 - "datetime"
Cohesion: 0.16
Nodes (20): upgrade(), upgrade(), upgrade(), upgrade(), upgrade(), CompanySite, FabWaferCapability, Leave (+12 more)

### Community 37 - "routers/client.py"
Cohesion: 0.24
Nodes (7): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce()

### Community 38 - "get_admin_overview"
Cohesion: 0.15
Nodes (7): check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user()

### Community 39 - "useSkills.ts"
Cohesion: 0.30
Nodes (13): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useSkills(), useUpdateSkill(), createSkill(), deleteSkill() (+5 more)

### Community 40 - "services/engineer_matching.py"
Cohesion: 0.16
Nodes (14): EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy(), test_match_engineers_service_tenant_isolation_and_overlap() (+6 more)

### Community 41 - "auth_service.py"
Cohesion: 0.06
Nodes (47): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), create_engineer(), create_engineer_schedule(), read_engineer_filter_options() (+39 more)

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.09
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "log_audit"
Cohesion: 0.06
Nodes (27): delete_existing_leave(), read_leaves(), update_existing_leave(), create_new_performance(), delete_existing_performance(), read_performances(), update_existing_performance(), delete_existing_travel() (+19 more)

### Community 46 - "test_f0_migration.py"
Cohesion: 0.32
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "delete_requests.py"
Cohesion: 0.20
Nodes (8): approve_delete_request(), create_delete_request(), list_delete_requests(), reject_delete_request(), DeleteRequestCreate, DeleteRequestResponse, Config, DeleteRequestReview

### Community 50 - "performance_service.py"
Cohesion: 0.08
Nodes (15): MissedScheduleCreate, MissedScheduleUpdate, apply_vishay_schedule_site_scope(), create_missed_schedule(), delete_missed_schedule(), get_engineer_missed_schedules(), get_missed_schedules_paginated(), get_schedule_missed_schedules() (+7 more)

### Community 51 - "App.tsx"
Cohesion: 0.06
Nodes (72): framer-motion, lucide-react, react, react-router-dom, App(), queryClient, EmptyState(), EmptyStateProps (+64 more)

### Community 53 - "deployment_diary_service.py"
Cohesion: 0.15
Nodes (11): DeploymentDiary, DeploymentDiaryCreate, DeploymentDiaryResponse, DeploymentDiaryUpdate, create_deployment_diary(), delete_deployment_diary(), enrich_diary_metadata(), get_active_schedules_for_engineer() (+3 more)

### Community 56 - "test_fresh_rds_schema_migrations.py"
Cohesion: 0.33
Nodes (5): _calls(), _columns_and_fks(), _files_by_tree(), FreshRdsSchemaMigrationTests, _literal()

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 61 - "alembic/env.py"
Cohesion: 0.38
Nodes (3): get_safe_database_url(), run_migrations_offline(), run_migrations_online()

### Community 67 - "InspectorError"
Cohesion: 0.14
Nodes (13): InspectorError, load_config(), main(), _normalize_ip(), _optional_env(), quote_fixed_identifier(), _required_env(), _required_timeout() (+5 more)

### Community 68 - "unittest"
Cohesion: 0.27
Nodes (3): B4B073DeletionWorkflowTests, _function_source(), _read()

### Community 70 - "useVisa.ts"
Cohesion: 0.25
Nodes (16): useExpiringVisas(), useProgressiveVisa(), useRenewVisa(), useUpdateVisaCommentStatus(), useVisaDetail(), createVisaRecord(), deleteVisaRecord(), getEngineerVisas() (+8 more)

### Community 71 - "EngineersPage.tsx"
Cohesion: 0.09
Nodes (41): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, SearchableMultiSelect(), SearchableMultiSelectProps (+33 more)

### Community 72 - "check_startup_side_effects.py"
Cohesion: 0.31
Nodes (4): main(), _module_level_nodes(), visit(), _terminal_name()

### Community 73 - "schemas/engineer.py"
Cohesion: 0.19
Nodes (7): EngineerCreate, EngineerResponse, EngineerUpdate, validate_email_val(), validate_phone_val(), normalize_name_for_username(), test_normalize_name_for_username()

### Community 74 - "dashboard_service.py"
Cohesion: 0.08
Nodes (27): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report() (+19 more)

### Community 75 - "AST"
Cohesion: 0.24
Nodes (5): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read()

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.21
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 85 - "engineer_site_transfer_requests.py"
Cohesion: 0.38
Nodes (7): approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), list_transfer_requests(), reject_transfer_request(), EngineerSiteTransferRequestReview

### Community 86 - "tier_progression_service.py"
Cohesion: 0.26
Nodes (7): ReviewTask, evaluate_engineer_tier_progression(), generate_tier_progression_tasks(), get_next_tier(), get_tier_progression_tasks(), normalize_tier_string(), process_tier_review_task()

### Community 87 - "test_phase5e_site_access.py"
Cohesion: 0.20
Nodes (6): test_client_and_viewer_cannot_inspect_assignments(), test_eligible_user_query_requires_active_vishay_association(), test_listing_is_server_scoped_and_returns_assignment_details(), test_site_access_scope_allows_manager_and_explicit_operations_roles(), test_site_access_scope_rejects_site_outside_authorized_scope(), user()

### Community 88 - "SiteContext.tsx"
Cohesion: 0.20
Nodes (17): isVishayCompany(), SiteContext, SiteContextValue, SiteProvider(), ADMIN_ROLES, SiteAccessPage(), CompanySite, EligibleSiteAccessUser (+9 more)

### Community 95 - "test_phase5c_site_authorization.py"
Cohesion: 0.27
Nodes (6): _FakeDb, _ScalarResult, test_client_and_viewer_are_read_only_company_wide_for_vishay(), test_explicit_access_requires_active_write_row_for_write_scope(), test_manager_gets_all_active_vishay_sites_without_site_rows(), _user()

### Community 96 - "useLeaves.ts"
Cohesion: 0.40
Nodes (9): useLeaveDetail(), createLeaveRecord(), deleteLeaveRecord(), getEngineerLeaves(), getLeaveById(), getLeaves(), mapApiLeaveToFrontend(), updateLeaveRecord() (+1 more)

### Community 97 - "list_engineer_deletion_requests"
Cohesion: 0.27
Nodes (3): approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request()

### Community 98 - "UUID"
Cohesion: 0.31
Nodes (8): create_engineer(), _engineer_deletion_blockers(), get_engineer_by_id(), get_engineer_filter_options(), get_engineer_report_data(), get_engineers(), get_engineers_paginated(), update_engineer()

### Community 99 - "delete_existing_missed_schedule"
Cohesion: 0.29
Nodes (3): delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule()

### Community 100 - "ast"
Cohesion: 0.36
Nodes (3): EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 104 - "test_phase5g1_remaining_site_isolation.py"
Cohesion: 0.48
Nodes (5): read(), test_admin_restrictions_remain_explicit(), test_engineer_and_schedule_record_guards_cover_remaining_detail_mutations(), test_remaining_list_and_aggregate_layers_use_site_scope(), test_sensitive_router_paths_resolve_authoritative_scope_or_write_guard()

## Knowledge Gaps
- **38 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `engineer_me.py` to `main.py`, `company_theme_service.py`, `client_service.py`, `delete_request_service.py`, `upload.py`, `ion_skill_service.py`, `Engineer`, `Base`, `schedules.py`, `site_access_service.py`, `typing`, `test_staging_database_guard.py`, `sites.py`, `engineer_site_transfer_service.py`, `users.py`, `datetime`, `routers/client.py`, `get_admin_overview`, `auth_service.py`, `log_audit`, `delete_requests.py`, `TestPaginationAndPerformance`, `test_engineer_search_advanced.py`, `dashboard_service.py`, `engineer_site_transfer_requests.py`, `list_engineer_deletion_requests`, `database.py`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 113 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 113 INFERRED edges - model-reasoned connections that need verification._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.09306930693069307 - nodes in this community are weakly interconnected._
- **Why does `Engineer` connect `Engineer` to `main.py`, `client_service.py`, `delete_request_service.py`, `upload.py`, `ion_skill_service.py`, `test_phase5fb_transfer_backend.py`, `Base`, `engineer_me.py`, `schedules.py`, `dashboard_service.py`, `typing`, `test_staging_database_guard.py`, `travel_service.py`, `schedule_service.py`, `engineer_site_transfer_service.py`, `datetime`, `services/engineer_matching.py`, `auth_service.py`, `log_audit`, `performance_service.py`, `deployment_diary_service.py`, `test_engineer_search_advanced.py`, `tier_progression_service.py`, `UUID`, `database.py`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Are the 40 inferred relationships involving `Engineer` (e.g. with `request_engineer_deletion()` and `generate_engineer_report_summary()`) actually correct?**
  _`Engineer` has 40 INFERRED edges - model-reasoned connections that need verification._
- **Should `ClientPortalPage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.051791629027401385 - nodes in this community are weakly interconnected._
- **Why does `enforce_company_isolation()` connect `auth_service.py` to `users.py`, `list_engineer_deletion_requests`, `delete_existing_missed_schedule`, `get_weekly_review_summary`, `main.py`, `get_admin_overview`, `client_service.py`, `delete_request_service.py`, `dashboard_service.py`, `log_audit`, `upload.py`, `delete_requests.py`, `engineer_me.py`, `schedules.py`, `dashboard_service.py`, `typing`, `engineer_site_transfer_service.py`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._