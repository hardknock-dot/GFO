# Graph Report - GFO  (2026-12-21)

## Corpus Check
- 654 files · ~1,407,322 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 100 file(s) not represented in the graph (top: .css 86, (none) 5, .example 3)

## Summary
- 5260 nodes · 16512 edges · 246 communities (143 shown, 103 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 750 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3ab15a5a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- auth_service.py
- types/client.ts
- package.json
- EngineerIonSkillMatrixTab.tsx
- admin_service.py
- deployment_diary_service.py
- test_f0_4c_silent_noop.py
- engineers.ts
- client_service.py
- delete_requests.py
- upload.py
- test_phase5g2_upload_security.py
- CompanyContext.tsx
- settings.py
- ion_skill_service.py
- useAuth
- pydantic
- lib
- test_account_creation_service.py
- inspect_db_metadata.py
- test_phase5e_site_access.py
- SiteAccessPage.tsx
- useCompany
- object_to_dict
- get_current_engineer_profile
- shared.js
- diagram.js
- deal.mjs
- test_inspect_db_metadata.py
- sites.py
- is_main_admin
- test_staging_database_guard.py
- alembic_fresh_rds/env.py
- EngineersPage_20261216161456.tsx
- clamp
- scenes/lib.js
- photos.mjs
- delete_existing_deployment_diary
- InspectorError
- WorldMapDistribution.tsx
- DeploymentDiarySection.tsx
- FreshRdsInfrastructureTests
- compilerOptions
- useVisa.ts
- test_f0_migration.py
- compilerOptions
- index.ts
- TestPaginationAndPerformance
- dashboard_service.py
- react
- useSkills.ts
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
- VishaySkillMatrix
- dotted-globe/effect.js
- build.js
- log_audit
- AST
- useSite
- test_f0_2_env_compatibility.py
- _Rows
- f0_core_fresh_schema.py
- Schedule
- useSchedule.ts
- start.mjs
- unittest
- fx.js
- copy-lint.mjs
- ClientPortalPage
- photo.js
- gate.mjs
- bake.mjs
- ref_node_fs
- moments.mjs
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
- dependencies
- soft-light-bars/effect.js
- photoGL
- sleep
- create_deployment_diary
- test_phase5g1_remaining_site_isolation.py
- get_company_theme
- test_vishay_engineer_directory.py
- pathlib
- product-render/auto.js
- withLoop
- ClientPortalPage.tsx
- stage
- mountProduct
- bakeDraw
- line-engraving/effect.js
- test_vishay_schedule_workflow.py
- layout.js
- bulk_upload_service.py
- block
- product-turntable/object.js
- User
- halftone-screen/effect.js
- ruled-grounds/effect.js
- init
- gradient-mesh/effect.js
- s
- painterly-landscape/effect.js
- get_tier_progression_tasks
- film-light-leak/effect.js
- god-rays/effect.js
- prism-dispersion/effect.js
- _scenes/auto.js
- typing
- aurora-curtains/effect.js
- silk-folds/effect.js
- print-globe/object.js
- _print-core/auto.js
- picture-develops/moment.js
- update_my_skill
- engineer_site_transfer_requests.py
- photo-chapters/moment.js
- chat/fragment.js
- word-highlight/moment.js
- { color, normalizePalette, readPalette, GLSL_LIB }
- re
- ClientCompanyDetailModal.tsx
- check_startup_side_effects.py
- routers/reports.py
- test_vishay_assigned_fab.py
- ClientGeographySection.tsx
- 0001_add_engineer_account_fields.py
- no_real_connection
- f1_tenant_settings.py
- f3_audit_requests.py
- alembic/env.py
- f4_ion_upload.py
- f6_engineer_site_transfer.py
- global_exception_handler
- read_root

## God Nodes (most connected - your core abstractions)
1. `User` - 219 edges
2. `Engineer` - 154 edges
3. `lib()` - 148 edges
4. `Company` - 126 edges
5. `enforce_company_isolation()` - 99 edges
6. `react` - 95 edges
7. `useCompany()` - 94 edges
8. `useAuth()` - 84 edges
9. `Schedule` - 83 edges
10. `lucide-react` - 77 edges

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

## Communities (246 total, 103 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.09
Nodes (79): clsx, tailwind-merge, AddPerformanceModal(), EngineerPhotoUploadModal(), GlobalSearch(), GlobalSearchProps, TableSkeleton(), Column (+71 more)

### Community 1 - "auth_service.py"
Cohesion: 0.06
Nodes (47): get_dashboard(), approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request(), request_engineer_deletion(), read_engineers(), create_schedule_missed_schedule(), create_schedule_performance() (+39 more)

### Community 2 - "types/client.ts"
Cohesion: 0.13
Nodes (16): ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps, ClientDeploymentsResponse, ClientExpertiseResponse, ClientOverviewResponse, CompanyEngineerCount, CompetencyLevelCount (+8 more)

### Community 3 - "package.json"
Cohesion: 0.09
Nodes (29): allowScripts, esbuild@0.25.12, devDependencies, autoprefixer@^10.4.20, postcss@^8.5.3, tailwindcss@^3.4.17, @types/node@^22.13.10, @types/react@^18.3.18 (+21 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.09
Nodes (59): react-dom@^18.3.1, react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), formatDateShort(), AssessmentDraft, IonAddEditExperienceModal() (+51 more)

### Community 5 - "admin_service.py"
Cohesion: 0.09
Nodes (12): check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user(), create_user_admin() (+4 more)

### Community 6 - "deployment_diary_service.py"
Cohesion: 0.07
Nodes (21): DeploymentDiaryCreate, DeploymentDiaryResponse, DeploymentDiaryUpdate, MissedScheduleCreate, MissedScheduleUpdate, TravelCreate, TravelUpdate, apply_vishay_schedule_site_scope() (+13 more)

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "engineers.ts"
Cohesion: 0.06
Nodes (58): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, EngineerIonSkillMatrixTabProps, useCreateEngineer(), useDeleteEngineer() (+50 more)

### Community 9 - "client_service.py"
Cohesion: 0.08
Nodes (41): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+33 more)

