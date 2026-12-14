# Graph Report - GFO  (2026-12-14)

## Corpus Check
- 642 files · ~1,361,525 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 100 file(s) not represented in the graph (top: .css 86, (none) 5, .example 3)

## Summary
- 5151 nodes · 16270 edges · 224 communities (149 shown, 75 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 728 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `63317586`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- lucide-react
- get_engineer_and_verify
- ClientPortalPage.tsx
- useAuth
- EngineerIonSkillMatrixTab.tsx
- typing
- company_theme_service.py
- test_f0_4c_silent_noop.py
- engineers.ts
- client_service.py
- enforce_company_isolation
- bulk_upload
- useCompany
- AuthContext.tsx
- get_company_theme
- ion_skill_service.py
- schedule_service.py
- package.json
- lib
- User
- missed_schedule_service.py
- test_phase5fb_transfer_backend.py
- SiteAccessPage.tsx
- inspect_db_metadata.py
- test_engineer_matching.py
- engineer_me.py
- shared.js
- diagram.js
- schedules.py
- test_inspect_db_metadata.py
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
- delete_existing_skill
- FreshRdsInfrastructureTests
- compilerOptions
- site_access_service.py
- test_f0_migration.py
- compilerOptions
- useVisa.ts
- TestPaginationAndPerformance
- inspect_database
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
- index.ts
- dotted-globe/effect.js
- build.js
- get_vishay_company_ids
- AST
- dashboard_service.py
- test_f0_2_env_compatibility.py
- _Rows
- get_accessible_site_ids
- start.mjs
- useSchedule.ts
- unittest
- test_phase5e_site_access.py
- fx.js
- copy-lint.mjs
- engineer_service.py
- bulk_upload_service.py
- validate_vishay_upload_rows
- enforce_company_isolation
- make-posters.mjs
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
- test_phase5a_orm_alignment.py
- film-light-leak/effect.js
- god-rays/effect.js
- prism-dispersion/effect.js
- get_company_operational_alerts
- _scenes/auto.js
- DeploymentDiarySection.tsx
- aurora-curtains/effect.js
- silk-folds/effect.js
- print-globe/object.js
- _print-core/auto.js
- Engineer
- engineer_site_transfer_requests.py
- picture-develops/moment.js
- useSkills.ts
- pick.js
- get_dashboard_metrics
- die
- photo-chapters/moment.js
- chat/fragment.js
- word-highlight/moment.js
- { color, normalizePalette, readPalette, GLSL_LIB }
- re
- delete_existing_missed_schedule
- ast
- check_startup_side_effects.py
- schemas/weekly_review.py
- delete_existing_leave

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
- `test_company_theme_api()` --uses--> `User`  [INFERRED]
  scratch/test_company_theme.py → backend/app/models/user.py
- `test_api_endpoints()` --uses--> `User`  [INFERRED]
  scratch/test_deployment_diary_api.py → backend/app/models/user.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (224 total, 75 thin omitted)

### Community 0 - "lucide-react"
Cohesion: 0.09
Nodes (82): clsx, tailwind-merge, AddPerformanceModal(), AddPerformanceModalProps, EngineerPhotoUploadModal(), ErrorState(), GlobalSearch(), GlobalSearchProps (+74 more)

### Community 1 - "get_engineer_and_verify"
Cohesion: 0.20
Nodes (21): read_engineer_schedules(), read_engineers(), read_schedules(), enforce_engineer_self_service(), enforce_record_site_access(), get_accessible_site_ids(), get_engineer_and_verify(), get_leave_and_verify() (+13 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.06
Nodes (53): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+45 more)

### Community 3 - "useAuth"
Cohesion: 0.07
Nodes (62): applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_IDENTIFIER_THEME_MAP, COMPANY_THEMES, CompanyTheme, CompanyThemeLookup (+54 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.09
Nodes (58): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), formatDateShort(), AssessmentDraft, IonAddEditExperienceModal(), IonAddEditExperienceModalProps (+50 more)

### Community 5 - "typing"
Cohesion: 0.04
Nodes (63): get_db(), global_exception_handler(), generate_engineer_report_summary(), update_my_skill(), update_existing_leave(), CompanyResponse, DeleteRequestCreate, DeleteRequestResponse (+55 more)

### Community 6 - "company_theme_service.py"
Cohesion: 0.09
Nodes (18): CompanyThemeSettings, create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), CompanyCreate, CompanyUpdate, CompanyThemeResponse (+10 more)

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "engineers.ts"
Cohesion: 0.08
Nodes (44): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, SearchableMultiSelect(), SearchableMultiSelectOption (+36 more)

