# Graph Report - GFO  (2026-12-14)

## Corpus Check
- 642 files · ~1,361,513 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 100 file(s) not represented in the graph (top: .css 86, (none) 5, .example 3)

## Summary
- 5151 nodes · 16270 edges · 211 communities (135 shown, 76 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 728 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `63317586`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- lucide-react
- VisaPage.tsx
- ClientPortalPage.tsx
- useAuth
- EngineerIonSkillMatrixTab.tsx
- engineer_me.py
- company_theme_service.py
- test_f0_4c_silent_noop.py
- engineers.ts
- client_service.py
- enforce_company_isolation
- bulk_upload
- useCompany
- CompanyContext.tsx
- typing
- ion_skill_service.py
- User
- package.json
- lib
- User
- missed_schedule_service.py
- delete_existing_deployment_diary
- SiteAccessPage.tsx
- delete_request_service.py
- test_engineer_matching.py
- engineer_me.py
- shared.js
- diagram.js
- schedules.py
- inspect_db_metadata.py
- delete_existing_performance
- engineer_site_transfer_service.py
- users.py
- alembic_fresh_rds/env.py
- auth_service.py
- get_weekly_review_summary
- scenes/lib.js
- photos.mjs
- delete_existing_travel
- get
- test_staging_database_guard.py
- enforce_delete_permission
- FreshRdsInfrastructureTests
- compilerOptions
- site_access_service.py
- test_f0_migration.py
- compilerOptions
- index.ts
- TestPaginationAndPerformance
- export_engineer_credentials
- App.tsx
- clamp
- SharePointServiceError
- test_fresh_rds_schema_migrations.py
- .oxlintrc.json
- Settings
- download_report
- tsconfig.json
- vercel.json
- consistency.mjs
- pathlib
- shader
- icons.mjs
- WeeklyReviewPage.tsx
- dotted-globe/effect.js
- build.js
- get_company_operational_alerts
- AST
- dashboard_service.py
- test_f0_2_env_compatibility.py
- _Rows
- get_accessible_site_ids
- start.mjs
- SchedulePage.tsx
- unittest
- test_phase5e_site_access.py
- fx.js
- copy-lint.mjs
- log_audit
- bulk_upload_service.py
- validate_vishay_upload_rows
- get_weekly_review
- sites.py
- photo.js
- gate.mjs
- bake.mjs
- ref_node_fs
- moments.mjs
- test_vishay_schedule_workflow.py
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
- fix_date_order
- motion.js
- norm
- delete_existing_visa
- soft-light-bars/effect.js
- photoGL
- sleep
- create_deployment_diary
- deal.mjs
- test_vishay_engineer_directory.py
- product-render/auto.js
- withLoop
- test_phase5g1_remaining_site_isolation.py
- stage
- mountProduct
- bakeDraw
- line-engraving/effect.js
- layout.js
- alembic/env.py
- block
- product-turntable/object.js
- f0_core_fresh_schema.py
- halftone-screen/effect.js
- ruled-grounds/effect.js
- 0001_add_engineer_account_fields.py
- init
- gradient-mesh/effect.js
- s
- painterly-landscape/effect.js
- f1_tenant_settings.py
- film-light-leak/effect.js
- god-rays/effect.js
- prism-dispersion/effect.js
- f2_operational.py
- _scenes/auto.js
- f3_audit_requests.py
- aurora-curtains/effect.js
- silk-folds/effect.js
- print-globe/object.js
- _print-core/auto.js
- datetime
- f6_engineer_site_transfer.py
- picture-develops/moment.js
- photo-chapters/moment.js
- chat/fragment.js
- word-highlight/moment.js
- { color, normalizePalette, readPalette, GLSL_LIB }

## God Nodes (most connected - your core abstractions)
1. `User` - 218 edges
2. `lib()` - 148 edges
3. `Engineer` - 145 edges
4. `Company` - 125 edges
5. `enforce_company_isolation()` - 97 edges
6. `useCompany()` - 92 edges
7. `react` - 92 edges
8. `useAuth()` - 86 edges
9. `Schedule` - 77 edges
10. `Button()` - 77 edges

## Surprising Connections (you probably didn't know these)
- `test_deployment_diary_flow()` --uses--> `Company`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/company.py
- `test_deployment_diary_flow()` --uses--> `Engineer`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/engineer.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryUpdate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_company_theme_api()` --uses--> `User`  [INFERRED]
  scratch/test_company_theme.py → backend/app/models/user.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (211 total, 76 thin omitted)

### Community 0 - "lucide-react"
Cohesion: 0.09
Nodes (58): clsx, lucide-react, tailwind-merge, EmptyState(), EmptyStateProps, GlobalSearch(), GlobalSearchProps, TableSkeleton() (+50 more)

### Community 1 - "VisaPage.tsx"
Cohesion: 0.24
Nodes (16): useDeleteVisa(), useExpiringVisas(), useRenewVisa(), useUpdateVisaCommentStatus(), useVisaDetail(), PaginatedResponse, createVisaRecord(), deleteVisaRecord() (+8 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.07
Nodes (51): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+43 more)

### Community 3 - "useAuth"
Cohesion: 0.07
Nodes (64): ErrorState(), ErrorStateProps, CardSkeleton(), LoadingSkeletonProps, NotificationToastContainer(), DeploymentDiarySection(), DeploymentDiarySectionProps, useAuth() (+56 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.09
Nodes (59): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), formatDateShort(), AssessmentDraft, IonAddEditExperienceModal(), IonAddEditExperienceModalProps (+51 more)

### Community 5 - "engineer_me.py"
Cohesion: 0.04
Nodes (44): generate_engineer_report_summary(), parse_uuid_safe(), EngineerResponse, LeaveCreate, LeaveResponse, LeaveUpdate, PerformanceResponse, AssignedEngineerSummary (+36 more)

### Community 6 - "company_theme_service.py"
Cohesion: 0.10
Nodes (16): CompanyThemeSettings, create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), CompanyCreate, CompanyResponse, CompanyUpdate (+8 more)

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "engineers.ts"
Cohesion: 0.08
Nodes (41): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, EngineerIonSkillMatrixTabProps, useApproveEngineerDeletionRequest() (+33 more)

### Community 9 - "client_service.py"
Cohesion: 0.08
Nodes (41): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+33 more)

### Community 10 - "enforce_company_isolation"
Cohesion: 0.08
Nodes (28): EngineerStatusChangeRequest, get_dashboard(), approve_delete_request(), list_delete_requests(), reject_delete_request(), approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request() (+20 more)

### Community 11 - "bulk_upload"
Cohesion: 0.14
Nodes (12): bulk_upload(), clean_val(), map_engineer_header(), norm_date(), norm_str(), norm_uuid(), normalize_header(), parse_boolean() (+4 more)

### Community 12 - "useCompany"
Cohesion: 0.04
Nodes (70): @tanstack/react-query, ClientWorldMapProps, EngineerPhotoUploadModalProps, StatCard(), StatCardProps, getPathBounds(), WorldMapDistribution(), WorldMapDistributionProps (+62 more)

### Community 13 - "CompanyContext.tsx"
Cohesion: 0.12
Nodes (28): applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_IDENTIFIER_THEME_MAP, COMPANY_THEMES, CompanyTheme, CompanyThemeLookup (+20 more)

### Community 14 - "typing"
Cohesion: 0.09
Nodes (22): get_db(), global_exception_handler(), CompanySite, UserSiteAccess, check_settings_admin(), CompanyThemeResponse, Config, CompanyThemeUpdate (+14 more)

### Community 15 - "ion_skill_service.py"
Cohesion: 0.07
Nodes (38): IonSkillAssessment, IonSkillExperience, IonSkillTool, create_ion_experience(), delete_ion_assessment(), delete_ion_experience(), get_company_ion_skills_summary(), get_engineer_current_skills() (+30 more)

### Community 16 - "User"
Cohesion: 0.09
Nodes (51): Company, Engineer, User, refresh(), test_engineer_deletion_requests_flow(), create_access_token(), decode_access_token(), get_password_hash() (+43 more)

### Community 17 - "package.json"
Cohesion: 0.06
Nodes (42): allowScripts, esbuild@0.25.12, dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1 (+34 more)

### Community 18 - "lib"
Cohesion: 0.06
Nodes (135): lib(), add(), arrive(), audit(), backdrop(), barRoot(), beneath(), bordered() (+127 more)

### Community 19 - "User"
Cohesion: 0.08
Nodes (26): migrate_multitenant(), UserCompany, batch_provision_and_export_credentials(), generate_temporary_password(), verify_password(), create_user_account(), generate_unique_username(), normalize_name_for_username() (+18 more)

### Community 20 - "missed_schedule_service.py"
Cohesion: 0.14
Nodes (10): MissedScheduleCreate, MissedScheduleResponse, MissedScheduleUpdate, apply_vishay_schedule_site_scope(), create_missed_schedule(), delete_missed_schedule(), get_engineer_missed_schedules(), get_missed_schedules_paginated() (+2 more)

### Community 21 - "delete_existing_deployment_diary"
Cohesion: 0.16
Nodes (5): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary()

### Community 22 - "SiteAccessPage.tsx"
Cohesion: 0.14
Nodes (22): SearchableMultiSelect(), SearchableMultiSelectOption, SearchableMultiSelectProps, isVishayCompany(), SiteContext, SiteContextValue, SiteProvider(), ADMIN_ROLES (+14 more)

### Community 23 - "delete_request_service.py"
Cohesion: 0.13
Nodes (24): DeleteRequest, EngineerDeletionRequest, create_delete_request(), request_engineer_deletion(), DeleteRequestCreate, DeleteRequestResponse, Config, DeleteRequestReview (+16 more)

### Community 24 - "test_engineer_matching.py"
Cohesion: 0.13
Nodes (14): EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy(), test_match_engineers_service_tenant_isolation_and_overlap() (+6 more)

### Community 25 - "engineer_me.py"
Cohesion: 0.06
Nodes (23): ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves(), get_my_next_schedule() (+15 more)

### Community 26 - "shared.js"
Cohesion: 0.06
Nodes (93): init(), PARAMS, init(), PARAMS, DATA, FULL, init(), MONTHS (+85 more)

### Community 27 - "diagram.js"
Cohesion: 0.05
Nodes (46): api, auto(), axesOf(), CAPS, clamp(), cleanName(), Diagram, ease() (+38 more)

### Community 28 - "schedules.py"
Cohesion: 0.10
Nodes (20): create_new_performance(), create_schedule_missed_schedule(), create_schedule_performance(), create_schedule_travel(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance() (+12 more)

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.05
Nodes (49): main(), _module_level_nodes(), visit(), _terminal_name(), _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints() (+41 more)

### Community 30 - "delete_existing_performance"
Cohesion: 0.13
Nodes (8): delete_existing_performance(), read_performances(), update_existing_performance(), delete_performance(), get_engineer_performance(), get_performance_paginated(), get_schedule_performance(), update_performance()

### Community 31 - "engineer_site_transfer_service.py"
Cohesion: 0.10
Nodes (34): EngineerSiteTransferRequest, approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), list_transfer_requests(), reject_transfer_request(), EngineerSiteTransferRequestCreate (+26 more)

### Community 32 - "users.py"
Cohesion: 0.13
Nodes (20): get_accessible_companies(), get_me(), login(), logout(), check_global_admin(), create_new_user(), delete_user_account(), get_all_users() (+12 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.07
Nodes (33): _all_script_revisions(), _catalog_inventory(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), _normalize_attnums() (+25 more)

### Community 34 - "auth_service.py"
Cohesion: 0.08
Nodes (43): complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa(), delete_existing_engineer(), get_engineer_photo() (+35 more)

### Community 35 - "get_weekly_review_summary"
Cohesion: 0.07
Nodes (17): get_tier_progression_tasks(), review_tier_progression_task(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, MissingFeedbackItem, OverdueActionItem (+9 more)

### Community 36 - "scenes/lib.js"
Cohesion: 0.08
Nodes (49): destroy(), cloudCanvas(), mount(), mount(), mount(), mount(), mount(), mount() (+41 more)

### Community 37 - "photos.mjs"
Cohesion: 0.06
Nodes (69): ALIAS, argv, byId, cmdPath(), craftFits(), craftOf(), CRAFTS, credit() (+61 more)

### Community 38 - "delete_existing_travel"
Cohesion: 0.10
Nodes (11): delete_existing_travel(), read_travel_arrangements(), update_existing_travel(), TravelCreate, TravelUpdate, create_travel(), delete_travel(), get_engineer_travel() (+3 more)

### Community 39 - "get"
Cohesion: 0.17
Nodes (11): read_root(), get_db_health(), get_health(), change_site_access(), create_site_access(), list_eligible_site_access_users(), list_my_sites(), list_site_access() (+3 more)

### Community 40 - "test_staging_database_guard.py"
Cohesion: 0.25
Nodes (15): verify_local_staging_database(), create_mock_session(), test_batch_provision_service_rejects_supabase_unconditionally(), test_export_endpoint_rejects_supabase_database_via_client(), test_guard_allows_valid_local_staging_ipv6(), test_guard_allows_valid_local_staging_localhost(), test_guard_allows_valid_local_staging_socket(), test_guard_rejects_arbitrary_remote_host() (+7 more)

### Community 41 - "enforce_delete_permission"
Cohesion: 0.13
Nodes (7): delete_existing_leave(), read_leaves(), update_existing_leave(), delete_existing_skill(), read_skills(), update_existing_skill(), enforce_delete_permission()

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.09
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "site_access_service.py"
Cohesion: 0.37
Nodes (9): _authorized_admin_for_site(), get_site_capabilities(), grant_site_access(), list_accessible_sites(), list_eligible_site_access_users(), list_site_access(), revoke_site_access(), _site_access_scope() (+1 more)

### Community 46 - "test_f0_migration.py"
Cohesion: 0.32
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "index.ts"
Cohesion: 0.05
Nodes (83): AddPerformanceModal(), EngineerPhotoUploadModal(), SearchableDropdown(), SearchableDropdownOption, SearchableDropdownProps, EngineerIndividualReportView(), useCreateLeave(), useDeleteLeave() (+75 more)

### Community 50 - "export_engineer_credentials"
Cohesion: 0.15
Nodes (7): check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user()

### Community 51 - "App.tsx"
Cohesion: 0.06
Nodes (54): framer-motion, react, react-router-dom, App(), queryClient, ClientHeaderProps, ErrorBoundary, Props (+46 more)

### Community 53 - "clamp"
Cohesion: 0.19
Nodes (20): clamp(), cssHex(), filmicInv(), filmicJs(), fromOklab(), gam22(), groundPalette(), hexRgb() (+12 more)

### Community 56 - "test_fresh_rds_schema_migrations.py"
Cohesion: 0.33
Nodes (5): _calls(), _columns_and_fks(), _files_by_tree(), FreshRdsSchemaMigrationTests, _literal()

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 61 - "download_report"
Cohesion: 0.18
Nodes (10): get_company_theme(), update_company_theme(), download_report(), get_upload_detail(), get_upload_history(), register_report_ownership(), _report_metadata_path(), report_setup() (+2 more)

### Community 67 - "consistency.mjs"
Cohesion: 0.03
Nodes (62): argv, asJson, AUDIENCE, BANNED, BUSY_EDGE, BUSY_RNG, CATEGORY, CHECKS (+54 more)

### Community 68 - "pathlib"
Cohesion: 0.16
Nodes (3): B4B073DeletionWorkflowTests, _function_source(), _read()

### Community 69 - "shader"
Cohesion: 0.06
Nodes (56): mount(), params, tones(), uniforms(), mount(), params, tones(), uniforms() (+48 more)

### Community 70 - "icons.mjs"
Cohesion: 0.08
Nodes (54): ALIAS, argv, CACHE, checkCmd(), clean(), colours(), contentBox(), fetchCached() (+46 more)

### Community 71 - "WeeklyReviewPage.tsx"
Cohesion: 0.26
Nodes (13): useReviewTierProgression(), useTierProgressionTasks(), useWeeklyReview(), WeeklyReviewPage(), getTierProgressionTasks(), isValidUUID(), mapReviewTask(), reviewTierProgressionTask() (+5 more)

### Community 72 - "dotted-globe/effect.js"
Cohesion: 0.08
Nodes (55): CITIES, earthSampler(), easeInOut(), easeOut(), fib(), hueIn(), LAKES, LAND (+47 more)

### Community 73 - "build.js"
Cohesion: 0.08
Nodes (50): add(), AXES, axisAngle(), axisOf(), build(), BUILTIN, checkSpec(), colorOf() (+42 more)

### Community 74 - "get_company_operational_alerts"
Cohesion: 0.09
Nodes (26): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report() (+18 more)

### Community 75 - "AST"
Cohesion: 0.15
Nodes (8): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read(), EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 77 - "dashboard_service.py"
Cohesion: 0.09
Nodes (19): run_migration(), CompanySettings, get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id(), update_settings(), CompanySettingsResponse, CompanySettingsUpdateRequest (+11 more)

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.21
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 86 - "get_accessible_site_ids"
Cohesion: 0.24
Nodes (6): _FakeDb, _ScalarResult, test_client_and_viewer_are_read_only_company_wide_for_vishay(), test_explicit_access_requires_active_write_row_for_write_scope(), test_manager_gets_all_active_vishay_sites_without_site_rows(), _user()

### Community 87 - "start.mjs"
Cohesion: 0.05
Nodes (45): ALIAS, allTypes, args, axisOrder(), axisVal(), block(), buttonInk(), dealTypes() (+37 more)

### Community 88 - "SchedulePage.tsx"
Cohesion: 0.11
Nodes (42): AddPerformanceModalProps, ScheduleCommentsCard(), ScheduleCommentsCardProps, useSite(), useCreateMissedSchedule(), useDeleteMissedSchedule(), useMissedSchedules(), useUpdateMissedSchedule() (+34 more)

### Community 93 - "test_phase5e_site_access.py"
Cohesion: 0.18
Nodes (6): test_client_and_viewer_cannot_inspect_assignments(), test_eligible_user_query_requires_active_vishay_association(), test_listing_is_server_scoped_and_returns_assignment_details(), test_site_access_scope_allows_manager_and_explicit_operations_roles(), test_site_access_scope_rejects_site_outside_authorized_scope(), user()

### Community 95 - "fx.js"
Cohesion: 0.07
Nodes (45): BASE_UNIFORMS, CALM_SPOTS, clamp(), compose(), cssToHex(), DEFAULT_PALETTE, enforceBudget(), FOCAL (+37 more)

### Community 96 - "copy-lint.mjs"
Cohesion: 0.07
Nodes (47): APART, args, attrOf(), BLOCK, brandsOf(), CAST, CAST_CO, clip() (+39 more)

### Community 98 - "log_audit"
Cohesion: 0.10
Nodes (14): delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule(), EngineerCreate, EngineerUpdate, validate_email_val(), validate_phone_val(), log_audit() (+6 more)

### Community 103 - "bulk_upload_service.py"
Cohesion: 0.38
Nodes (8): BulkUpload, BulkUploadResponse, create_bulk_upload(), get_bulk_upload_by_id(), get_bulk_uploads_history(), get_bulk_uploads_history_paginated(), map_to_response(), update_bulk_upload()

### Community 104 - "validate_vishay_upload_rows"
Cohesion: 0.29
Nodes (8): validate_vishay_upload_rows(), FakeDb, test_cross_company_and_invalid_schedule_references_are_rejected(), test_inactive_site_reference_is_rejected(), test_two_authorized_sites_are_allowed(), test_unauthorized_engineer_and_site_references_are_rejected(), test_valid_single_site_upload_preflight(), workbook_bytes()

### Community 111 - "sites.py"
Cohesion: 0.44
Nodes (8): CompanySiteResponse, EligibleSiteAccessUser, FabWaferCapabilityResponse, SiteAccessListItem, SiteAccessListResponse, UserSiteAccessCreate, UserSiteAccessResponse, UserSiteAccessUpdate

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

### Community 117 - "test_vishay_schedule_workflow.py"
Cohesion: 0.22
Nodes (3): _CapturingDb, _EmptyRows, test_schedule_listing_applies_site_filter_before_pagination()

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

### Community 138 - "fix_date_order"
Cohesion: 0.31
Nodes (6): fix_date_order(), swap_month_day(), test_both_swapped(), test_end_swapped_start_unswapped(), test_genuinely_invalid_date_order(), test_user_exact_case_start_swapped_end_unswapped()

### Community 139 - "motion.js"
Cohesion: 0.19
Nodes (19): boxOf(), counts(), enter(), enterSteps(), fontsIn(), hostOf(), init(), jump() (+11 more)

### Community 140 - "norm"
Cohesion: 0.15
Nodes (18): addressMod, areaMod, basicsMod, CDP, copyChecks(), copyTerms(), holds(), holdsAny() (+10 more)

### Community 141 - "delete_existing_visa"
Cohesion: 0.29
Nodes (3): delete_existing_visa(), read_visas(), update_existing_visa()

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

### Community 147 - "deal.mjs"
Cohesion: 0.15
Nodes (16): args, darkIds(), dealOnce(), draw(), fits(), HAS, here, hero (+8 more)

### Community 148 - "test_vishay_engineer_directory.py"
Cohesion: 0.22
Nodes (6): get_engineers_paginated(), _CapturingDb, _EmptyResult, _query(), test_company_wide_vishay_directory_includes_unassigned_engineers(), test_site_scoped_vishay_directory_does_not_expand_to_unassigned_engineers()

### Community 150 - "product-render/auto.js"
Cohesion: 0.19
Nodes (15): apply(), ATTRS, cache, claimed, json(), mountAll(), optsOf(), placeOf() (+7 more)

### Community 151 - "withLoop"
Cohesion: 0.20
Nodes (10): init(), init(), DATA, init(), PREV, isStill(), withLoop(), init() (+2 more)

### Community 152 - "test_phase5g1_remaining_site_isolation.py"
Cohesion: 0.48
Nodes (5): read(), test_admin_restrictions_remain_explicit(), test_engineer_and_schedule_record_guards_cover_remaining_detail_mutations(), test_remaining_list_and_aggregate_layers_use_site_scope(), test_sensitive_router_paths_resolve_authoritative_scope_or_write_guard()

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

### Community 158 - "layout.js"
Cohesion: 0.37
Nodes (12): collage(), film(), init(), letters(), liveWord(), lockLines(), other(), phone() (+4 more)

### Community 159 - "alembic/env.py"
Cohesion: 0.47
Nodes (3): get_safe_database_url(), run_migrations_offline(), run_migrations_online()

### Community 160 - "block"
Cohesion: 0.15
Nodes (20): activeIn(), allow(), applyWaivers(), below(), block(), dotOf(), errorReason(), findProject() (+12 more)

### Community 161 - "product-turntable/object.js"
Cohesion: 0.21
Nodes (11): CAM, cross(), dot(), fitCamera(), FORMS, LABELS, NAMES, norm() (+3 more)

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

### Community 179 - "aurora-curtains/effect.js"
Cohesion: 0.52
Nodes (6): at(), L(), mount(), params, tones(), uniforms()

### Community 180 - "silk-folds/effect.js"
Cohesion: 0.52
Nodes (6): cool(), mount(), params, sheenTurn(), tones(), uniforms()

### Community 183 - "_print-core/auto.js"
Cohesion: 0.47
Nodes (5): claimed, json(), mountAll(), placeOf(), prints

### Community 184 - "datetime"
Cohesion: 0.11
Nodes (19): upgrade(), Base, run_migrations(), AuditLog, DeploymentDiary, FabWaferCapability, Leave, MissedSchedule (+11 more)

## Knowledge Gaps
- **1 isolated node(s):** `{ color, normalizePalette, readPalette, GLSL_LIB }`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1468 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **76 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `lib()` connect `lib` to `consistency.mjs`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 113 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 113 INFERRED edges - model-reasoned connections that need verification._
- **What connects `{ color, normalizePalette, readPalette, GLSL_LIB }` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `lucide-react` be split into smaller, more focused modules?**
  _Cohesion score 0.09320987654320988 - nodes in this community are weakly interconnected._
- **Why does `User` connect `User` to `engineer_me.py`, `company_theme_service.py`, `client_service.py`, `enforce_company_isolation`, `typing`, `ion_skill_service.py`, `User`, `delete_request_service.py`, `engineer_me.py`, `schedules.py`, `engineer_site_transfer_service.py`, `users.py`, `auth_service.py`, `test_staging_database_guard.py`, `site_access_service.py`, `TestPaginationAndPerformance`, `export_engineer_credentials`, `datetime`, `get_company_operational_alerts`, `dashboard_service.py`, `test_engineer_search_advanced.py`, `bulk_upload_service.py`, `sites.py`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 51 inferred relationships involving `lib()` (e.g. with `arrive()` and `audit()`) actually correct?**
  _`lib()` has 51 INFERRED edges - model-reasoned connections that need verification._
- **Should `ClientPortalPage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.06682692307692308 - nodes in this community are weakly interconnected._