### Community 10 - "delete_requests.py"
Cohesion: 0.15
Nodes (17): DeleteRequest, approve_delete_request(), create_delete_request(), list_delete_requests(), reject_delete_request(), DeleteRequestCreate, DeleteRequestResponse, Config (+9 more)

### Community 11 - "upload.py"
Cohesion: 0.13
Nodes (13): bulk_upload(), clean_val(), norm_date(), norm_str(), norm_uuid(), parse_boolean(), parse_date(), parse_experience() (+5 more)

### Community 12 - "test_phase5g2_upload_security.py"
Cohesion: 0.13
Nodes (17): download_report(), map_engineer_header(), normalize_header(), register_report_ownership(), _report_metadata_path(), _upload_row_value(), validate_vishay_upload_rows(), FakeDb (+9 more)

### Community 13 - "CompanyContext.tsx"
Cohesion: 0.06
Nodes (56): applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_IDENTIFIER_THEME_MAP, COMPANY_THEMES, CompanyTheme, CompanyThemeLookup (+48 more)

### Community 14 - "settings.py"
Cohesion: 0.06
Nodes (28): CompanyThemeSettings, create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings() (+20 more)

### Community 15 - "ion_skill_service.py"
Cohesion: 0.07
Nodes (37): IonSkillAssessment, IonSkillExperience, IonSkillTool, create_ion_experience(), delete_ion_assessment(), delete_ion_experience(), get_company_ion_skills_summary(), get_engineer_current_skills() (+29 more)

### Community 16 - "useAuth"
Cohesion: 0.11
Nodes (44): NotificationToastContainer(), useAuth(), isVishayCompany(), SiteContext, SiteContextValue, SiteProvider(), useCreateEngineerMeLeave(), useCreateEngineerMeSkill() (+36 more)