### Community 9 - "client_service.py"
Cohesion: 0.08
Nodes (41): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+33 more)

### Community 10 - "enforce_company_isolation"
Cohesion: 0.08
Nodes (38): DeleteRequest, EngineerDeletionRequest, EngineerStatusChangeRequest, User, approve_delete_request(), create_delete_request(), reject_delete_request(), approve_deletion_request() (+30 more)

### Community 11 - "bulk_upload"
Cohesion: 0.14
Nodes (12): bulk_upload(), clean_val(), map_engineer_header(), norm_date(), norm_str(), norm_uuid(), normalize_header(), parse_boolean() (+4 more)

### Community 12 - "useCompany"
Cohesion: 0.05
Nodes (61): dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1, react-dom@^18.3.1, react-router-dom@^7.3.0 (+53 more)

### Community 13 - "AuthContext.tsx"
Cohesion: 0.11
Nodes (30): PREDEFINED_THEMES, AuthContext, AuthContextType, AuthProvider(), PRESET_COMPANIES, UserContext, UserContextType, MainAdminPage() (+22 more)

### Community 14 - "get_company_theme"
Cohesion: 0.22
Nodes (4): get_company_theme(), update_company_theme(), get_db_health(), build_company_theme_response()

### Community 15 - "ion_skill_service.py"
Cohesion: 0.07
Nodes (38): IonSkillAssessment, IonSkillExperience, IonSkillTool, list_delete_requests(), create_ion_experience(), delete_ion_assessment(), delete_ion_experience(), get_company_ion_skills_summary() (+30 more)

### Community 16 - "schedule_service.py"
Cohesion: 0.14
Nodes (11): ScheduleCreate, ScheduleUpdate, complete_engineer_training_workflow(), validate_schedule_readiness_and_mobility(), create_schedule(), delete_schedule(), get_engineer_schedules(), get_schedule_readiness() (+3 more)

### Community 17 - "package.json"
Cohesion: 0.09
Nodes (29): allowScripts, esbuild@0.25.12, devDependencies, autoprefixer@^10.4.20, postcss@^8.5.3, tailwindcss@^3.4.17, @types/node@^22.13.10, @types/react@^18.3.18 (+21 more)

### Community 18 - "lib"
Cohesion: 0.06
Nodes (135): lib(), add(), arrive(), audit(), backdrop(), barRoot(), beneath(), bordered() (+127 more)

### Community 19 - "User"
Cohesion: 0.05
Nodes (34): check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user(), create_user_admin() (+26 more)

### Community 20 - "missed_schedule_service.py"
Cohesion: 0.17
Nodes (8): MissedScheduleCreate, MissedScheduleUpdate, create_missed_schedule(), delete_missed_schedule(), get_engineer_missed_schedules(), get_missed_schedules_paginated(), get_schedule_missed_schedules(), update_missed_schedule()

### Community 21 - "test_phase5fb_transfer_backend.py"
Cohesion: 0.13
Nodes (11): EngineerSiteTransferRequestCreate, _CreateDb, _fixture(), _Scalar, test_request_creation_leaves_primary_site_unchanged(), test_request_creation_rejects_duplicate_pending(), test_self_approval_is_rejected(), execute() (+3 more)

### Community 22 - "SiteAccessPage.tsx"
Cohesion: 0.19
Nodes (18): isVishayCompany(), SiteContext, SiteContextValue, SiteProvider(), ADMIN_ROLES, responseStatus(), SiteAccessPage(), CompanySite (+10 more)

### Community 23 - "inspect_db_metadata.py"
Cohesion: 0.16
Nodes (13): InspectorConfig, InspectorError, _json_default(), load_config(), main(), _normalize_ip(), _optional_env(), quote_fixed_identifier() (+5 more)

