# Graph Report - GFO  (2026-12-16)

## Corpus Check
- 652 files · ~1,423,326 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 100 file(s) not represented in the graph (top: .css 86, (none) 5, .example 3)

## Summary
- 5243 nodes · 16447 edges · 242 communities (148 shown, 94 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 743 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c6980da3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- auth_service.py
- ClientPortalPage.tsx
- package.json
- EngineerIonSkillMatrixTab.tsx
- schedules.py
- routers/missed_schedule.py
- test_f0_4c_silent_noop.py
- EngineersPage.tsx
- client_service.py
- get_dashboard_metrics
- bulk_upload
- engineer_service.py
- CompanyContext.tsx
- typing
- ion_skill_service.py
- useAuth
- enforce_company_isolation
- lib
- log_audit
- services/engineer_matching.py
- users.py
- SiteAccessPage.tsx
- useCompany
- object_to_dict
- get_current_engineer_profile
- shared.js
- diagram.js
- inspect_db_metadata.py
- sites.py
- engineer_status_change_request_service.py
- test_staging_database_guard.py
- alembic_fresh_rds/env.py
- EngineersPage_20261216161456.tsx
- clamp
- scenes/lib.js
- photos.mjs
- skills.py
- test_phase5e_site_access.py
- delete_request_service.py
- routers/leave.py
- FreshRdsInfrastructureTests
- compilerOptions
- axios.ts
- test_f0_migration.py
- compilerOptions
- UploadPage.tsx
- TestPaginationAndPerformance
- resolve_effective_company_id
- react
- io
- SharePointServiceError
- test_fresh_rds_schema_migrations.py
- .oxlintrc.json
- Settings
- test_phase5fb_transfer_backend.py
- tsconfig.json
- vercel.json
- consistency.mjs
- pathlib
- shader
- icons.mjs
- test_phase5g2_upload_security.py
- dotted-globe/effect.js
- build.js
- delete_requests.py
- AST
- test_f0_2_env_compatibility.py
- _Rows
- User
- schemas/schedule.py
- get_accessible_site_ids
- start.mjs
- unittest
- fx.js
- copy-lint.mjs
- IonEngineerHistoryDrawer.tsx
- photo.js
- gate.mjs
- bake.mjs
- ref_node_fs
- moments.mjs
- bulk_upload_service.py
- duotone-grade/effect.js
- print3d.js
- perf.mjs
- split-reveal/object.js
- kit.js
- _demo/shoot.mjs
- ui.js
- rng
- loop
- scripts/shoot.mjs
- backgrounds/check.mjs
- effects.mjs
- mountPrint
- system.js
- moments/lib.js
- layout/check.mjs
- mount
- mount
- runWidth
- motion.js
- norm
- WorldMapDistribution.tsx
- soft-light-bars/effect.js
- photoGL
- sleep
- create_deployment_diary
- test_phase5g1_remaining_site_isolation.py
- deal.mjs
- test_vishay_engineer_directory.py
- pathlib
- product-render/auto.js
- withLoop
- get_current_user
- stage
- mountProduct
- bakeDraw
- line-engraving/effect.js
- test_vishay_schedule_workflow.py
- layout.js
- useIonSkills.ts
- block
- product-turntable/object.js
- User
- halftone-screen/effect.js
- ruled-grounds/effect.js
- init
- gradient-mesh/effect.js
- s
- painterly-landscape/effect.js
- get_weekly_review_summary
- film-light-leak/effect.js
- god-rays/effect.js
- prism-dispersion/effect.js
- _scenes/auto.js
- engineers.py
- aurora-curtains/effect.js
- silk-folds/effect.js
- print-globe/object.js
- useSchedule.ts
- _print-core/auto.js
- WeeklyReviewPage.tsx
- f0_core_fresh_schema.py
- picture-develops/moment.js
- 0001_add_engineer_account_fields.py
- useSkills.ts
- useVisa.ts
- useDeploymentDiary.ts
- photo-chapters/moment.js
- chat/fragment.js
- word-highlight/moment.js
- { color, normalizePalette, readPalette, GLSL_LIB }
- routers/travel.py
- dependencies
- get_tier_progression_tasks
- routers/reports.py
- fix_date_order
- test_vishay_assigned_fab.py
- IonCurrentSkillsSummaryView.tsx
- get_safe_database_url
- f1_tenant_settings.py
- read_root

## God Nodes (most connected - your core abstractions)
1. `User` - 219 edges
2. `Engineer` - 154 edges
3. `lib()` - 148 edges
4. `Company` - 126 edges
5. `enforce_company_isolation()` - 99 edges
6. `react` - 94 edges
7. `useCompany()` - 92 edges
8. `useAuth()` - 84 edges
9. `Schedule` - 83 edges
10. `lucide-react` - 76 edges

## Surprising Connections (you probably didn't know these)
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryUpdate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_deployment_diary_flow()` --uses--> `Engineer`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/engineer.py
- `test_deployment_diary_flow()` --uses--> `Company`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/company.py
- `test_company_theme_api()` --uses--> `User`  [INFERRED]
  scratch/test_company_theme.py → backend/app/models/user.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (242 total, 94 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.11
Nodes (69): clsx, tailwind-merge, AddPerformanceModal(), EngineerPhotoUploadModal(), GlobalSearch(), GlobalSearchProps, TableSkeleton(), Column (+61 more)

### Community 1 - "auth_service.py"
Cohesion: 0.11
Nodes (44): EngineerSiteTransferRequest, UserSiteAccess, get_dashboard(), read_engineer_schedules(), read_engineers(), EngineerSiteTransferRequestResponse, log_audit(), enforce_record_site_access() (+36 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.07
Nodes (51): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+43 more)

### Community 3 - "package.json"
Cohesion: 0.09
Nodes (29): allowScripts, esbuild@0.25.12, devDependencies, autoprefixer@^10.4.20, postcss@^8.5.3, tailwindcss@^3.4.17, @types/node@^22.13.10, @types/react@^18.3.18 (+21 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.22
Nodes (23): DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), EngineerIonSkillMatrixTabProps, formatDateShort(), IonAddEditExperienceModal(), IonEngineerHistoryDrawer(), formatDate() (+15 more)

### Community 5 - "schedules.py"
Cohesion: 0.07
Nodes (28): create_schedule_missed_schedule(), create_schedule_performance(), create_schedule_travel(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness() (+20 more)

### Community 6 - "routers/missed_schedule.py"
Cohesion: 0.10
Nodes (12): delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule(), MissedScheduleUpdate, apply_vishay_schedule_site_scope(), get_missed_schedule_and_verify(), create_missed_schedule(), delete_missed_schedule() (+4 more)

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "EngineersPage.tsx"
Cohesion: 0.09
Nodes (41): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, useApproveEngineerDeletionRequest(), useEngineerDeletionRequests() (+33 more)

### Community 9 - "client_service.py"
Cohesion: 0.08
Nodes (41): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+33 more)

### Community 10 - "get_dashboard_metrics"
Cohesion: 0.37
Nodes (8): ActionChecklistItem, CountryDistributionItem, DashboardMetricsResponse, DeploymentTrendMonth, KPIStats, RecentActivityItem, StatusDistributionItem, get_dashboard_metrics()

### Community 11 - "bulk_upload"
Cohesion: 0.15
Nodes (12): bulk_upload(), clean_val(), map_engineer_header(), norm_date(), norm_str(), norm_uuid(), normalize_header(), parse_boolean() (+4 more)

### Community 12 - "engineer_service.py"
Cohesion: 0.10
Nodes (20): generate_engineer_report_summary(), UserOwnerSummary, VisaCommentUpdate, VisaCreate, VisaUpdate, apply_vishay_engineer_site_scope(), delete_engineer(), _engineer_deletion_blockers() (+12 more)

### Community 13 - "CompanyContext.tsx"
Cohesion: 0.05
Nodes (67): EngineerIndividualReportViewProps, CompanyThemeSection(), CompanyThemeSectionProps, applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_IDENTIFIER_THEME_MAP (+59 more)

### Community 14 - "typing"
Cohesion: 0.04
Nodes (37): upgrade(), upgrade(), get_db(), global_exception_handler(), CompanyThemeSettings, check_main_admin(), create_user(), export_engineer_credentials() (+29 more)

### Community 15 - "ion_skill_service.py"
Cohesion: 0.12
Nodes (25): IonSkillAssessment, IonSkillExperience, IonSkillTool, IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse, IonSkillAssessmentUpdateItem (+17 more)

### Community 16 - "useAuth"
Cohesion: 0.13
Nodes (40): NotificationToastContainer(), useAuth(), useCreateEngineerMeLeave(), useCreateEngineerMeSkill(), useDeleteEngineerMeSkill(), useEngineerMe(), useEngineerMeCurrentSchedule(), useEngineerMeNextSchedule() (+32 more)

### Community 17 - "enforce_company_isolation"
Cohesion: 0.09
Nodes (21): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), create_ion_experience(), delete_ion_assessment(), delete_ion_experience() (+13 more)

### Community 18 - "lib"
Cohesion: 0.06
Nodes (135): lib(), add(), arrive(), audit(), backdrop(), barRoot(), beneath(), bordered() (+127 more)

### Community 19 - "log_audit"
Cohesion: 0.07
Nodes (31): migrate_multitenant(), UserCompany, create_user_admin(), get_admin_overview(), get_all_users(), update_user_admin(), get_audit_logs(), batch_provision_and_export_credentials() (+23 more)

### Community 20 - "services/engineer_matching.py"
Cohesion: 0.15
Nodes (14): EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy(), test_match_engineers_service_tenant_isolation_and_overlap() (+6 more)

### Community 21 - "users.py"
Cohesion: 0.12
Nodes (22): get_accessible_companies(), get_me(), login(), logout(), refresh(), check_global_admin(), create_new_user(), delete_user_account() (+14 more)

### Community 22 - "SiteAccessPage.tsx"
Cohesion: 0.15
Nodes (21): SearchableMultiSelect(), SearchableMultiSelectOption, SearchableMultiSelectProps, isVishayCompany(), SiteContext, SiteContextValue, SiteProvider(), ADMIN_ROLES (+13 more)

### Community 23 - "useCompany"
Cohesion: 0.08
Nodes (40): @tanstack/react-query, AppLayout(), Header(), HeaderProps, Sidebar(), SidebarProps, useCompany(), useSite() (+32 more)

### Community 24 - "object_to_dict"
Cohesion: 0.08
Nodes (16): create_new_performance(), delete_existing_performance(), read_performances(), update_existing_performance(), read_derived_pto(), PerformanceUpdate, object_to_dict(), sanitize_values() (+8 more)

### Community 25 - "get_current_engineer_profile"
Cohesion: 0.08
Nodes (18): ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves(), get_my_next_schedule() (+10 more)

### Community 26 - "shared.js"
Cohesion: 0.06
Nodes (93): init(), PARAMS, init(), PARAMS, DATA, FULL, init(), MONTHS (+85 more)

### Community 27 - "diagram.js"
Cohesion: 0.05
Nodes (46): api, auto(), axesOf(), CAPS, clamp(), cleanName(), Diagram, ease() (+38 more)

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.05
Nodes (49): main(), _module_level_nodes(), visit(), _terminal_name(), _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints() (+41 more)

### Community 30 - "sites.py"
Cohesion: 0.10
Nodes (24): get_db_health(), get_health(), change_site_access(), create_site_access(), list_eligible_site_access_users(), list_my_sites(), list_site_access(), list_site_capabilities() (+16 more)

### Community 31 - "engineer_status_change_request_service.py"
Cohesion: 0.20
Nodes (11): EngineerStatusChangeRequest, approve_status_change_request(), list_engineer_status_change_requests(), reject_status_change_request(), request_engineer_status_change(), EngineerStatusChangeRequestResponse, approve_status_change_request(), create_status_change_request() (+3 more)

### Community 32 - "test_staging_database_guard.py"
Cohesion: 0.27
Nodes (15): verify_local_staging_database(), create_mock_session(), test_batch_provision_service_rejects_supabase_unconditionally(), test_export_endpoint_rejects_supabase_database_via_client(), test_guard_allows_valid_local_staging_ipv6(), test_guard_allows_valid_local_staging_localhost(), test_guard_allows_valid_local_staging_socket(), test_guard_rejects_arbitrary_remote_host() (+7 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.07
Nodes (33): _all_script_revisions(), _catalog_inventory(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), _normalize_attnums() (+25 more)

### Community 34 - "EngineersPage_20261216161456.tsx"
Cohesion: 0.12
Nodes (6): COMPETENCY_LEVEL_OPTIONS, MODULE_TYPE_OPTIONS, VISHAY_MODULE_OPTIONS, COMPETENCY_LEVEL_OPTIONS, MODULE_TYPE_OPTIONS, VISHAY_MODULE_OPTIONS

### Community 35 - "clamp"
Cohesion: 0.19
Nodes (20): clamp(), cssHex(), filmicInv(), filmicJs(), fromOklab(), gam22(), groundPalette(), hexRgb() (+12 more)

### Community 36 - "scenes/lib.js"
Cohesion: 0.08
Nodes (49): destroy(), cloudCanvas(), mount(), mount(), mount(), mount(), mount(), mount() (+41 more)

### Community 37 - "photos.mjs"
Cohesion: 0.06
Nodes (69): ALIAS, argv, byId, cmdPath(), craftFits(), craftOf(), CRAFTS, credit() (+61 more)

### Community 38 - "skills.py"
Cohesion: 0.12
Nodes (12): delete_existing_skill(), read_skills(), update_existing_skill(), SkillCreate, SkillResponse, SkillUpdate, get_skill_and_verify(), create_skill() (+4 more)

### Community 39 - "test_phase5e_site_access.py"
Cohesion: 0.13
Nodes (8): test_client_and_viewer_cannot_inspect_assignments(), test_delete_site_access_removes_assignment(), delete(), test_eligible_user_query_requires_active_vishay_association(), test_listing_is_server_scoped_and_returns_assignment_details(), test_site_access_scope_allows_manager_and_explicit_operations_roles(), test_site_access_scope_rejects_site_outside_authorized_scope(), user()

### Community 40 - "delete_request_service.py"
Cohesion: 0.13
Nodes (21): DeleteRequest, EngineerDeletionRequest, approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request(), request_engineer_deletion(), EngineerDeletionRequestCreate, EngineerDeletionRequestResponse (+13 more)

### Community 41 - "routers/leave.py"
Cohesion: 0.11
Nodes (10): delete_existing_leave(), read_leaves(), update_existing_leave(), LeaveCreate, LeaveResponse, LeaveUpdate, create_leave(), delete_leave() (+2 more)

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.09
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "axios.ts"
Cohesion: 0.06
Nodes (58): useLeaveDetail(), usePerformanceDetail(), useTravelDetail(), getEngineerById(), resolveEngineerName(), resolveEngineerOrbitId(), createLeaveRecord(), deleteLeaveRecord() (+50 more)

### Community 46 - "test_f0_migration.py"
Cohesion: 0.32
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "UploadPage.tsx"
Cohesion: 0.20
Nodes (12): FileUpload(), useUploadHistory(), useUploadHistoryById(), getStatusBadgeColor(), UploadPage(), getUploadHistory(), getUploadHistoryById(), mapApiUploadToFrontend() (+4 more)

### Community 50 - "resolve_effective_company_id"
Cohesion: 0.12
Nodes (13): CompanySettings, get_company_theme(), check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id(), update_settings(), CompanySettingsResponse (+5 more)

### Community 51 - "react"
Cohesion: 0.07
Nodes (59): framer-motion, lucide-react, react, react-router-dom, App(), queryClient, AddPerformanceModalProps, EmptyState() (+51 more)

### Community 53 - "io"
Cohesion: 0.17
Nodes (18): create_test_excel_bytes(), create_test_excel_bytes(), get_auth_token(), test_upload_photo_cross_company_rejection(), test_upload_photo_invalid_file_format(), test_upload_photo_oversized_file(), test_upload_photo_sharepoint_failure_rolls_back(), test_upload_photo_success_updates_db_and_audit() (+10 more)

### Community 56 - "test_fresh_rds_schema_migrations.py"
Cohesion: 0.33
Nodes (5): _calls(), _columns_and_fks(), _files_by_tree(), FreshRdsSchemaMigrationTests, _literal()

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 61 - "test_phase5fb_transfer_backend.py"
Cohesion: 0.11
Nodes (18): approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), list_transfer_requests(), reject_transfer_request(), EngineerSiteTransferRequestCreate, EngineerSiteTransferRequestReview (+10 more)

### Community 67 - "consistency.mjs"
Cohesion: 0.03
Nodes (62): argv, asJson, AUDIENCE, BANNED, BUSY_EDGE, BUSY_RNG, CATEGORY, CHECKS (+54 more)

### Community 68 - "pathlib"
Cohesion: 0.31
Nodes (3): B4B073DeletionWorkflowTests, _function_source(), _read()

### Community 69 - "shader"
Cohesion: 0.06
Nodes (56): mount(), params, tones(), uniforms(), mount(), params, tones(), uniforms() (+48 more)

### Community 70 - "icons.mjs"
Cohesion: 0.08
Nodes (54): ALIAS, argv, CACHE, checkCmd(), clean(), colours(), contentBox(), fetchCached() (+46 more)

### Community 71 - "test_phase5g2_upload_security.py"
Cohesion: 0.16
Nodes (13): register_report_ownership(), _report_metadata_path(), validate_vishay_upload_rows(), FakeDb, report_setup(), test_authorized_report_download_and_owner_enforcement(), test_cross_company_and_invalid_schedule_references_are_rejected(), test_inactive_site_reference_is_rejected() (+5 more)

### Community 72 - "dotted-globe/effect.js"
Cohesion: 0.08
Nodes (55): CITIES, earthSampler(), easeInOut(), easeOut(), fib(), hueIn(), LAKES, LAND (+47 more)

### Community 73 - "build.js"
Cohesion: 0.08
Nodes (50): add(), AXES, axisAngle(), axisOf(), build(), BUILTIN, checkSpec(), colorOf() (+42 more)

### Community 74 - "delete_requests.py"
Cohesion: 0.17
Nodes (9): approve_delete_request(), create_delete_request(), list_delete_requests(), reject_delete_request(), DeleteRequestCreate, DeleteRequestResponse, Config, DeleteRequestReview (+1 more)

### Community 75 - "AST"
Cohesion: 0.15
Nodes (8): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read(), EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.21
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 84 - "User"
Cohesion: 0.13
Nodes (17): Base, run_migrations(), AuditLog, CompanySite, DeploymentDiary, FabWaferCapability, Leave, MissedSchedule (+9 more)

### Community 85 - "schemas/schedule.py"
Cohesion: 0.12
Nodes (14): AssignedEngineerSummary, ScheduleCommentUpdate, ScheduleCreate, ScheduleMarkAddressedResponse, ScheduleUpdate, complete_engineer_training_workflow(), validate_schedule_readiness_and_mobility(), create_schedule() (+6 more)

### Community 86 - "get_accessible_site_ids"
Cohesion: 0.27
Nodes (6): _FakeDb, _ScalarResult, test_client_and_viewer_are_read_only_company_wide_for_vishay(), test_explicit_access_requires_active_write_row_for_write_scope(), test_manager_gets_all_active_vishay_sites_without_site_rows(), _user()

### Community 87 - "start.mjs"
Cohesion: 0.05
Nodes (45): ALIAS, allTypes, args, axisOrder(), axisVal(), block(), buttonInk(), dealTypes() (+37 more)

### Community 95 - "fx.js"
Cohesion: 0.07
Nodes (45): BASE_UNIFORMS, CALM_SPOTS, clamp(), compose(), cssToHex(), DEFAULT_PALETTE, enforceBudget(), FOCAL (+37 more)

### Community 96 - "copy-lint.mjs"
Cohesion: 0.07
Nodes (47): APART, args, attrOf(), BLOCK, brandsOf(), CAST, CAST_CO, clip() (+39 more)

### Community 98 - "IonEngineerHistoryDrawer.tsx"
Cohesion: 0.15
Nodes (17): react-dom@^18.3.1, react-dom, AssessmentDraft, IonAddEditExperienceModalProps, formatDate(), IonEngineerHistoryDrawerProps, ION_COMPANY_ID, ION_SKILL_LEVELS (+9 more)

### Community 112 - "photo.js"
Cohesion: 0.06
Nodes (43): FLAT, inks(), mount(), params, analyse(), analyses, BASE, bestSrc() (+35 more)

### Community 113 - "gate.mjs"
Cohesion: 0.04
Nodes (70): applyFlags(), args, attrs(), base, browserChecks(), children, codeOnly(), copyChecks() (+62 more)

### Community 114 - "bake.mjs"
Cohesion: 0.07
Nodes (38): addRing(), area(), args, bb, BOX, chains(), clipLine(), clipRing() (+30 more)

### Community 115 - "ref_node_fs"
Cohesion: 0.06
Nodes (26): DARK, deal(), FLAT_TYPES, HERE, OWN_LOUD, random(), roleOf(), strHash() (+18 more)

### Community 116 - "moments.mjs"
Cohesion: 0.09
Nodes (35): auditPage(), buildIndex(), cmdCheck(), cmdGallery(), cmdList(), cmdPick(), cmdServe(), cmdSheet() (+27 more)

### Community 117 - "bulk_upload_service.py"
Cohesion: 0.38
Nodes (8): BulkUpload, BulkUploadResponse, create_bulk_upload(), get_bulk_upload_by_id(), get_bulk_uploads_history(), get_bulk_uploads_history_paginated(), map_to_response(), update_bulk_upload()

### Community 118 - "duotone-grade/effect.js"
Cohesion: 0.13
Nodes (36): calmMax(), clamp01(), coverScale(), finish(), guard(), hueDist(), isMuddy(), isViolet() (+28 more)

### Community 119 - "print3d.js"
Cohesion: 0.05
Nodes (42): EFFECT_LABEL, PAPERS, acquire(), atlas, CELL, colMajor(), COMMON_PARAMS, config (+34 more)

### Community 121 - "perf.mjs"
Cohesion: 0.08
Nodes (31): analyse(), args, B, child, count(), cpuSnap(), die(), exited (+23 more)

### Community 122 - "split-reveal/object.js"
Cohesion: 0.18
Nodes (29): DEFAULT_SEQUENCE, mount(), cutOut(), DEFAULT_PHOTO, lin(), LUT, mount(), build() (+21 more)

### Community 123 - "kit.js"
Cohesion: 0.08
Nodes (28): demo(), esc(), q, creditsLine(), photoCredit(), demo(), esc(), PALETTES (+20 more)

### Community 124 - "_demo/shoot.mjs"
Cohesion: 0.12
Nodes (31): argv, buildIndex(), chrome(), cmdMake(), cmdProbe(), cmdShoot(), COSTS, decodePNG() (+23 more)

### Community 125 - "ui.js"
Cohesion: 0.09
Nodes (30): addPause(), AGAIN, bakeQueue, BASE, boxes, boxOf(), cache, css (+22 more)

### Community 126 - "rng"
Cohesion: 0.14
Nodes (28): BAYER4, fallbackCSS(), hash2(), makeNoise(), mountAscii(), buildAtlas(), draw(), layout() (+20 more)

### Community 127 - "loop"
Cohesion: 0.10
Nodes (17): init(), init(), init(), init(), init(), init(), secs(), init() (+9 more)

### Community 128 - "scripts/shoot.mjs"
Cohesion: 0.09
Nodes (22): tilesMod, args, call(), child, defaultProfile(), guard, HEIGHTS, jumpTo() (+14 more)

### Community 129 - "backgrounds/check.mjs"
Cohesion: 0.08
Nodes (21): allIds, args, boxIds, by, child, defaultProfile(), fails, guard (+13 more)

### Community 130 - "effects.mjs"
Cohesion: 0.07
Nodes (47): clashes(), dealable(), filterEffects(), fitsKind(), kindOf(), KINDS, parseSlot(), pick() (+39 more)

### Community 131 - "mountPrint"
Cohesion: 0.18
Nodes (26): isDarkPaper(), mountPrint(), adapt(), advance(), applyNarrow(), ensureGlyphs(), fit(), frameEmpty() (+18 more)

### Community 132 - "system.js"
Cohesion: 0.14
Nodes (26): actionbar(), DAY_NAMES, DAYS, daySet(), faq(), forms(), glowOnHover(), GROUNDS (+18 more)

### Community 133 - "moments/lib.js"
Cohesion: 0.11
Nodes (14): clamp(), ease, phone(), reduced(), scrub(), still(), stillWhy(), BASE (+6 more)

### Community 134 - "layout/check.mjs"
Cohesion: 0.05
Nodes (33): args, child, chrome, defaultProfile(), guard, here, { heroes }, kill() (+25 more)

### Community 135 - "mount"
Cohesion: 0.15
Nodes (21): config, lifecycle(), loop(), sync(), makeGL(), makeNoise(), mount(), applyMask() (+13 more)

### Community 136 - "mount"
Cohesion: 0.19
Nodes (22): makeLayer(), mount(), calmAt(), colours(), count(), draw(), drawGrid(), drawPulse() (+14 more)

### Community 137 - "runWidth"
Cohesion: 0.12
Nodes (23): auditFindings(), bySev(), clean(), clusterLooks(), extrasFindings(), groupLike(), groupSame(), invertedLook() (+15 more)

### Community 139 - "motion.js"
Cohesion: 0.19
Nodes (19): boxOf(), counts(), enter(), enterSteps(), fontsIn(), hostOf(), init(), jump() (+11 more)

### Community 140 - "norm"
Cohesion: 0.15
Nodes (18): addressMod, areaMod, basicsMod, CDP, copyChecks(), copyTerms(), holds(), holdsAny() (+10 more)

### Community 141 - "WorldMapDistribution.tsx"
Cohesion: 0.18
Nodes (16): ClientWorldMap(), ClientWorldMapProps, getPathBounds(), getPathBounds(), WorldMapDistribution(), WorldMapDistributionProps, CountrySvgPath, WORLD_MAP_PATHS (+8 more)

### Community 142 - "soft-light-bars/effect.js"
Cohesion: 0.24
Nodes (19): alpha(), banned(), blendsClean(), companion(), darkLight(), fallback(), guard(), hueGap() (+11 more)

### Community 143 - "photoGL"
Cohesion: 0.20
Nodes (18): mount(), params, makeTexture(), photoGL(), adapt(), bindTextures(), draw(), finish() (+10 more)

### Community 144 - "sleep"
Cohesion: 0.22
Nodes (14): cropTo(), deadIoPass(), glFallbackPass(), hiddenNow(), hiddenWalk(), lose(), narrowPass(), reducedPass() (+6 more)

### Community 145 - "create_deployment_diary"
Cohesion: 0.16
Nodes (7): create_deployment_diary(), delete_deployment_diary(), enrich_diary_metadata(), get_active_schedules_for_engineer(), get_deployment_diaries(), get_deployment_diary_by_id(), update_deployment_diary()

### Community 146 - "test_phase5g1_remaining_site_isolation.py"
Cohesion: 0.48
Nodes (5): read(), test_admin_restrictions_remain_explicit(), test_engineer_and_schedule_record_guards_cover_remaining_detail_mutations(), test_remaining_list_and_aggregate_layers_use_site_scope(), test_sensitive_router_paths_resolve_authoritative_scope_or_write_guard()

### Community 147 - "deal.mjs"
Cohesion: 0.15
Nodes (16): args, darkIds(), dealOnce(), draw(), fits(), HAS, here, hero (+8 more)

### Community 148 - "test_vishay_engineer_directory.py"
Cohesion: 0.23
Nodes (5): _CapturingDb, _EmptyResult, _query(), test_company_wide_vishay_directory_includes_unassigned_engineers(), test_site_scoped_vishay_directory_does_not_expand_to_unassigned_engineers()

### Community 149 - "pathlib"
Cohesion: 0.14
Nodes (3): read(), test_backend_uses_exact_shift_values_and_default(), test_frontend_serializes_and_displays_shift_type()

### Community 150 - "product-render/auto.js"
Cohesion: 0.19
Nodes (15): apply(), ATTRS, cache, claimed, json(), mountAll(), optsOf(), placeOf() (+7 more)

### Community 151 - "withLoop"
Cohesion: 0.20
Nodes (10): init(), init(), DATA, init(), PREV, isStill(), withLoop(), init() (+2 more)

### Community 152 - "get_current_user"
Cohesion: 0.20
Nodes (9): delete_existing_visa(), read_visas(), update_existing_visa(), update_visa_comment_status(), VisaCommentStatusUpdate, VisaResponse, get_current_user(), get_visa_and_verify() (+1 more)

### Community 153 - "stage"
Cohesion: 0.33
Nodes (13): renderScale(), hasWebGL(), reducedMotion(), stage(), draw(), fallBack(), fit(), flatFrame() (+5 more)

### Community 154 - "mountProduct"
Cohesion: 0.31
Nodes (15): mountProduct(), clearInner(), done(), layout(), measureStill(), mountLive(), palette(), renderStill() (+7 more)

### Community 155 - "bakeDraw"
Cohesion: 0.22
Nodes (14): bakeDpr(), bakeDraw(), bakeOne(), grounds(), groundSpec(), liveOn(), mountAt(), nextBake() (+6 more)

### Community 156 - "line-engraving/effect.js"
Cohesion: 0.32
Nodes (12): resolveParams(), clamp(), f1(), fallback(), holdStill(), inkOf(), layout(), lin() (+4 more)

### Community 157 - "test_vishay_schedule_workflow.py"
Cohesion: 0.20
Nodes (3): _CapturingDb, _EmptyRows, test_schedule_listing_applies_site_filter_before_pagination()

### Community 158 - "layout.js"
Cohesion: 0.37
Nodes (12): collage(), film(), init(), letters(), liveWord(), lockLines(), other(), phone() (+4 more)

### Community 159 - "useIonSkills.ts"
Cohesion: 0.22
Nodes (16): useDeleteIonAssessment(), useEngineerIonCurrentSummary(), useEngineerIonHistory(), useIonCompanySummary(), useIonExperience(), createIonExperience(), deleteIonAssessment(), deleteIonExperience() (+8 more)

### Community 160 - "block"
Cohesion: 0.15
Nodes (20): activeIn(), allow(), applyWaivers(), below(), block(), dotOf(), errorReason(), findProject() (+12 more)

### Community 161 - "product-turntable/object.js"
Cohesion: 0.21
Nodes (11): CAM, cross(), dot(), fitCamera(), FORMS, LABELS, NAMES, norm() (+3 more)

### Community 163 - "User"
Cohesion: 0.08
Nodes (35): run_migration(), Company, Engineer, User, parse_uuid_safe(), test_engineer_deletion_requests_flow(), create_access_token(), get_password_hash() (+27 more)

### Community 164 - "halftone-screen/effect.js"
Cohesion: 0.38
Nodes (10): clamp(), f1(), fallback(), inks(), layout(), lin(), mount(), params (+2 more)

### Community 165 - "ruled-grounds/effect.js"
Cohesion: 0.38
Nodes (10): clean(), fallback(), geometry(), inBand(), lightAt(), mount(), params, step() (+2 more)

### Community 167 - "init"
Cohesion: 0.18
Nodes (5): init(), init(), done(), init(), POINTER_SVG

### Community 169 - "gradient-mesh/effect.js"
Cohesion: 0.33
Nodes (9): ADD, at(), DEAL, L(), mount(), params, sat(), tones() (+1 more)

### Community 171 - "painterly-landscape/effect.js"
Cohesion: 0.42
Nodes (8): at(), grainLayer(), L(), mount(), params, sat(), tones(), uniforms()

### Community 172 - "get_weekly_review_summary"
Cohesion: 0.07
Nodes (16): get_weekly_review(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, MissingFeedbackItem, OverdueActionItem, WeeklyReviewKPIs (+8 more)

### Community 173 - "film-light-leak/effect.js"
Cohesion: 0.50
Nodes (7): guard(), isWarm(), mount(), params, pickEdge(), tones(), uniforms()

### Community 174 - "god-rays/effect.js"
Cohesion: 0.50
Nodes (7): aim(), fits(), mount(), params, tones(), uniforms(), warm()

### Community 175 - "prism-dispersion/effect.js"
Cohesion: 0.50
Nodes (7): hd(), layout(), mount(), params, spectrumCentre(), tones(), uniforms()

### Community 177 - "_scenes/auto.js"
Cohesion: 0.36
Nodes (7): claimed, IDS, json(), LOOPING, mountAll(), scenes, srcOf()

### Community 178 - "engineers.py"
Cohesion: 0.09
Nodes (30): complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa(), delete_existing_engineer(), get_engineer_photo() (+22 more)

### Community 179 - "aurora-curtains/effect.js"
Cohesion: 0.52
Nodes (6): at(), L(), mount(), params, tones(), uniforms()

### Community 180 - "silk-folds/effect.js"
Cohesion: 0.52
Nodes (6): cool(), mount(), params, sheenTurn(), tones(), uniforms()

### Community 182 - "useSchedule.ts"
Cohesion: 0.24
Nodes (16): useMarkScheduleCommentAddressed(), useScheduleDetail(), useSchedules, useUpdateScheduleCommentStatus(), createSchedule(), deleteSchedule(), getEngineerSchedules(), getScheduleById() (+8 more)

### Community 183 - "_print-core/auto.js"
Cohesion: 0.47
Nodes (5): claimed, json(), mountAll(), placeOf(), prints

### Community 184 - "WeeklyReviewPage.tsx"
Cohesion: 0.26
Nodes (13): useReviewTierProgression(), useTierProgressionTasks(), useWeeklyReview(), WeeklyReviewPage(), getTierProgressionTasks(), isValidUUID(), mapReviewTask(), reviewTierProgressionTask() (+5 more)

### Community 188 - "useSkills.ts"
Cohesion: 0.32
Nodes (12): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useUpdateSkill(), createSkill(), deleteSkill(), getEngineerSkills() (+4 more)

### Community 190 - "useVisa.ts"
Cohesion: 0.25
Nodes (16): useExpiringVisas(), useProgressiveVisa(), useRenewVisa(), useUpdateVisaCommentStatus(), useVisaDetail(), createVisaRecord(), deleteVisaRecord(), getEngineerVisas() (+8 more)

### Community 191 - "useDeploymentDiary.ts"
Cohesion: 0.24
Nodes (13): DeploymentDiarySection(), useCreateDeploymentDiary(), useDeleteDeploymentDiary(), useDeploymentDiaries(), useUpdateDeploymentDiary(), createDeploymentDiary(), deleteDeploymentDiary(), DeploymentDiaryPaginatedResponse (+5 more)

### Community 212 - "routers/travel.py"
Cohesion: 0.25
Nodes (5): delete_existing_travel(), read_travel_arrangements(), update_existing_travel(), enforce_delete_permission(), get_travel_and_verify()

### Community 213 - "dependencies"
Cohesion: 0.17
Nodes (12): dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1, react-router-dom@^7.3.0, recharts@^2.15.1 (+4 more)

### Community 215 - "get_tier_progression_tasks"
Cohesion: 0.24
Nodes (3): get_tier_progression_tasks(), require_manager_or_admin(), review_tier_progression_task()

### Community 217 - "routers/reports.py"
Cohesion: 0.07
Nodes (34): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report() (+26 more)

### Community 224 - "fix_date_order"
Cohesion: 0.36
Nodes (6): fix_date_order(), swap_month_day(), test_both_swapped(), test_end_swapped_start_unswapped(), test_genuinely_invalid_date_order(), test_user_exact_case_start_swapped_end_unswapped()

### Community 225 - "test_vishay_assigned_fab.py"
Cohesion: 0.48
Nodes (5): read(), test_directory_sends_assigned_fab_and_supports_unassigned_filter(), test_engineer_schema_reuses_primary_site_id(), test_non_vishay_creation_path_remains_conditional(), test_vishay_creation_requires_server_validated_site()

### Community 226 - "IonCurrentSkillsSummaryView.tsx"
Cohesion: 0.60
Nodes (4): formatDateShort(), IonCurrentSkillsSummaryView(), IonCurrentSkillsSummaryViewProps, IonEngineerSkillSummary

### Community 237 - "get_safe_database_url"
Cohesion: 0.38
Nodes (3): get_safe_database_url(), run_migrations_offline(), run_migrations_online()

### Community 239 - "f1_tenant_settings.py"
Cohesion: 0.17
Nodes (3): upgrade(), upgrade(), upgrade()

## Knowledge Gaps
- **1 isolated node(s):** `{ color, normalizePalette, readPalette, GLSL_LIB }`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1523 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **94 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `User` to `auth_service.py`, `schedules.py`, `routers/missed_schedule.py`, `client_service.py`, `engineer_service.py`, `typing`, `ion_skill_service.py`, `enforce_company_isolation`, `log_audit`, `users.py`, `object_to_dict`, `get_current_engineer_profile`, `get_current_user`, `sites.py`, `engineer_status_change_request_service.py`, `test_staging_database_guard.py`, `skills.py`, `delete_request_service.py`, `routers/leave.py`, `TestPaginationAndPerformance`, `engineers.py`, `resolve_effective_company_id`, `io`, `test_phase5fb_transfer_backend.py`, `delete_requests.py`, `User`, `routers/travel.py`, `routers/reports.py`, `bulk_upload_service.py`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Are the 113 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 113 INFERRED edges - model-reasoned connections that need verification._
- **What connects `{ color, normalizePalette, readPalette, GLSL_LIB }` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.10852713178294573 - nodes in this community are weakly interconnected._
- **Why does `lib()` connect `lib` to `consistency.mjs`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `Engineer` (e.g. with `request_engineer_deletion()` and `generate_engineer_report_summary()`) actually correct?**
  _`Engineer` has 41 INFERRED edges - model-reasoned connections that need verification._
- **Should `auth_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10675990675990676 - nodes in this community are weakly interconnected._