### Community 17 - "pydantic"
Cohesion: 0.11
Nodes (10): get_weekly_review(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, MissingFeedbackItem, OverdueActionItem, WeeklyReviewKPIs (+2 more)

### Community 18 - "lib"
Cohesion: 0.06
Nodes (135): lib(), add(), arrive(), audit(), backdrop(), barRoot(), beneath(), bordered() (+127 more)

### Community 19 - "test_account_creation_service.py"
Cohesion: 0.05
Nodes (47): UserCompany, get_accessible_companies(), get_me(), login(), logout(), refresh(), check_global_admin(), create_new_user() (+39 more)

### Community 20 - "inspect_db_metadata.py"
Cohesion: 0.22
Nodes (15): _collect_aggregates(), _collect_alembic_version(), _collect_constraints(), _collect_indexes(), _collect_presence(), _collect_tables_and_columns(), _column_present(), _execute() (+7 more)

### Community 21 - "test_phase5e_site_access.py"
Cohesion: 0.13
Nodes (11): list_eligible_site_access_users(), list_site_access(), _site_access_scope(), test_client_and_viewer_cannot_inspect_assignments(), test_delete_site_access_removes_assignment(), delete(), test_eligible_user_query_requires_active_vishay_association(), test_listing_is_server_scoped_and_returns_assignment_details() (+3 more)

### Community 22 - "SiteAccessPage.tsx"
Cohesion: 0.22
Nodes (15): SearchableMultiSelect(), SearchableMultiSelectOption, SearchableMultiSelectProps, ADMIN_ROLES, responseStatus(), SiteAccessPage(), EligibleSiteAccessUser, getEligibleSiteAccessUsers() (+7 more)

### Community 23 - "useCompany"
Cohesion: 0.08
Nodes (46): ErrorState(), CardSkeleton(), LoadingSkeletonProps, StatCard(), StatCardProps, PageHeader(), PageHeaderProps, ScheduleCommentsCard() (+38 more)

### Community 24 - "object_to_dict"
Cohesion: 0.11
Nodes (13): create_new_performance(), delete_existing_performance(), read_performances(), update_existing_performance(), PerformanceCreate, PerformanceResponse, PerformanceUpdate, create_performance() (+5 more)

### Community 25 - "get_current_engineer_profile"
Cohesion: 0.12
Nodes (12): create_my_pto_request(), create_my_skill(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves(), get_my_next_schedule(), get_my_performance(), get_my_profile() (+4 more)

### Community 26 - "shared.js"
Cohesion: 0.06
Nodes (93): init(), PARAMS, init(), PARAMS, DATA, FULL, init(), MONTHS (+85 more)

### Community 27 - "diagram.js"
Cohesion: 0.05
Nodes (46): api, auto(), axesOf(), CAPS, clamp(), cleanName(), Diagram, ease() (+38 more)

### Community 28 - "deal.mjs"
Cohesion: 0.15
Nodes (16): args, darkIds(), dealOnce(), draw(), fits(), HAS, here, hero (+8 more)

### Community 29 - "test_inspect_db_metadata.py"
Cohesion: 0.14
Nodes (14): config(), FakeConnection, FakeCursor, set_required_environment(), test_database_identity_mismatch_stops_before_metadata(), test_driver_exception_and_url_are_not_printed(), test_json_contains_approved_top_level_sections(), test_missing_expected_database_identity() (+6 more)

### Community 30 - "sites.py"
Cohesion: 0.13
Nodes (25): get_db_health(), get_health(), change_site_access(), create_site_access(), list_eligible_site_access_users(), list_my_sites(), list_site_access(), list_site_capabilities() (+17 more)

### Community 31 - "is_main_admin"
Cohesion: 0.17
Nodes (13): EngineerStatusChangeRequest, approve_status_change_request(), list_engineer_status_change_requests(), reject_status_change_request(), request_engineer_status_change(), EngineerStatusChangeRequestCreate, EngineerStatusChangeRequestResponse, EngineerStatusChangeRequestReview (+5 more)

### Community 32 - "test_staging_database_guard.py"
Cohesion: 0.06
Nodes (41): verify_local_staging_database(), fix_date_order(), swap_month_day(), EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers() (+33 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.07
Nodes (33): _all_script_revisions(), _catalog_inventory(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), _normalize_attnums() (+25 more)

### Community 34 - "EngineersPage_20261216161456.tsx"
Cohesion: 0.13
Nodes (9): COMPETENCY_LEVEL_OPTIONS, MODULE_TYPE_OPTIONS, VISHAY_MODULE_OPTIONS, COMPETENCY_LEVEL_OPTIONS, MODULE_TYPE_OPTIONS, VISHAY_MODULE_OPTIONS, COMPETENCY_LEVEL_OPTIONS, MODULE_TYPE_OPTIONS (+1 more)

### Community 35 - "clamp"
Cohesion: 0.19
Nodes (20): clamp(), cssHex(), filmicInv(), filmicJs(), fromOklab(), gam22(), groundPalette(), hexRgb() (+12 more)

### Community 36 - "scenes/lib.js"
Cohesion: 0.08
Nodes (49): destroy(), cloudCanvas(), mount(), mount(), mount(), mount(), mount(), mount() (+41 more)

### Community 37 - "photos.mjs"
Cohesion: 0.06
Nodes (69): ALIAS, argv, byId, cmdPath(), craftFits(), craftOf(), CRAFTS, credit() (+61 more)

### Community 38 - "delete_existing_deployment_diary"
Cohesion: 0.16
Nodes (5): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary()

### Community 39 - "InspectorError"
Cohesion: 0.14
Nodes (14): _approved_query(), _fetchone(), InspectorConfig, InspectorError, load_config(), _normalize_ip(), _optional_env(), quote_fixed_identifier() (+6 more)

### Community 40 - "WorldMapDistribution.tsx"
Cohesion: 0.18
Nodes (15): ClientWorldMapProps, getPathBounds(), WorldMapDistribution(), WorldMapDistributionProps, CountrySvgPath, getAttribute(), parseCountryPaths(), WORLD_MAP_CENTER (+7 more)

### Community 41 - "DeploymentDiarySection.tsx"
Cohesion: 0.21
Nodes (16): AddPerformanceModalProps, DeploymentDiarySection(), DeploymentDiarySectionProps, useCreateDeploymentDiary(), useDeleteDeploymentDiary(), useDeploymentDiaries(), useUpdateDeploymentDiary(), createDeploymentDiary() (+8 more)

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.09
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "useVisa.ts"
Cohesion: 0.25
Nodes (16): useExpiringVisas(), useProgressiveVisa(), useRenewVisa(), useUpdateVisaCommentStatus(), useVisaDetail(), createVisaRecord(), deleteVisaRecord(), getEngineerVisas() (+8 more)

### Community 46 - "test_f0_migration.py"
Cohesion: 0.32
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "index.ts"
Cohesion: 0.05
Nodes (57): @tanstack/react-query, FileUpload(), EngineerIndividualReportViewProps, useApproveEngineerDeletionRequest(), useEngineerDeletionRequests(), useRejectEngineerDeletionRequest(), useRequestEngineerDeletion(), useTierProgressionTasks() (+49 more)

### Community 50 - "dashboard_service.py"
Cohesion: 0.37
Nodes (8): ActionChecklistItem, CountryDistributionItem, DashboardMetricsResponse, DeploymentTrendMonth, KPIStats, RecentActivityItem, StatusDistributionItem, get_dashboard_metrics()

### Community 51 - "react"
Cohesion: 0.07
Nodes (50): framer-motion, lucide-react, react, react-router-dom, App(), queryClient, EmptyState(), EmptyStateProps (+42 more)

### Community 53 - "useSkills.ts"
Cohesion: 0.25
Nodes (15): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useSkills(), useUpdateSkill(), SkillsPage(), createSkill() (+7 more)

### Community 56 - "test_fresh_rds_schema_migrations.py"
Cohesion: 0.33
Nodes (5): _calls(), _columns_and_fks(), _files_by_tree(), FreshRdsSchemaMigrationTests, _literal()

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 61 - "test_phase5fb_transfer_backend.py"
Cohesion: 0.12
Nodes (11): EngineerSiteTransferRequestCreate, _CreateDb, _fixture(), _Scalar, test_request_creation_leaves_primary_site_unchanged(), test_request_creation_rejects_duplicate_pending(), test_self_approval_is_rejected(), execute() (+3 more)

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

### Community 71 - "VishaySkillMatrix"
Cohesion: 0.19
Nodes (7): VishaySkillMatrix, create_skill(), delete_skill(), get_engineer_skills(), get_skills_paginated(), _is_vishay_company_id(), update_skill()

### Community 72 - "dotted-globe/effect.js"
Cohesion: 0.08
Nodes (55): CITIES, earthSampler(), easeInOut(), easeOut(), fib(), hueIn(), LAKES, LAND (+47 more)

### Community 73 - "build.js"
Cohesion: 0.08
Nodes (50): add(), AXES, axisAngle(), axisOf(), build(), BUILTIN, checkSpec(), colorOf() (+42 more)

### Community 74 - "log_audit"
Cohesion: 0.25
Nodes (22): EngineerSiteTransferRequest, EngineerSiteTransferRequestResponse, is_fab_manager(), is_ops_executive(), get_engineer_by_id(), get_engineers(), approve_transfer_request(), cancel_transfer_request() (+14 more)

### Community 75 - "AST"
Cohesion: 0.15
Nodes (8): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read(), EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 78 - "useSite"
Cohesion: 0.20
Nodes (12): useSite(), usePto(), useCategoryReport(), useReportsSummary(), formatDate(), PtoPage(), getPtoRecords(), PTORecord (+4 more)

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.21
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 85 - "Schedule"
Cohesion: 0.10
Nodes (16): AssignedEngineerSummary, ScheduleCommentStatusUpdate, ScheduleCommentUpdate, ScheduleCreate, ScheduleMarkAddressedResponse, ScheduleResponse, ScheduleUpdate, complete_engineer_training_workflow() (+8 more)

### Community 86 - "useSchedule.ts"
Cohesion: 0.24
Nodes (16): useMarkScheduleCommentAddressed(), useScheduleDetail(), useSchedules, useUpdateScheduleCommentStatus(), createSchedule(), deleteSchedule(), getEngineerSchedules(), getScheduleById() (+8 more)

### Community 87 - "start.mjs"
Cohesion: 0.05
Nodes (45): ALIAS, allTypes, args, axisOrder(), axisVal(), block(), buttonInk(), dealTypes() (+37 more)

### Community 95 - "fx.js"
Cohesion: 0.07
Nodes (45): BASE_UNIFORMS, CALM_SPOTS, clamp(), compose(), cssToHex(), DEFAULT_PALETTE, enforceBudget(), FOCAL (+37 more)

### Community 96 - "copy-lint.mjs"
Cohesion: 0.07
Nodes (47): APART, args, attrOf(), BLOCK, brandsOf(), CAST, CAST_CO, clip() (+39 more)

### Community 98 - "ClientPortalPage"
Cohesion: 0.26
Nodes (15): useClientCompanies(), useClientCompanyDetail(), useClientDeployments(), useClientExpertise(), useClientGeography(), useClientOverview(), useClientWorkforce(), ClientPortalPage() (+7 more)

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

### Community 141 - "dependencies"
Cohesion: 0.17
Nodes (12): dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1, react-router-dom@^7.3.0, recharts@^2.15.1 (+4 more)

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

### Community 147 - "get_company_theme"
Cohesion: 0.29
Nodes (3): get_company_theme(), update_company_theme(), build_company_theme_response()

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

### Community 152 - "ClientPortalPage.tsx"
Cohesion: 0.17
Nodes (11): ClientDeploymentSection(), ClientHeader(), ClientHeaderProps, ClientKpiSection(), ClientKpiSectionProps, ClientWorkforceSection(), ClientWorkforceSectionProps, TabKey (+3 more)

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

### Community 159 - "bulk_upload_service.py"
Cohesion: 0.35
Nodes (10): BulkUpload, get_upload_detail(), get_upload_history(), BulkUploadResponse, create_bulk_upload(), get_bulk_upload_by_id(), get_bulk_uploads_history(), get_bulk_uploads_history_paginated() (+2 more)

### Community 160 - "block"
Cohesion: 0.15
Nodes (20): activeIn(), allow(), applyWaivers(), below(), block(), dotOf(), errorReason(), findProject() (+12 more)

### Community 161 - "product-turntable/object.js"
Cohesion: 0.21
Nodes (11): CAM, cross(), dot(), fitCamera(), FORMS, LABELS, NAMES, norm() (+3 more)

### Community 163 - "User"
Cohesion: 0.07
Nodes (75): upgrade(), Base, run_migration(), migrate_multitenant(), run_migrations(), AuditLog, Company, CompanySettings (+67 more)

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

### Community 172 - "get_tier_progression_tasks"
Cohesion: 0.13
Nodes (8): get_tier_progression_tasks(), review_tier_progression_task(), evaluate_engineer_tier_progression(), generate_tier_progression_tasks(), get_next_tier(), get_tier_progression_tasks(), normalize_tier_string(), process_tier_review_task()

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

### Community 178 - "typing"
Cohesion: 0.03
Nodes (86): get_db(), generate_engineer_report_summary(), update_my_visa_comments(), complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill() (+78 more)

### Community 179 - "aurora-curtains/effect.js"
Cohesion: 0.52
Nodes (6): at(), L(), mount(), params, tones(), uniforms()

### Community 180 - "silk-folds/effect.js"
Cohesion: 0.52
Nodes (6): cool(), mount(), params, sheenTurn(), tones(), uniforms()

### Community 183 - "_print-core/auto.js"
Cohesion: 0.47
Nodes (5): claimed, json(), mountAll(), placeOf(), prints

### Community 190 - "update_my_skill"
Cohesion: 0.14
Nodes (5): ContactUpdatePayload, delete_my_skill(), update_my_contact_info(), update_my_schedule_comments(), update_my_skill()

### Community 191 - "engineer_site_transfer_requests.py"
Cohesion: 0.42
Nodes (7): approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), list_transfer_requests(), reject_transfer_request(), EngineerSiteTransferRequestReview

### Community 212 - "re"
Cohesion: 0.25
Nodes (3): EngineerCreate, validate_email_val(), validate_phone_val()

### Community 213 - "ClientCompanyDetailModal.tsx"
Cohesion: 0.25
Nodes (6): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientCompanyDetailResponse, ClientCompanyShowcaseItem

### Community 215 - "check_startup_side_effects.py"
Cohesion: 0.31
Nodes (4): main(), _module_level_nodes(), visit(), _terminal_name()

### Community 217 - "routers/reports.py"
Cohesion: 0.06
Nodes (33): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), read_derived_pto(), check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report() (+25 more)

### Community 224 - "test_vishay_assigned_fab.py"
Cohesion: 0.48
Nodes (5): read(), test_directory_sends_assigned_fab_and_supports_unassigned_filter(), test_engineer_schema_reuses_primary_site_id(), test_non_vishay_creation_path_remains_conditional(), test_vishay_creation_requires_server_validated_site()

### Community 226 - "ClientGeographySection.tsx"
Cohesion: 0.47
Nodes (5): ClientGeographySection(), ClientGeographySectionProps, ClientWorldMap(), getPathBounds(), ClientGeographyResponse

### Community 237 - "alembic/env.py"
Cohesion: 0.38
Nodes (3): get_safe_database_url(), run_migrations_offline(), run_migrations_online()

## Knowledge Gaps
- **1 isolated node(s):** `{ color, normalizePalette, readPalette, GLSL_LIB }`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1530 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **103 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `lib()` connect `lib` to `consistency.mjs`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 113 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 113 INFERRED edges - model-reasoned connections that need verification._
- **What connects `{ color, normalizePalette, readPalette, GLSL_LIB }` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.08864151721294579 - nodes in this community are weakly interconnected._
- **Why does `User` connect `User` to `auth_service.py`, `admin_service.py`, `client_service.py`, `delete_requests.py`, `upload.py`, `settings.py`, `ion_skill_service.py`, `test_account_creation_service.py`, `object_to_dict`, `get_current_engineer_profile`, `sites.py`, `bulk_upload_service.py`, `is_main_admin`, `test_staging_database_guard.py`, `TestPaginationAndPerformance`, `typing`, `update_my_skill`, `engineer_site_transfer_requests.py`, `log_audit`, `test_engineer_search_advanced.py`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `Engineer` (e.g. with `request_engineer_deletion()` and `generate_engineer_report_summary()`) actually correct?**
  _`Engineer` has 41 INFERRED edges - model-reasoned connections that need verification._
- **Should `auth_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06060606060606061 - nodes in this community are weakly interconnected._