### Community 24 - "test_engineer_matching.py"
Cohesion: 0.15
Nodes (14): EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy(), test_match_engineers_service_tenant_isolation_and_overlap() (+6 more)

### Community 25 - "engineer_me.py"
Cohesion: 0.06
Nodes (21): ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves(), get_my_next_schedule() (+13 more)

### Community 26 - "shared.js"
Cohesion: 0.06
Nodes (93): init(), PARAMS, init(), PARAMS, DATA, FULL, init(), MONTHS (+85 more)

### Community 27 - "diagram.js"
Cohesion: 0.05
Nodes (46): api, auto(), axesOf(), CAPS, clamp(), cleanName(), Diagram, ease() (+38 more)

### Community 28 - "schedules.py"
Cohesion: 0.14
Nodes (11): create_schedule_missed_schedule(), create_schedule_performance(), create_schedule_travel(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness() (+3 more)

### Community 29 - "test_inspect_db_metadata.py"
Cohesion: 0.12
Nodes (15): config(), FakeConnection, FakeCursor, no_real_connection(), set_required_environment(), test_database_identity_mismatch_stops_before_metadata(), test_driver_exception_and_url_are_not_printed(), test_json_contains_approved_top_level_sections() (+7 more)

### Community 30 - "delete_existing_performance"
Cohesion: 0.13
Nodes (9): create_new_performance(), delete_existing_performance(), read_performances(), update_existing_performance(), create_performance(), delete_performance(), get_engineer_performance(), get_schedule_performance() (+1 more)

### Community 31 - "engineer_site_transfer_service.py"
Cohesion: 0.31
Nodes (17): EngineerSiteTransferRequest, EngineerSiteTransferRequestResponse, approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), _in_scope(), _is_vishay() (+9 more)

### Community 32 - "users.py"
Cohesion: 0.09
Nodes (27): get_accessible_companies(), get_me(), login(), logout(), refresh(), check_global_admin(), create_new_user(), delete_user_account() (+19 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.07
Nodes (33): _all_script_revisions(), _catalog_inventory(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), _normalize_attnums() (+25 more)

### Community 34 - "auth_service.py"
Cohesion: 0.09
Nodes (21): complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa(), delete_existing_engineer(), get_engineer_photo() (+13 more)

### Community 35 - "get_weekly_review_summary"
Cohesion: 0.08
Nodes (13): get_tier_progression_tasks(), review_tier_progression_task(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, evaluate_engineer_tier_progression(), generate_tier_progression_tasks() (+5 more)

### Community 36 - "scenes/lib.js"
Cohesion: 0.08
Nodes (49): destroy(), cloudCanvas(), mount(), mount(), mount(), mount(), mount(), mount() (+41 more)

### Community 37 - "photos.mjs"
Cohesion: 0.06
Nodes (69): ALIAS, argv, byId, cmdPath(), craftFits(), craftOf(), CRAFTS, credit() (+61 more)

### Community 38 - "delete_existing_travel"
Cohesion: 0.14
Nodes (7): delete_existing_travel(), read_travel_arrangements(), update_existing_travel(), delete_travel(), get_engineer_travel(), get_schedule_travel(), update_travel()

### Community 39 - "get"
Cohesion: 0.17
Nodes (18): read_root(), get_health(), change_site_access(), create_site_access(), list_eligible_site_access_users(), list_my_sites(), list_site_access(), list_site_capabilities() (+10 more)

### Community 40 - "test_staging_database_guard.py"
Cohesion: 0.27
Nodes (15): verify_local_staging_database(), create_mock_session(), test_batch_provision_service_rejects_supabase_unconditionally(), test_export_endpoint_rejects_supabase_database_via_client(), test_guard_allows_valid_local_staging_ipv6(), test_guard_allows_valid_local_staging_localhost(), test_guard_allows_valid_local_staging_socket(), test_guard_rejects_arbitrary_remote_host() (+7 more)

### Community 41 - "delete_existing_skill"
Cohesion: 0.29
Nodes (3): delete_existing_skill(), read_skills(), update_existing_skill()

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.09
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "site_access_service.py"
Cohesion: 0.30
Nodes (12): is_fab_manager(), is_ops_executive(), _authorized_admin_for_site(), get_site_capabilities(), grant_site_access(), list_accessible_sites(), list_eligible_site_access_users(), list_site_access() (+4 more)

### Community 46 - "test_f0_migration.py"
Cohesion: 0.32
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "useVisa.ts"
Cohesion: 0.07
Nodes (55): useLeaveDetail(), usePerformanceDetail(), useTravelDetail(), useExpiringVisas(), useProgressiveVisa(), useRenewVisa(), useUpdateVisaCommentStatus(), useVisaDetail() (+47 more)

### Community 50 - "inspect_database"
Cohesion: 0.24
Nodes (15): _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints(), _collect_indexes(), _collect_presence(), _collect_tables_and_columns(), _column_present() (+7 more)

### Community 51 - "App.tsx"
Cohesion: 0.06
Nodes (61): framer-motion, lucide-react, react, react-router-dom, App(), queryClient, EmptyState(), EmptyStateProps (+53 more)

### Community 53 - "clamp"
Cohesion: 0.19
Nodes (20): clamp(), cssHex(), filmicInv(), filmicJs(), fromOklab(), gam22(), groundPalette(), hexRgb() (+12 more)

### Community 56 - "test_fresh_rds_schema_migrations.py"
Cohesion: 0.30
Nodes (5): _calls(), _columns_and_fks(), _files_by_tree(), FreshRdsSchemaMigrationTests, _literal()

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 61 - "download_report"
Cohesion: 0.36
Nodes (6): download_report(), register_report_ownership(), _report_metadata_path(), report_setup(), test_authorized_report_download_and_owner_enforcement(), test_report_site_scope_tampering_and_expiry_are_rejected()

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

### Community 71 - "index.ts"
Cohesion: 0.06
Nodes (50): FileUpload(), EngineerIndividualReportViewProps, useReviewTierProgression(), useTierProgressionTasks(), useUploadHistory(), useUploadHistoryById(), useWeeklyReview(), getStatusBadgeColor() (+42 more)

### Community 72 - "dotted-globe/effect.js"
Cohesion: 0.08
Nodes (55): CITIES, earthSampler(), easeInOut(), easeOut(), fib(), hueIn(), LAKES, LAND (+47 more)

### Community 73 - "build.js"
Cohesion: 0.08
Nodes (50): add(), AXES, axisAngle(), axisOf(), build(), BUILTIN, checkSpec(), colorOf() (+42 more)

### Community 74 - "get_vishay_company_ids"
Cohesion: 0.21
Nodes (14): CategoryReportResponse, DistributionMetric, ReportsSummaryResponse, get_vishay_company_ids(), apply_comp_filter(), apply_site_filter(), export_report_csv(), get_category_report() (+6 more)

### Community 75 - "AST"
Cohesion: 0.24
Nodes (5): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read()

### Community 77 - "dashboard_service.py"
Cohesion: 0.14
Nodes (10): check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id(), update_settings(), CompanySettingsResponse, CompanySettingsUpdateRequest, get_or_create_company_settings() (+2 more)

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.21
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 86 - "get_accessible_site_ids"
Cohesion: 0.27
Nodes (6): _FakeDb, _ScalarResult, test_client_and_viewer_are_read_only_company_wide_for_vishay(), test_explicit_access_requires_active_write_row_for_write_scope(), test_manager_gets_all_active_vishay_sites_without_site_rows(), _user()

### Community 87 - "start.mjs"
Cohesion: 0.05
Nodes (45): ALIAS, allTypes, args, axisOrder(), axisVal(), block(), buttonInk(), dealTypes() (+37 more)

### Community 88 - "useSchedule.ts"
Cohesion: 0.27
Nodes (14): useMarkScheduleCommentAddressed(), useScheduleDetail(), useSchedules, useUpdateScheduleCommentStatus(), createSchedule(), deleteSchedule(), getEngineerSchedules(), getScheduleById() (+6 more)

### Community 93 - "test_phase5e_site_access.py"
Cohesion: 0.18
Nodes (6): test_client_and_viewer_cannot_inspect_assignments(), test_eligible_user_query_requires_active_vishay_association(), test_listing_is_server_scoped_and_returns_assignment_details(), test_site_access_scope_allows_manager_and_explicit_operations_roles(), test_site_access_scope_rejects_site_outside_authorized_scope(), user()

### Community 95 - "fx.js"
Cohesion: 0.07
Nodes (45): BASE_UNIFORMS, CALM_SPOTS, clamp(), compose(), cssToHex(), DEFAULT_PALETTE, enforceBudget(), FOCAL (+37 more)

### Community 96 - "copy-lint.mjs"
Cohesion: 0.07
Nodes (47): APART, args, attrOf(), BLOCK, brandsOf(), CAST, CAST_CO, clip() (+39 more)

### Community 98 - "engineer_service.py"
Cohesion: 0.25
Nodes (11): parse_uuid_safe(), EngineerCreate, EngineerUpdate, create_engineer(), delete_engineer(), _engineer_deletion_blockers(), get_engineer_by_id(), get_engineer_filter_options() (+3 more)

### Community 103 - "bulk_upload_service.py"
Cohesion: 0.32
Nodes (10): BulkUpload, get_upload_detail(), get_upload_history(), BulkUploadResponse, create_bulk_upload(), get_bulk_upload_by_id(), get_bulk_uploads_history(), get_bulk_uploads_history_paginated() (+2 more)

### Community 104 - "validate_vishay_upload_rows"
Cohesion: 0.24
Nodes (8): validate_vishay_upload_rows(), FakeDb, test_cross_company_and_invalid_schedule_references_are_rejected(), test_inactive_site_reference_is_rejected(), test_two_authorized_sites_are_allowed(), test_unauthorized_engineer_and_site_references_are_rejected(), test_valid_single_site_upload_preflight(), workbook_bytes()

### Community 106 - "enforce_company_isolation"
Cohesion: 0.15
Nodes (12): get_dashboard(), read_engineer_filter_options(), check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report(), read_feedback_report() (+4 more)

### Community 111 - "make-posters.mjs"
Cohesion: 0.11
Nodes (14): args, child, guard, here, kill(), MIME, opt(), portFile (+6 more)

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
Cohesion: 0.10
Nodes (26): args, buildIndex(), checkFilters(), commands, ENUMS, FX, gallery(), INDEX (+18 more)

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
Cohesion: 0.09
Nodes (19): args, child, chrome, defaultProfile(), guard, here, { heroes }, kill() (+11 more)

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
Cohesion: 0.26
Nodes (4): delete_existing_visa(), read_visas(), update_existing_visa(), update_visa_comment_status()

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
Cohesion: 0.09
Nodes (12): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), create_deployment_diary(), delete_deployment_diary(), enrich_diary_metadata() (+4 more)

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
Cohesion: 0.38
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

### Community 172 - "test_phase5a_orm_alignment.py"
Cohesion: 0.07
Nodes (5): upgrade(), upgrade(), upgrade(), upgrade(), upgrade()

### Community 173 - "film-light-leak/effect.js"
Cohesion: 0.50
Nodes (7): guard(), isWarm(), mount(), params, pickEdge(), tones(), uniforms()

### Community 174 - "god-rays/effect.js"
Cohesion: 0.50
Nodes (7): aim(), fits(), mount(), params, tones(), uniforms(), warm()

### Community 175 - "prism-dispersion/effect.js"
Cohesion: 0.50
Nodes (7): hd(), layout(), mount(), params, spectrumCentre(), tones(), uniforms()

### Community 176 - "get_company_operational_alerts"
Cohesion: 0.17
Nodes (6): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), get_company_operational_alerts(), get_engineer_operational_alerts(), get_schedule_operational_alerts()

### Community 177 - "_scenes/auto.js"
Cohesion: 0.36
Nodes (7): claimed, IDS, json(), LOOPING, mountAll(), scenes, srcOf()

### Community 178 - "DeploymentDiarySection.tsx"
Cohesion: 0.24
Nodes (14): DeploymentDiarySection(), DeploymentDiarySectionProps, useCreateDeploymentDiary(), useDeleteDeploymentDiary(), useDeploymentDiaries(), useUpdateDeploymentDiary(), createDeploymentDiary(), deleteDeploymentDiary() (+6 more)

### Community 179 - "aurora-curtains/effect.js"
Cohesion: 0.52
Nodes (6): at(), L(), mount(), params, tones(), uniforms()

### Community 180 - "silk-folds/effect.js"
Cohesion: 0.52
Nodes (6): cool(), mount(), params, sheenTurn(), tones(), uniforms()

### Community 183 - "_print-core/auto.js"
Cohesion: 0.47
Nodes (5): claimed, json(), mountAll(), placeOf(), prints

### Community 184 - "Engineer"
Cohesion: 0.08
Nodes (72): Base, run_migration(), migrate_multitenant(), run_migrations(), AuditLog, Company, CompanySettings, CompanySite (+64 more)

### Community 185 - "engineer_site_transfer_requests.py"
Cohesion: 0.38
Nodes (7): approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), list_transfer_requests(), reject_transfer_request(), EngineerSiteTransferRequestReview

### Community 188 - "useSkills.ts"
Cohesion: 0.32
Nodes (12): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useUpdateSkill(), createSkill(), deleteSkill(), getEngineerSkills() (+4 more)

### Community 189 - "pick.js"
Cohesion: 0.28
Nodes (12): clashes(), dealable(), filterEffects(), fitsKind(), kindOf(), KINDS, parseSlot(), pick() (+4 more)

### Community 190 - "get_dashboard_metrics"
Cohesion: 0.31
Nodes (8): ActionChecklistItem, CountryDistributionItem, DashboardMetricsResponse, DeploymentTrendMonth, KPIStats, RecentActivityItem, StatusDistributionItem, get_dashboard_metrics()

### Community 191 - "die"
Cohesion: 0.27
Nodes (9): CDP, die(), findChrome(), inProject(), launch(), perf(), serve(), shot() (+1 more)

### Community 212 - "re"
Cohesion: 0.20
Nodes (4): validate_email_val(), validate_phone_val(), _redact_sql_expression(), test_sql_expression_redaction()

### Community 213 - "delete_existing_missed_schedule"
Cohesion: 0.29
Nodes (3): delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule()

### Community 214 - "ast"
Cohesion: 0.36
Nodes (3): EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 215 - "check_startup_side_effects.py"
Cohesion: 0.31
Nodes (4): main(), _module_level_nodes(), visit(), _terminal_name()

### Community 217 - "schemas/weekly_review.py"
Cohesion: 0.36
Nodes (4): MissingFeedbackItem, OverdueActionItem, WeeklyReviewKPIs, WeeklyReviewResponse

## Knowledge Gaps
- **1 isolated node(s):** `{ color, normalizePalette, readPalette, GLSL_LIB }`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1469 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **75 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `enforce_company_isolation` to `users.py`, `engineer_site_transfer_requests.py`, `typing`, `company_theme_service.py`, `get`, `bulk_upload_service.py`, `client_service.py`, `enforce_company_isolation`, `test_staging_database_guard.py`, `site_access_service.py`, `dashboard_service.py`, `ion_skill_service.py`, `TestPaginationAndPerformance`, `User`, `test_engineer_search_advanced.py`, `Engineer`, `engineer_me.py`, `engineer_site_transfer_service.py`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 113 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 113 INFERRED edges - model-reasoned connections that need verification._
- **What connects `{ color, normalizePalette, readPalette, GLSL_LIB }` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `lucide-react` be split into smaller, more focused modules?**
  _Cohesion score 0.08980582524271845 - nodes in this community are weakly interconnected._
- **Why does `lib()` connect `lib` to `consistency.mjs`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Are the 51 inferred relationships involving `lib()` (e.g. with `arrive()` and `audit()`) actually correct?**
  _`lib()` has 51 INFERRED edges - model-reasoned connections that need verification._
- **Should `ClientPortalPage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.06265984654731457 - nodes in this community are weakly interconnected._